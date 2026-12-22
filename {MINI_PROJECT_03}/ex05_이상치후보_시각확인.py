## ----------------------------------------------
## 이상치 대표 5건을 print로 확인
## ----------------------------------------------
## => 각 수치형 변수의 최댓값 기록을 한 건씩 선택
## => URL·제목·위치·분석값을 생략 없이 출력
## => 사이트 자동 접속과 원본 CSV 수정은 수행하지 않음

import sys
from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
sys.path.append(str(PROJECT_DIR.parent / "UTILS"))
import preprocess_code as pp

## ----------------------------------------------
## 1. URL과 제목을 포함한 원본 전체 열 읽기
## ----------------------------------------------
DATA_FILE = PROJECT_DIR / "PhiUSIIL_Phishing_URL_Dataset.csv"
rawDF = pd.read_csv(DATA_FILE, keep_default_na=False)

numCols = [
    "URLLength", "NoOfSubDomain", "LineOfCode",
    "NoOfImage", "NoOfExternalRef",
]

featureCols = [
    "label", "URLLength", "NoOfSubDomain", "LineOfCode", "NoOfImage",
    "HasPasswordField", "HasExternalFormSubmit", "IsHTTPS", "NoOfExternalRef",
]

print("데이터 크기", rawDF.shape)
print("label 0=피싱, 1=정상")
print("CSV 표 행은 헤더 포함 위치이며 DF 인덱스 + 2")
print("변수별 최댓값 대표 5건이며 전체 후보 목록은 아님")

## ----------------------------------------------
## 2. 유틸로 IQR 후보 개수와 비율 출력
## ----------------------------------------------
print("\n[IQR 이상치 후보 요약]")
print(pp.count_outlier(rawDF, cols=numCols).to_string())

## ----------------------------------------------
## 3. 대표 기록의 사이트 정보와 값 출력
## ----------------------------------------------
for col in numCols:
    index = rawDF[col].idxmax()
    row = rawDF.loc[index]

    q1, q3 = rawDF[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr

    print("\n" + "=" * 70)
    print("확인 변수", col)
    print("DF 인덱스", index)
    print("CSV 표 행", index + 2)
    print("원본 파일 식별자", row["FILENAME"])
    print("분류", "피싱" if row["label"] == 0 else "정상")
    print("기록값", row[col])
    print("IQR 경계", low, "~", high)
    print("IQR 후보 여부", row[col] < low or row[col] > high)

    ## => print는 긴 URL도 문자열 중간을 생략하지 않음
    print("\n[사이트 주소 전체]")
    print(row["URL"])
    print("\n[도메인]")
    print(row["Domain"])
    print("\n[페이지 제목]")
    print(row["Title"])

    ## => Series의 to_string으로 줄마다 한 컬럼씩 출력
    print("\n[팀 공통 9개 컬럼의 기록값]")
    print(row[featureCols].to_string())

print("\n" + "=" * 70)
print("CSV에는 원본 HTML 소스가 없어 실제 소스코드 내용은 출력할 수 없음")
print("LineOfCode는 수집 당시 추출된 줄 수이며 원본 CSV는 수정하지 않았음")
