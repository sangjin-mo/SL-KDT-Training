# DAY03 데이터 분석 전처리 흐름과 함수

2026년 12월 16일. [전처리 수업 PDF](MATERIALS/DAY03_데이터_분석_전처리_흐름과_함수.pdf) 5쪽과 [함수 실습](ex05_전처리_함수_만들기.ipynb), [참고 구현](preprocess_code.py)을 연결해 정리한다. `preprocess.py`는 직접 구현하는 학습 파일이다.

## 1. 점검한 뒤 처리하고 다시 확인한다

| 순서 | 확인·처리 | 수업 함수 |
| --- | --- | --- |
| ① 구조 | 행·열, 중복, 자료형, 결측값, 열의 의미 | `check_basic`, `check_kind` |
| ② 자료형·표기 | 숫자·날짜 변환, 공백·대소문자 통일 | `to_number`, `to_date`, `fix_text` |
| ③ 결측·중복·범위 | 누락 처리, 중복 판별, 허용 범위 검사 | `fix_missing`, `fix_duplicate`, `check_range`, `fix_range` |
| ④ 분포 | 중심 차이, 후보 수, 히스토그램·상자그림 | `check_center`, `count_outlier`, `draw_dist` |
| ⑤ 이상치 후보 | 행을 직접 보고 오류 수정·유지·제외 결정 | `get_outlier`, `fix_big_value`, `fix_outlier` |
| ⑥ 모양 | 왜도·초과첨도 확인 | `check_shape` |
| ⑦ 방법 결정 | 요약 방법·로그 변환 검토 | `check_all`, `add_log` |

입력 오류가 확인된 값과 통계 기준에서 멀리 있는 실제 값은 다르게 처리한다. 자료형을 먼저 정리해야 숫자 계산에 포함되어야 할 열이 빠지는 문제를 발견할 수 있다. 처리 뒤에는 행 수·결측값·분포를 다시 확인한다.

## 2. 구조 확인 결과를 하나의 표로 반환하기

```python
import pandas as pd

def check_basic(dataDF):
    print("행, 열:", dataDF.shape)
    print("중복 행:", dataDF.duplicated().sum())
    infoDF = pd.DataFrame({
        "자료형": dataDF.dtypes.astype(str),
        "결측치": dataDF.isna().sum(),
        "고유값": dataDF.nunique(),
    })
    return infoDF

autoDF = pd.read_csv("../DATA/CSV/auto_mpg.csv")
infoDF = check_basic(autoDF)
print(infoDF)
```

`print()`는 화면에 보여 주고, `return`은 호출한 곳에 결과를 전달한다. `infoDF = pp.check_basic(autoDF)`로 표를 받은 뒤 다시 계산하거나 저장할 수 있다. `info()`는 자체적으로 정보를 출력하며 반환값은 `None`이므로 `print(df.info())`에서는 마지막에 `None`도 보일 수 있다.

## 3. 열 추출과 통계 결과를 DataFrame에 담기

```python
# 한 열은 Series, 열 이름의 리스트로 고르면 DataFrame이다.
mpgSR = autoDF["mpg"]
smallDF = autoDF[["mpg", "weight"]]

# 각 열을 하나씩 꺼낸다.
for col in smallDF.columns:
    column = smallDF[col]
    print(col, column.mean())

# 열 이름이 행 인덱스, 분산이 한 개 열인 표다.
varDF = autoDF.var(numeric_only=True).to_frame(name="분산")
print(varDF)
```

`var()`의 기본은 표본분산(`ddof=1`)이다. `numeric_only=True`는 숫자로 저장된 열을 고르는 옵션이며, 그 열이 분석할 측정값이라는 뜻은 아니다. 지역 코드·번호처럼 의미 없는 분산을 만들지 않도록 실제 분석에서는 대상 열을 정해 계산한다.

## 4. 문자로 읽힌 숫자와 숨은 결측값

```python
cleanDF = autoDF.copy()
print("마력 변환 전 자료형:", cleanDF["horsepower"].dtype)
cleanDF["horsepower"] = pd.to_numeric(cleanDF["horsepower"], errors="coerce")
print("변환 후 결측값:", cleanDF["horsepower"].isna().sum())
```

Auto MPG의 `horsepower`에는 `?`가 6개 있다. 문자열 `?`는 `isna()`에서 결측값으로 세지지 않지만 숫자로 변환하면 드러난다. 원본을 보관하고 변환이 실패한 값이 무엇인지 확인한 뒤 삭제·대체 기준을 정한다.

범주 표기는 `.str.strip()`으로 앞뒤 공백을 제거하고 `.str.upper()` 등으로 통일한다. 날짜는 `pd.to_datetime(..., errors="coerce")`로 바꿀 수 있고 실패한 값은 `NaT`가 된다. 잘못된 값을 결측값으로 바꿨다는 사실과 그 뒤의 처리 결정을 구분한다.

## 5. 함수의 반환값과 원본 유지

| 함수 분류 | 반환값 | 사용하는 방식 |
| --- | --- | --- |
| 점검 | 열별 요약 표 또는 후보 행 | 결과 변수에 담고 확인 |
| 정리·변환 | 새 DataFrame | 반환값을 다음 단계에 전달 |
| 그림 | 그래프 표시 | 축·단위·분포를 확인 |

아래는 같은 폴더의 참고 구현으로 반환값 사용법을 확인하는 예다.

```python
import preprocess_code as pp_reference

rawDF = pd.read_csv("../DATA/CSV/auto_mpg.csv")
numberDF = pp_reference.to_number(rawDF, "horsepower")
filledDF = pp_reference.fix_missing(numberDF, "horsepower", how="median")
print("원본 마력 자료형:", rawDF["horsepower"].dtype)
print("숫자 변환 뒤 결측:", numberDF["horsepower"].isna().sum())
print("중앙값 대체 뒤 결측:", filledDF["horsepower"].isna().sum())
```

중앙값 대체는 함수 사용 예시다. 실제 분석에서 사용할 방법은 누락 원인과 분석 목적을 보고 정한다. 값이 모두 같아 IQR이나 표준편차가 0인 경우, 모두 결측인 열, 관측 수가 적은 그룹도 확인해야 한다.

## 6. 수업 함수 찾아보기

| 함수 | 역할 |
| --- | --- |
| `get_num_cols(dataDF, cols=None)` | 통계를 낼 측정값 열 목록 |
| `to_number(dataDF, col)` | 숫자 형태 문자열 정리·수치형 변환 |
| `to_date(dataDF, col)` | 날짜형 변환 |
| `fix_text(dataDF, col, case="upper")` | 범주 표기 정리 |
| `fix_missing(dataDF, col, how="drop")` | 누락 삭제·평균·중앙값·최빈값 대체 |
| `fix_duplicate(dataDF)` | 중복 행 제거 |
| `check_range` / `fix_range` | 허용 범위 밖 행 확인 / 결측값으로 변경 |
| `check_center` | 평균·중앙값 차이와 IQR 비교 |
| `count_outlier` / `get_outlier` | IQR 기준 후보 개수 / 후보 행 |
| `draw_dist` | 히스토그램과 상자그림 |
| `fix_big_value` | 확인된 자릿수 오류 수정 |
| `fix_outlier` | 선택한 기준에 따라 후보 제외·경계값 조정 |
| `check_shape` / `check_all` | 모양 통계 / 점검 결과 통합 |
| `add_log` | 로그 값 열 추가 |
| `group_summary` | 그룹별 개수·중심·퍼짐 |
| `add_bins` | 연속형 값을 구간 범주로 변환 |
| `add_zscore` | 표준화한 열 추가 |

열의 종류를 고유값 개수로 자동 분류하는 것은 후보 분류다. 적은 정수 값이 실제 측정값일 수도 있고, 숫자 식별자의 개수가 적을 수도 있으므로 열의 뜻을 확인한다. 왜도 0.5·1, 이상치 비율 1% 등의 수업 기준도 자동 결론이 아니라 추가 점검을 돕는 참고값이다.

## 7. 모듈 경로와 수정한 함수 다시 불러오기

```python
import sys
import importlib

# 철자는 append다. 모듈 파일이 들어 있는 폴더를 넣는다.
utilsPath = r"C:\Users\KDS18\Desktop\KDT_19SL\UTILS"
if utilsPath not in sys.path:
    sys.path.append(utilsPath)
```

`import preprocess as pp`로 불러온 뒤 `print(pp.__file__)`로 실제 파일을 확인한다. 같은 이름의 파일이 `DAY03`와 `UTILS`에 있으면 다른 파일을 불러올 수 있다. 이미 불러온 모듈은 캐시에 남으므로 경로를 추가했다고 자동으로 교체되지 않는다.

선택한 모듈 파일을 수정·저장했다면 `importlib.reload(pp)`로 다시 불러온다. 이것은 기존 모듈을 다시 읽는 동작이다. `check_basic`과 `check_basis`처럼 정의와 호출 이름이 다르면 사용할 수 없으므로 철자도 맞춘다.

데이터 분석을 위한 정리와 머신러닝 준비는 범위가 다르다. 머신러닝에서는 범주 인코딩, 학습·평가 분리, 스케일링을 추가로 다루며, 학습 데이터에서 구한 처리 기준을 평가 데이터에 적용하도록 설계한다.
