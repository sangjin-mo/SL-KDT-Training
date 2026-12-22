## ----------------------------------------------
## 팀원 3 - 사용자 정보 입력 기능의 데이터 확인
## ----------------------------------------------
## => 피처는 0=기능 없음, 1=기능 있음
## => 타겟 label은 0=피싱, 1=정상
## => 범주형이므로 IQR 대신 결측값과 0·1 이외 값을 검사
## => 원본 데이터의 삭제·대체·저장은 수행하지 않음

import sys
from pathlib import Path

import pandas as pd

## => 실행 위치가 달라도 프로젝트 옆 UTILS 폴더에서 모듈 불러오기
PROJECT_DIR = Path(__file__).resolve().parent
UTILS_DIR = PROJECT_DIR.parent / "UTILS"
sys.path.append(str(UTILS_DIR))

## => 구현이 완료된 수업 참고 유틸 사용
import preprocess_code as pp

## ----------------------------------------------
## 1. 데이터 읽기와 담당 컬럼 선택
## ----------------------------------------------
DATA_FILE = PROJECT_DIR / "PhiUSIIL_Phishing_URL_Dataset.csv"
rawDF = pd.read_csv(DATA_FILE)

featureCols = ["HasPasswordField", "HasExternalFormSubmit"]
checkCols = featureCols + ["label"]
inputDF = rawDF[checkCols].copy()

print("데이터 파일", DATA_FILE)
print("피처 값 0=없음, 1=있음 / label 값 0=피싱, 1=정상")

## ----------------------------------------------
## 2. 유틸로 기본 구조와 변수 종류 확인
## ----------------------------------------------
## => 중복 검사는 원본 전체 열 기준으로 수행
## => 담당 세 열의 값이 같아도 서로 다른 웹사이트일 수 있음
print("\n[원본 구조와 담당 컬럼의 기본 정보]")
infoDF = pp.check_basic(rawDF)
print(infoDF.loc[checkCols].to_string())

print("\n[담당 컬럼의 변수 종류]")
print(pp.check_kind(inputDF).to_string())

## ----------------------------------------------
## 3. 유틸로 범주별 개수와 비율 확인
## ----------------------------------------------
for col in checkCols:
    print(f"\n[{col} 값별 개수와 비율]")
    print(pp.count_category(inputDF, col).to_string())

## ----------------------------------------------
## 4. 결측값과 허용 범주 이외 값 검사
## ----------------------------------------------
rows = []

for col in checkCols:
    sr = inputDF[col]

    ## => 결측값과 범주 오류를 구분해서 계산
    missingCount = sr.isna().sum()
    invalidMask = sr.notna() & ~sr.isin([0, 1])

    rows.append([
        col,
        str(sr.dtype),
        (sr == 0).sum(),
        (sr == 1).sum(),
        missingCount,
        invalidMask.sum(),
    ])

    ## => 잘못된 값이 발견되면 값의 종류를 출력
    if invalidMask.any():
        print(col, "허용 범주 이외 값", sr[invalidMask].unique().tolist())

checkDF = pd.DataFrame(
    rows,
    columns=["컬럼", "자료형", "0 개수", "1 개수", "결측값", "범주 오류"],
)

print("\n[담당 데이터 검사 결과]")
print(checkDF.to_string(index=False))

## ----------------------------------------------
## 5. 전처리 판단과 근거 출력
## ----------------------------------------------
print("\n[IQR 적용 여부]")
print("두 피처는 0·1 범주형이므로 IQR 기반 이상치 판정을 적용하지 않음")

## => IQR을 적용하지 않는 이유를 사분위수로 확인
quartileDF = inputDF[featureCols].quantile([0.25, 0.75]).T
quartileDF.columns = ["Q1", "Q3"]
quartileDF["IQR"] = quartileDF["Q3"] - quartileDF["Q1"]
print(quartileDF.to_string())
print("Q1=Q3=0이면 IQR 경계도 0이므로 유효한 범주값 1까지 후보로 잡힐 수 있음")

print("\n[전처리 판단]")
if checkDF["결측값"].sum() == 0 and checkDF["범주 오류"].sum() == 0:
    print("결측값과 범주 오류가 검출되지 않아 삭제·대체 없이 유지")
else:
    print("결측값 또는 범주 오류가 발견됨. 원인 확인 후 처리 방법 결정 필요")

print("원본 CSV는 수정하지 않았음")
