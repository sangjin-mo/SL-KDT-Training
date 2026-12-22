## ----------------------------------------------
## 팀원 4 - 링크 및 보안 특성의 이상치 확인
## ----------------------------------------------
## => 공통 타겟 label은 0=피싱, 1=정상
## => IQR 경계 밖의 값은 추가 확인할 후보이며 자동으로 삭제하지 않음
## => 원본 CSV의 삭제·대체·저장은 수행하지 않음

import sys
from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
sys.path.append(str(PROJECT_DIR.parent / "UTILS"))
import preprocess_code as pp

## ----------------------------------------------
## 1. 원본 읽기와 담당 컬럼 선택
## ----------------------------------------------
DATA_FILE = PROJECT_DIR / "PhiUSIIL_Phishing_URL_Dataset.csv"
rawDF = pd.read_csv(DATA_FILE)

featureCols = ["IsHTTPS", "NoOfExternalRef"]
numCols = ["NoOfExternalRef"]
catCols = ["IsHTTPS", "label"]
checkCols = featureCols + ["label"]
teamDF = rawDF[checkCols].copy()

print("데이터 파일", DATA_FILE)
print("label 0=피싱, 1=정상")

## ----------------------------------------------
## 2. 유틸로 기본 정보와 변수 종류 확인
## ----------------------------------------------
## => 중복 행은 원본 전체 열로 확인
## => 담당 컬럼 값이 같은 서로 다른 웹사이트를 중복으로 삭제하지 않음
print("\n[원본 구조와 담당 컬럼 기본 정보]")
infoDF = pp.check_basic(rawDF)
print(infoDF.loc[checkCols].to_string())

print("\n[변수 종류]")
print(pp.check_kind(teamDF).to_string())

## ----------------------------------------------
## 3. 범주형 열의 결측값과 허용값 검사
## ----------------------------------------------
catRows = []
for col in catCols:
    sr = teamDF[col]
    invalidMask = sr.notna() & ~sr.isin([0, 1])
    catRows.append([col, sr.isna().sum(), invalidMask.sum()])

    print(f"\n[{col} 값별 개수와 비율]")
    print(pp.count_category(teamDF, col).to_string())
    if invalidMask.any():
        print("허용 범주 이외 값", sr[invalidMask].unique().tolist())

catCheckDF = pd.DataFrame(catRows, columns=["컬럼", "결측값", "범주 오류"])
print("\n[범주형 검사 결과]")
print(catCheckDF.to_string(index=False))
print("0·1 범주형 열에는 IQR 이상치 검사를 적용하지 않음")

## ----------------------------------------------
## 4. 수치형 열의 값 범위와 오류 후보 검사
## ----------------------------------------------
numRows = []
for col in numCols:
    sr = teamDF[col]

    ## => 수업 유틸로 음수인 행 확인
    negativeDF = pp.check_range(teamDF, col, low=0)
    fractionalMask = sr.notna() & (sr % 1 != 0)

    numRows.append([
        col, sr.isna().sum(), len(negativeDF), fractionalMask.sum(),
        sr.min(), sr.max(), sr.mean(), sr.median()
    ])

numCheckDF = pd.DataFrame(
    numRows,
    columns=["컬럼", "결측값", "음수", "소수", "최솟값", "최댓값", "평균", "중앙값"],
)
print("\n[수치형 값 검사]")
print(numCheckDF.round(3).to_string(index=False))

## ----------------------------------------------
## 5. 유틸로 IQR 후보와 왜도 확인
## ----------------------------------------------
print("\n[IQR 기준과 후보 개수·비율]")
outlierDF = pp.count_outlier(teamDF, cols=numCols)
print(outlierDF.to_string())

print("\n[왜도와 첨도]")
print(pp.check_shape(teamDF, cols=numCols).to_string())

## ----------------------------------------------
## 6. 사분위수·후보의 라벨 구성·집단별 요약 확인
## ----------------------------------------------
for col in numCols:
    sr = teamDF[col]
    q1, q3 = sr.quantile([0.25, 0.75])
    iqr = q3 - q1

    print(f"\n[{col} 추가 확인]")
    print("Q1", q1, "Q3", q3, "IQR", iqr)

    ## => 유틸로 후보 행만 조회하며 원본은 유지
    candidateDF = pp.get_outlier(teamDF, col)
    print("IQR 후보 행의 라벨 구성")
    if len(candidateDF):
        print(pp.count_category(candidateDF, "label").to_string())
    else:
        print("후보 없음")

    ## => 같은 경계를 적용한 후보가 어느 집단에 많은지 비교
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    candidateMask = (sr < low) | (sr > high)
    rateSR = candidateMask.groupby(teamDF["label"]).mean() * 100
    print("라벨별 전체 행 중 IQR 후보 비율(%)")
    print(rateSR.round(2).to_string())

    print("라벨별 개수·평균·중앙값·표준편차")
    print(pp.group_summary(teamDF, "label", col).to_string())

    if iqr == 0:
        print("IQR이 0이므로 특정 값에 집중된 분포인지 확인해야 함")
        print("경계를 벗어난 값이라는 이유만으로 오류라고 판단하지 않음")
    else:
        print("큰 값의 원자료·추출 기준을 확인한 뒤 처리 방법을 결정")

## ----------------------------------------------
## 7. 전처리 판단
## ----------------------------------------------
missing = numCheckDF["결측값"].sum() + catCheckDF["결측값"].sum()
invalid = (
    numCheckDF["음수"].sum()
    + numCheckDF["소수"].sum()
    + catCheckDF["범주 오류"].sum()
)
print("\n[전처리 판단]")
if missing == 0 and invalid == 0:
    print("결측값·음수·소수·범주 오류는 검출되지 않음")
else:
    print("기본 검사에서 오류 후보가 발견됨. 위 결과를 확인해야 함")

print("IQR 후보는 오류가 확정된 값이 아니므로 우선 유지")
print("평균과 중앙값을 함께 보고, 극단값의 정확성은 추가 확인")
print("원본 CSV는 수정하지 않았음")
