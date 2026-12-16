## =========================================
## 파일이름 : preprocess.py
## 파일기능 : 데이터 분석을 위한 전처리 함수 모음
## 참    고 : 머신러닝에서는 인코딩, 학습용과 평가용 나누기, 스케일링을 추가로 해야 함
## 사용방법 : import preprocess as pp   →   pp.check_all(dataDF)
## =========================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib


## =========================================
## 함수기능 : 데이터의 크기, 중복 행, 열마다의 자료형과 결측치를 확인
## 함수이름 : check_basic
## 매개변수 : dataDF - 데이터프레임
## 함수결과 : 열마다 자료형, 결측치, 고유값을 정리한 데이터프레임
## =========================================
def check_basic(dataDF):
    ## => 행과 열의 개수, 중복된 행의 개수 출력
    print("행, 열  :", dataDF.shape)
    print("중복 행 :", dataDF.duplicated().sum(), "개")

    ## => 열마다 자료형, 결측치 개수, 서로 다른 값의 개수를 표로 정리
    infoDF = pd.DataFrame({
        "자료형": dataDF.dtypes.astype(str),
        "결측치": dataDF.isna().sum(),
        "고유값": dataDF.nunique(),
    })

    ## => 정리한 표를 돌려줌
    return infoDF


## =========================================
## 함수기능 : 열마다 종류(측정값, 범주, 번호, 문자, 날짜)를 구분
## 함수이름 : check_kind
## 매개변수 : dataDF       - 데이터프레임
##            max_category - 숫자 열을 범주로 보는 값의 종류 수 (기본값 5)
## 함수결과 : 열마다 자료형, 고유값, 종류를 정리한 데이터프레임
## =========================================
def check_kind(dataDF, max_category=5):
    ## => 열마다 자료형과 서로 다른 값의 개수를 표로 정리
    kindDF = pd.DataFrame({"자료형": dataDF.dtypes.astype(str), "고유값": dataDF.nunique()})

    ## => 기본은 문자로 두고, 열을 하나씩 보며 종류를 정함
    kindDF["종류"] = "문자"
    for col in dataDF.columns:
        colSR = dataDF[col]

        ## => 날짜 열
        if pd.api.types.is_datetime64_any_dtype(colSR):
            kindDF.loc[col, "종류"] = "날짜"

        ## => 숫자 열 : 번호, 범주, 측정값으로 나눔
        elif pd.api.types.is_numeric_dtype(colSR):
            if pd.api.types.is_integer_dtype(colSR) and colSR.nunique() == len(dataDF):
                kindDF.loc[col, "종류"] = "번호"
            elif colSR.nunique() <= max_category:
                kindDF.loc[col, "종류"] = "범주"
            else:
                kindDF.loc[col, "종류"] = "측정값"

    ## => 정리한 표를 돌려줌
    return kindDF


## =========================================
## 함수기능 : 통계를 낼 측정값 열의 이름을 골라냄
## 함수이름 : get_num_cols
## 매개변수 : dataDF - 데이터프레임
##            cols   - 살펴볼 열 이름 목록 (None이면 측정값 열 전체)
## 함수결과 : 열 이름 목록 (list)
## =========================================
def get_num_cols(dataDF, cols=None):
    ## => 열을 지정하지 않으면 종류가 측정값인 열 전체를 사용
    if cols is None:
        kindDF = check_kind(dataDF)
        cols   = kindDF[kindDF["종류"] == "측정값"].index.tolist()

    ## => 열 이름 목록을 돌려줌
    return cols


## =========================================
## 함수기능 : 문자로 읽힌 열을 숫자로 바꾸고, 바꿀 수 없는 값은 결측치로 처리
## 함수이름 : to_number
## 매개변수 : dataDF - 데이터프레임
##            col    - 숫자로 바꿀 열 이름
## 함수결과 : 열의 자료형을 바꾼 새 데이터프레임 (원본은 그대로)
## =========================================
def to_number(dataDF, col):
    ## => 원본을 바꾸지 않도록 복사
    newDF = dataDF.copy()

    ## => 이미 숫자 열이면 바꿀 것이 없으므로 그대로 돌려줌
    if pd.api.types.is_numeric_dtype(newDF[col]):
        print(col, ": 이미 숫자 열")
        return newDF

    ## => 쉼표와 앞뒤 공백을 지운 뒤 숫자로 바꾸기. 바꿀 수 없는 값은 결측치(NaN)가 됨
    textSR = newDF[col].str.replace(",", "").str.strip()
    numSR  = pd.to_numeric(textSR, errors="coerce")

    ## => 숫자가 아니어서 결측치가 된 값의 종류와 개수 출력
    badSR = newDF[col][numSR.isna() & newDF[col].notna()]
    print(col, ": 숫자가 아닌 값", badSR.unique().tolist(), "/", len(badSR), "개를 결측치로 바꿈")

    ## => 바꾼 값을 열에 넣기
    newDF[col] = numSR

    ## => 바꾼 데이터프레임을 돌려줌
    return newDF


## =========================================
## 함수기능 : 문자로 읽힌 열을 날짜로 바꾸고, 바꿀 수 없는 값은 결측치로 처리
## 함수이름 : to_date
## 매개변수 : dataDF - 데이터프레임
##            col    - 날짜로 바꿀 열 이름
## 함수결과 : 열의 자료형을 바꾼 새 데이터프레임 (원본은 그대로)
## =========================================
def to_date(dataDF, col):
    ## => 원본을 바꾸지 않도록 복사
    newDF = dataDF.copy()

    ## => 날짜로 바꾸기. 바꿀 수 없는 값은 결측치(NaT)가 됨
    dateSR = pd.to_datetime(newDF[col], errors="coerce")

    ## => 날짜의 범위와 바꾸지 못한 값의 개수 출력
    bad = (dateSR.isna() & newDF[col].notna()).sum()
    print(col, ":", dateSR.min(), "~", dateSR.max(), "/ 바꾸지 못한 값", bad, "개")

    ## => 바꾼 값을 열에 넣기
    newDF[col] = dateSR

    ## => 바꾼 데이터프레임을 돌려줌
    return newDF


## =========================================
## 함수기능 : 문자 열의 앞뒤 공백을 지우고 대문자 또는 소문자로 통일
## 함수이름 : fix_text
## 매개변수 : dataDF - 데이터프레임
##            col    - 정리할 열 이름
##            case   - upper(대문자), lower(소문자), None(공백만 정리). 기본값 upper
## 함수결과 : 표기를 정리한 새 데이터프레임 (원본은 그대로)
## =========================================
def fix_text(dataDF, col, case="upper"):
    ## => 원본을 바꾸지 않도록 복사하고 정리 전의 값 종류 수 세기
    newDF  = dataDF.copy()
    before = newDF[col].nunique()

    ## => 앞뒤 공백 지우기
    newDF[col] = newDF[col].str.strip()

    ## => 대문자 또는 소문자로 통일 (case가 None이면 공백만 정리)
    if case == "upper":
        newDF[col] = newDF[col].str.upper()
    elif case == "lower":
        newDF[col] = newDF[col].str.lower()

    ## => 정리 전과 후의 값 종류 수, 정리한 뒤의 값을 출력
    print(col, ": 값의 종류", before, "→", newDF[col].nunique(), "/", sorted(newDF[col].dropna().unique().tolist()))

    ## => 정리한 데이터프레임을 돌려줌
    return newDF


## =========================================
## 함수기능 : 한 열의 결측치를 지우거나 평균, 중앙값, 가장 많은 값으로 채움
## 함수이름 : fix_missing
## 매개변수 : dataDF - 데이터프레임
##            col    - 결측치를 처리할 열 이름
##            how    - 처리 방법. drop(행 삭제), mean(평균), median(중앙값), mode(가장 많은 값). 기본값 drop
## 함수결과 : 결측치를 처리한 새 데이터프레임 (원본은 그대로)
## =========================================
def fix_missing(dataDF, col, how="drop"):
    ## => 원본을 바꾸지 않도록 복사하고 결측치 개수 세기
    newDF = dataDF.copy()
    cnt   = newDF[col].isna().sum()

    ## => 방법 이름이 틀리면 처리하지 않고 알려 줌
    if how not in ["drop", "mean", "median", "mode"]:
        print("how는 drop, mean, median, mode 중 하나 / 처리하지 않음")
        return newDF

    ## => 평균과 중앙값은 숫자 열에서만 쓸 수 있음
    if how in ["mean", "median"] and not pd.api.types.is_numeric_dtype(newDF[col]):
        print(col, ": 숫자 열이 아니어서", how, "을 쓸 수 없음 / 처리하지 않음")
        return newDF

    ## => 방법에 따라 처리 : 행 삭제, 평균, 중앙값, 가장 많은 값
    if how == "drop":
        newDF = newDF.dropna(subset=[col])
    elif how == "mean":
        newDF[col] = newDF[col].fillna(newDF[col].mean())
    elif how == "median":
        newDF[col] = newDF[col].fillna(newDF[col].median())
    elif how == "mode":
        newDF[col] = newDF[col].fillna(newDF[col].mode()[0])

    ## => 처리한 내용을 출력하고 데이터프레임을 돌려줌
    print(col, ": 결측치", cnt, "개 /", how, "/ 남은 행", len(newDF))
    return newDF


## =========================================
## 함수기능 : 모든 값이 같은 중복 행을 하나만 남기고 삭제
## 함수이름 : fix_duplicate
## 매개변수 : dataDF - 데이터프레임
## 함수결과 : 중복 행을 삭제한 새 데이터프레임 (원본은 그대로)
## =========================================
def fix_duplicate(dataDF):
    ## => 중복된 행의 개수 세기
    cnt = dataDF.duplicated().sum()

    ## => 중복 행을 하나만 남기고 삭제
    newDF = dataDF.drop_duplicates()

    ## => 처리한 내용을 출력하고 데이터프레임을 돌려줌
    print("중복 행", cnt, "개 삭제 / 남은 행", len(newDF))
    return newDF


## =========================================
## 함수기능 : 한 열에서 허용 범위를 벗어난 행을 골라냄
## 함수이름 : check_range
## 매개변수 : dataDF - 데이터프레임
##            col    - 검사할 열 이름
##            low    - 허용하는 가장 작은 값 (None이면 검사하지 않음)
##            high   - 허용하는 가장 큰 값 (None이면 검사하지 않음)
## 함수결과 : 범위를 벗어난 행만 모은 데이터프레임
## =========================================
def check_range(dataDF, col, low=None, high=None):
    ## => 처음에는 벗어난 행이 없다고 두고 시작
    mask = pd.Series(False, index=dataDF.index)

    ## => 가장 작은 값보다 작은 행 표시
    if low is not None:
        mask = mask | (dataDF[col] < low)

    ## => 가장 큰 값보다 큰 행 표시
    if high is not None:
        mask = mask | (dataDF[col] > high)

    ## => 범위와 개수를 출력하고 벗어난 행을 돌려줌
    print(col, ": 허용 범위", low, "~", high, "/ 벗어난 값", mask.sum(), "개")
    return dataDF[mask]


## =========================================
## 함수기능 : 한 열에서 허용 범위를 벗어난 값을 결측치로 바꿈
## 함수이름 : fix_range
## 매개변수 : dataDF - 데이터프레임
##            col    - 처리할 열 이름
##            low    - 허용하는 가장 작은 값 (None이면 검사하지 않음)
##            high   - 허용하는 가장 큰 값 (None이면 검사하지 않음)
## 함수결과 : 범위 밖의 값을 결측치로 바꾼 새 데이터프레임 (원본은 그대로)
## =========================================
def fix_range(dataDF, col, low=None, high=None):
    ## => 원본을 바꾸지 않도록 복사
    newDF = dataDF.copy()

    ## => 범위를 벗어난 행의 위치 찾기
    badDF = check_range(newDF, col, low, high)

    ## => 그 값을 결측치(NaN)로 바꾸기
    newDF.loc[badDF.index, col] = np.nan

    ## => 바꾼 데이터프레임을 돌려줌
    return newDF


## =========================================
## 함수기능 : 평균과 중앙값을 비교해 차이가 큰 열을 찾음
## 함수이름 : check_center
## 매개변수 : dataDF - 데이터프레임
##            cols   - 살펴볼 열 이름 목록 (None이면 숫자 열 전체)
##            limit  - '차이 큼'으로 보는 기준 (기본값 0.2)
## 함수결과 : 열마다 평균, 중앙값, 차이 비율, 판단을 정리한 데이터프레임
## =========================================
def check_center(dataDF, cols=None, limit=0.2):
    ## => 살펴볼 숫자 열 정하기
    cols = get_num_cols(dataDF, cols)

    ## => 평균, 중앙값, IQR 구하기
    meanSR = dataDF[cols].mean()
    medSR  = dataDF[cols].median()
    iqrSR  = dataDF[cols].quantile(0.75) - dataDF[cols].quantile(0.25)

    ## => 평균과 중앙값의 차이가 IQR의 몇 배인지 계산 (IQR이 0인 열은 계산하지 않음)
    ratioSR = (meanSR - medSR).abs() / iqrSR.replace(0, np.nan)

    ## => 표로 정리하고, 차이 비율이 기준 이상이면 '차이 큼'으로 판단
    centerDF = pd.DataFrame({"평균": meanSR, "중앙값": medSR, "차이 비율": ratioSR}).round(3)
    centerDF["판단"] = np.where(ratioSR >= limit, "차이 큼", "차이 작음")

    ## => 정리한 표를 돌려줌
    return centerDF


## =========================================
## 함수기능 : IQR 규칙으로 열마다 이상치의 개수를 셈
## 함수이름 : count_outlier
## 매개변수 : dataDF - 데이터프레임
##            cols   - 살펴볼 열 이름 목록 (None이면 숫자 열 전체)
##            k      - IQR에 곱하는 배수 (기본값 1.5)
## 함수결과 : 열마다 아래 기준, 위 기준, 이상치 수, 비율(%)을 정리한 데이터프레임
## =========================================
def count_outlier(dataDF, cols=None, k=1.5):
    ## => 살펴볼 숫자 열 정하기
    cols = get_num_cols(dataDF, cols)

    ## => 사분위수와 IQR로 아래 기준과 위 기준 구하기
    q1SR  = dataDF[cols].quantile(0.25)
    q3SR  = dataDF[cols].quantile(0.75)
    iqrSR = q3SR - q1SR
    lowSR  = q1SR - k * iqrSR
    highSR = q3SR + k * iqrSR

    ## => 기준을 벗어난 값의 개수 세기
    cntSR = ((dataDF[cols] < lowSR) | (dataDF[cols] > highSR)).sum()

    ## => 표로 정리 (비율은 전체 행 중 이상치의 %)
    outDF = pd.DataFrame({
        "아래 기준": lowSR.round(3),
        "위 기준": highSR.round(3),
        "이상치 수": cntSR,
        "비율(%)": (cntSR / len(dataDF) * 100).round(2),
    })

    ## => 정리한 표를 돌려줌
    return outDF


## =========================================
## 함수기능 : 한 열의 히스토그램과 박스그래프를 나란히 그림
## 함수이름 : draw_dist
## 매개변수 : dataDF - 데이터프레임
##            col    - 그릴 열 이름
##            bins   - 히스토그램의 구간 수 (기본값 30)
## 함수결과 : 없음 (그래프 출력)
## =========================================
def draw_dist(dataDF, col, bins=30):
    ## => 1행 2열의 그래프 영역 만들기
    fig, axes = plt.subplots(1, 2, figsize=(10, 3))

    ## => 왼쪽 : 히스토그램 (분포의 모양)
    dataDF[col].plot(kind="hist", bins=bins, ax=axes[0], title=col + " 분포")

    ## => 오른쪽 : 박스그래프 (이상치)
    dataDF[col].plot(kind="box", vert=False, ax=axes[1], title=col + " 박스그래프")

    ## => 간격을 정리하고 화면에 표시
    plt.tight_layout()
    plt.show()


## =========================================
## 함수기능 : 한 열에서 IQR 규칙을 벗어난 행을 골라냄
## 함수이름 : get_outlier
## 매개변수 : dataDF - 데이터프레임
##            col    - 살펴볼 열 이름
##            k      - IQR에 곱하는 배수 (기본값 1.5)
## 함수결과 : 이상치인 행만 모은 데이터프레임
## =========================================
def get_outlier(dataDF, col, k=1.5):
    ## => 사분위수와 IQR로 아래 기준과 위 기준 구하기
    q1  = dataDF[col].quantile(0.25)
    q3  = dataDF[col].quantile(0.75)
    iqr = q3 - q1
    low, high = q1 - k * iqr, q3 + k * iqr

    ## => 기준을 벗어난 행 고르기
    mask  = (dataDF[col] < low) | (dataDF[col] > high)
    outDF = dataDF[mask]

    ## => 기준과 개수를 출력하고 이상치인 행을 돌려줌
    print(col, ": 기준", round(low, 3), "~", round(high, 3), "/ 이상치", len(outDF), "개")
    return outDF


## =========================================
## 함수기능 : 기준보다 큰 값을 나누어 자릿수 입력 실수를 바로잡음
## 함수이름 : fix_big_value
## 매개변수 : dataDF - 데이터프레임
##            col    - 고칠 열 이름
##            limit  - 이 값보다 크면 입력 실수로 봄
##            divide - 나눌 수 (기본값 10)
## 함수결과 : 값을 고친 새 데이터프레임 (원본은 그대로)
## =========================================
def fix_big_value(dataDF, col, limit, divide=10):
    ## => 원본을 바꾸지 않도록 복사
    newDF = dataDF.copy()

    ## => 기준보다 큰 값의 위치 찾기
    mask = newDF[col] > limit
    print(col, ":", mask.sum(), "개 수정")

    ## => 그 값만 나누어 바로잡기
    newDF.loc[mask, col] = newDF.loc[mask, col] / divide

    ## => 고친 데이터프레임을 돌려줌
    return newDF


## =========================================
## 함수기능 : IQR 규칙을 벗어난 값을 지우거나 기준값으로 바꿈
## 함수이름 : fix_outlier
## 매개변수 : dataDF - 데이터프레임
##            col    - 처리할 열 이름
##            how    - drop(행 삭제), clip(기준값으로 바꿈). 기본값 clip
##            k      - IQR에 곱하는 배수 (기본값 1.5)
## 함수결과 : 이상치를 처리한 새 데이터프레임 (원본은 그대로)
## =========================================
def fix_outlier(dataDF, col, how="clip", k=1.5):
    ## => 원본을 바꾸지 않도록 복사
    newDF = dataDF.copy()

    ## => 방법 이름이 틀리면 처리하지 않고 알려 줌
    if how not in ["drop", "clip"]:
        print("how는 drop, clip 중 하나 / 처리하지 않음")
        return newDF

    ## => 사분위수와 IQR로 아래 기준과 위 기준 구하기
    q1  = newDF[col].quantile(0.25)
    q3  = newDF[col].quantile(0.75)
    iqr = q3 - q1
    low, high = q1 - k * iqr, q3 + k * iqr

    ## => 기준을 벗어난 값의 위치와 개수
    mask = (newDF[col] < low) | (newDF[col] > high)
    cnt  = mask.sum()

    ## => 방법에 따라 처리 : 행 삭제 또는 기준값으로 바꾸기
    if how == "drop":
        newDF = newDF[~mask]
    elif how == "clip":
        newDF[col] = newDF[col].clip(low, high)

    ## => 처리한 내용을 출력하고 데이터프레임을 돌려줌
    print(col, ": 이상치", cnt, "개 /", how, "/ 남은 행", len(newDF))
    return newDF


## =========================================
## 함수기능 : 왜도와 첨도를 구해 분포의 모양을 판단
## 함수이름 : check_shape
## 매개변수 : dataDF - 데이터프레임
##            cols   - 살펴볼 열 이름 목록 (None이면 숫자 열 전체)
## 함수결과 : 열마다 왜도, 첨도, 판단을 정리한 데이터프레임
## =========================================
def check_shape(dataDF, cols=None):
    ## => 살펴볼 숫자 열 정하기
    cols = get_num_cols(dataDF, cols)

    ## => 왜도와 첨도 구하기
    skewSR = dataDF[cols].skew()
    kurtSR = dataDF[cols].kurt()

    ## => 표로 정리
    shapeDF = pd.DataFrame({"왜도": skewSR.round(3), "첨도": kurtSR.round(3)})

    ## => 왜도의 크기로 판단 (뒤의 조건이 앞의 판단을 덮어씀)
    shapeDF["판단"] = "대칭에 가까움"
    shapeDF.loc[skewSR.abs() >= 0.5, "판단"] = "약간 치우침"
    shapeDF.loc[skewSR.abs() >= 1, "판단"] = "크게 치우침"

    ## => 정리한 표를 돌려줌
    return shapeDF


## =========================================
## 함수기능 : 한 열의 로그 값을 새 열로 추가
## 함수이름 : add_log
## 매개변수 : dataDF - 데이터프레임
##            col    - 로그 변환할 열 이름
## 함수결과 : '열 이름_log' 열이 추가된 새 데이터프레임 (원본은 그대로)
## =========================================
def add_log(dataDF, col):
    ## => 원본을 바꾸지 않도록 복사
    newDF = dataDF.copy()

    ## => 0 이하인 값이 있으면 로그를 구할 수 없으므로 그대로 돌려줌
    if (newDF[col] <= 0).any():
        print(col, ": 0 이하인 값이 있어 로그 변환을 하지 않음")
        return newDF

    ## => 로그 값을 새 열로 추가
    newDF[col + "_log"] = np.log(newDF[col])

    ## => 변환 전과 후의 왜도를 출력
    print(col, ": 왜도", round(newDF[col].skew(), 3), "→", round(newDF[col + "_log"].skew(), 3))

    ## => 열이 추가된 데이터프레임을 돌려줌
    return newDF


## =========================================
## 함수기능 : 전처리 흐름을 한 번에 실행해 열마다 처리 방법을 판단
## 함수이름 : check_all
## 매개변수 : dataDF - 데이터프레임
##            cols   - 살펴볼 열 이름 목록 (None이면 숫자 열 전체)
## 함수결과 : 열마다 평균, 중앙값, 이상치 수, 왜도, 첨도, 판단을 정리한 데이터프레임
## =========================================
def check_all(dataDF, cols=None):
    ## => 앞에서 만든 세 함수의 결과 받기
    centerDF = check_center(dataDF, cols)
    outDF    = count_outlier(dataDF, cols)
    shapeDF  = check_shape(dataDF, cols)

    ## => 필요한 열만 모아 한 표로 정리
    reportDF = pd.DataFrame({
        "평균": centerDF["평균"],
        "중앙값": centerDF["중앙값"],
        "이상치 수": outDF["이상치 수"],
        "왜도": shapeDF["왜도"],
        "첨도": shapeDF["첨도"],
    })

    ## => 기본 판단 : 대칭이고 이상치가 거의 없는 경우
    reportDF["판단"] = "평균과 표준편차로 요약"

    ## => 약간 치우친 경우
    reportDF.loc[reportDF["왜도"].abs() >= 0.5, "판단"] = "약간 치우침. 중앙값도 확인"

    ## => 이상치가 많거나(1% 이상) 첨도가 큰(3 이상) 경우
    many = (outDF["비율(%)"] >= 1) | (reportDF["첨도"] >= 3)
    reportDF.loc[many, "판단"] = "중앙값과 IQR로 요약"

    ## => 크게 치우친 경우
    reportDF.loc[reportDF["왜도"].abs() >= 1, "판단"] = "로그 변환"

    ## => 평균과 중앙값의 차이가 크고 이상치가 있는 경우 (가장 먼저 확인할 것)
    doubt = (centerDF["판단"] == "차이 큼") & (outDF["이상치 수"] > 0)
    reportDF.loc[doubt, "판단"] = "이상치 먼저 확인"

    ## => 정리한 표를 돌려줌
    return reportDF


## =========================================
## 함수기능 : 그룹별로 한 열의 개수, 평균, 중앙값, 표준편차를 구함
## 함수이름 : group_summary
## 매개변수 : dataDF - 데이터프레임
##            group  - 그룹을 나누는 열 이름
##            col    - 요약할 열 이름
## 함수결과 : 그룹마다 개수, 평균, 중앙값, 표준편차를 정리한 데이터프레임
## =========================================
def group_summary(dataDF, group, col):
    ## => 그룹별로 개수, 평균, 중앙값, 표준편차 구하기
    sumDF = dataDF.groupby(group)[col].agg(["count", "mean", "median", "std"])

    ## => 열 이름을 우리말로 바꾸고 소수 3자리로 정리
    sumDF.columns = ["개수", "평균", "중앙값", "표준편차"]
    sumDF = sumDF.round(3)

    ## => 정리한 표를 돌려줌
    return sumDF


## =========================================
## 함수기능 : 연속형 열을 구간으로 나누어 범주형 열을 추가
## 함수이름 : add_bins
## 매개변수 : dataDF - 데이터프레임
##            col    - 구간으로 나눌 열 이름
##            bins   - 구간의 경계 목록
##            labels - 구간의 이름 목록 (경계보다 1개 적음)
## 함수결과 : '열 이름_bin' 열이 추가된 새 데이터프레임 (원본은 그대로)
## =========================================
def add_bins(dataDF, col, bins, labels):
    ## => 원본을 바꾸지 않도록 복사
    newDF = dataDF.copy()

    ## => 경계에 따라 구간으로 나누어 새 열로 추가 (이상 ~ 미만)
    newDF[col + "_bin"] = pd.cut(newDF[col], bins=bins, labels=labels, right=False)

    ## => 구간마다의 개수를 출력
    print(newDF[col + "_bin"].value_counts().sort_index().to_dict())

    ## => 열이 추가된 데이터프레임을 돌려줌
    return newDF


## =========================================
## 함수기능 : 한 열을 표준화한 값을 새 열로 추가
## 함수이름 : add_zscore
## 매개변수 : dataDF - 데이터프레임
##            col    - 표준화할 열 이름
## 함수결과 : '열 이름_z' 열이 추가된 새 데이터프레임 (원본은 그대로)
## =========================================
def add_zscore(dataDF, col):
    ## => 원본을 바꾸지 않도록 복사
    newDF = dataDF.copy()

    ## => 평균과 표준편차 구하기
    m, s = newDF[col].mean(), newDF[col].std()

    ## => (값 - 평균) ÷ 표준편차를 새 열로 추가
    newDF[col + "_z"] = (newDF[col] - m) / s

    ## => 열이 추가된 데이터프레임을 돌려줌
    return newDF


## =========================================
## 함수기능 : 범주형 열의 값마다 개수와 비율을 구함
## 함수이름 : count_category
## 매개변수 : dataDF - 데이터프레임
##            col    - 살펴볼 열 이름
## 함수결과 : 값마다 개수와 비율(%)을 정리한 데이터프레임
## =========================================
def count_category(dataDF, col):
    ## => 값마다 개수와 비율 구하기
    cntSR   = dataDF[col].value_counts()
    ratioSR = dataDF[col].value_counts(normalize=True)

    ## => 표로 정리 (비율은 %)
    catDF = pd.DataFrame({"개수": cntSR, "비율(%)": (ratioSR * 100).round(2)})

    ## => 정리한 표를 돌려줌
    return catDF
