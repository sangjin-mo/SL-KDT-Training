# DAY02 분포의 모양과 그룹별 요약

2026년 12월 15일. 평균 하나로 데이터를 판단하지 않고 **분포를 그린 뒤, 통계량으로 확인하고, 그룹과 시간으로 다시 나누는 과정**을 학습했다. 사출 성형 데이터로 분포와 시간의 흐름을 살피고, Auto MPG로 기술통계 분석을 연결했다.

## 자료와 실행 순서

| 자료 | 복습할 내용 |
| --- | --- |
| [DAY02 강의 PDF](MATERIALS/DAY02_분포의_모양과_그룹별_요약.pdf) | 54쪽. 분포 6~35쪽, 그룹·시간 요약 36~52쪽, Auto MPG 실습 53쪽 |
| [Matplotlib 보충 PDF](MATERIALS/%5B보충%5D_데이터_시각화_Matplotlib.pdf) | 118쪽. 그래프 종류, 반환 객체, 여러 축 배치와 눈금 |
| [분포의 모양 실습](ex01_분포의_모양.ipynb) | 히스토그램, 왜도·첨도, 로그 변환, 두 봉우리 |
| [그룹과 시간 실습](ex02_그룹과_시간으로_요약하기.ipynb) | `groupby`, `rolling`, `resample` |
| [Auto MPG 분석 실습](ex03_분석_실습_auto_mpg.ipynb) | 전처리부터 지역·실린더·연식별 비교, 사실→의미→다음 확인 |
| [Matplotlib 정리 노트](MATPLOTLIB_NOTES.md) | 그래프 선택, 반환값 추출, 축·범례·배치 |
| [펭귄 복습 문제](%5B복습문제%5D_1215_penguins.ipynb) | 스스로 계산하고 해석하는 원본 문제 |

아래 코드는 이 `DAY02` 폴더를 작업 위치로 사용한다. 수업 노트북의 커널은 `STAT_PY312`이며 `pandas`, `numpy`, `matplotlib`, `scipy`, `koreanize_matplotlib`을 사용한다. 각 코드 블록은 위에서부터 이어서 실행한다. 실습 파일에 남은 미작성 답안은 직접 작성할 부분이다.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib

moldDF = pd.read_csv("../DATA/CSV/molding.csv")
autoDF = pd.read_csv("../DATA/CSV/auto_mpg.csv")
print("사출 성형:", moldDF.shape)
print("자동차:", autoDF.shape)

# 수업에서 확인한 두께의 소수점 입력 실수만 수정한다.
beforeSR = moldDF["thickness"].copy()
mask = moldDF["thickness"] > 10
print("수정할 두께:", mask.sum())
moldDF.loc[mask, "thickness"] /= 10
```

실제 데이터는 사출 성형 **2,400행·17열**, 자동차 **398행·9열**이며 두께 수정 대상은 **12개**다. 단순히 값이 크다는 이유가 아니라 수업에서 확인한 입력 오류 기준으로 수정한다.

## 1. 기술통계의 다섯 질문

| 질문 | 계산·그래프 | 결과를 읽는 기준 |
| --- | --- | --- |
| 대표하는 값은 무엇인가? | `mean`, `median`, `mode` | 평균과 중앙값의 차이, 자주 관측되는 값 |
| 얼마나 흩어져 있는가? | `std`, `quantile`, IQR | 중심과 함께 단위·퍼짐을 확인 |
| 이상한 값은 없는가? | 상자그림, 1.5 × IQR | 후보를 찾은 뒤 기록 오류인지 실제 값인지 확인 |
| 어떤 모양인가? | 히스토그램, `skew`, `kurt`, 로그 | 봉우리·꼬리·극단성을 함께 확인 |
| 그룹과 시간에 따라 다른가? | `groupby`, `rolling`, `resample` | 전체 요약이 가리는 차이와 흐름을 확인 |

## 2. 히스토그램은 위치·봉우리·꼬리를 함께 본다

막대그래프는 범주별 값을 비교한다. 히스토그램은 수치형 값을 구간으로 나누고 **구간별 관측 수**를 센다. `bins`를 바꾸면 같은 데이터도 다르게 보이므로 한 설정만 보고 분포를 확정하지 않는다.

```python
fig, axes = plt.subplots(1, 2, figsize=(10, 3))
moldDF["pressure"].plot(kind="hist", bins=30, ax=axes[0], title="사출 압력")
moldDF["cycle_time"].plot(kind="hist", bins=30, ax=axes[1], title="사이클 타임")
axes[0].set_xlabel("압력 (bar)")
axes[1].set_xlabel("시간 (초)")
for ax in axes:
    ax.set_ylabel("제품 수")
fig.tight_layout()
plt.show()
```

사출 압력은 약 800bar 주변에 모이며 좌우 치우침이 작다. 사이클 타임은 오른쪽으로 긴 꼬리를 가진다. 봉우리가 여러 개라면 서로 다른 집단의 혼합을 의심하고 라인·근무조·공급사로 나눠 본다. 봉우리 수만으로 집단의 수가 확정되는 것은 아니다.

## 3. 왜도는 방향과 치우침을 수치로 확인한다

| 왜도 | 읽는 법 |
| --- | --- |
| 음수 | 왼쪽 꼬리가 긴 경향 |
| 0 근처 | 좌우 치우침이 작음. 정규분포라는 증거로는 부족 |
| 양수 | 오른쪽 꼬리가 긴 경향 |

수업에서는 절댓값 1을 큰 치우침의 참고 기준으로 사용했다. 분포의 모양은 그래프와 함께 판단한다. 평균과 중앙값의 대소 관계는 흔한 경향이며 모든 분포에 성립하는 규칙은 아니다.

```python
numDF = moldDF.select_dtypes(include="number").drop(columns="shot_id")
skewSR = numDF.skew()
print(skewSR.sort_values(ascending=False).round(3))
print("치우침의 크기 순서")
print(skewSR.abs().sort_values(ascending=False).round(3))
print("두께 수정 전후:", round(beforeSR.skew(), 3), round(moldDF["thickness"].skew(), 3))
```

사출 압력 왜도는 **-0.022**, 사이클 타임은 **1.678**이다. 두께는 수정 전 **14.045**에서 수정 후 **0.088**로 줄었다. 잘못된 값 소수가 분포 요약을 크게 바꿀 수 있다. `shot_id`는 숫자로 저장되어도 식별자이므로 크기를 분석할 열에서 제외했다.

## 4. 첨도는 정규분포와 비교한 꼬리의 극단성을 본다

`pandas.Series.kurt()`는 **정규분포 기준이 0인 초과첨도**다. 보충 PDF에서 설명하는 정규분포 기준 3의 원첨도와 혼동하지 않는다. 첨도만으로 봉우리 수나 이상치 유무를 단정하지 않는다.

```python
print(moldDF[["pressure", "mold_temp", "weight", "cool_time", "cycle_time"]].kurt().round(3))
print("근무조별 금형 온도 첨도")
print(moldDF.groupby("shift")["mold_temp"].apply(pd.Series.kurt).round(3))
```

| 열 | 초과첨도 | 그래프와 함께 확인할 점 |
| --- | ---: | --- |
| 사출 압력 | 0.118 | 기준 0에 비교적 가까운 꼬리 특성 |
| 금형 온도 | 0.911 | 근무조별 퍼짐이 다른 집단의 혼합 여부 |
| 제품 무게 | -1.584 | 히스토그램에서 두 봉우리, 라인별 차이 |
| 냉각 시간 | -1.186 | 비교적 고르게 퍼진 모양 |
| 사이클 타임 | 4.942 | 오른쪽 꼬리와 큰 값의 영향 |

## 5. 로그 변환은 큰 값 사이의 간격을 압축한다

`np.log()`는 자연로그이고 `np.exp()`는 역변환이다. 양수인 값에 사용한다. 0과 음수의 존재를 먼저 확인하며 결측값은 로그를 취해도 남는다. 변환 전후의 축 단위가 다르므로 평균이나 구간 폭을 같은 단위처럼 비교하지 않는다.

```python
moldDF["cycle_log"] = np.log(moldDF["cycle_time"])
print(moldDF[["cycle_time", "cycle_log"]].skew().round(3))

fig, axes = plt.subplots(1, 2, figsize=(10, 3))
moldDF["cycle_time"].plot(kind="hist", bins=40, ax=axes[0], title="변환 전")
moldDF["cycle_log"].plot(kind="hist", bins=40, ax=axes[1], title="로그 변환 후")
axes[0].set_xlabel("사이클 타임 (초)")
axes[1].set_xlabel("자연로그 값")
fig.tight_layout()
plt.show()
```

사이클 타임 왜도는 **1.678 → 0.139**다. 큰 값의 영향과 오른쪽 치우침이 완화됐다. 로그 변환이 모든 분포를 정규분포로 만들거나, 집단 혼합을 해결하는 것은 아니다.

## 6. 두 봉우리는 그룹별로 나눠 확인한다

```python
lineDF = moldDF.groupby("line")["weight"].agg(["count", "mean", "std", "skew"])
print(lineDF.round(3))

# 같은 구간 경계를 써야 두 집단의 위치를 비교하기 쉽다.
edges = np.linspace(moldDF["weight"].min(), moldDF["weight"].max(), 31)
fig, ax = plt.subplots(figsize=(8, 3))
for line, group in moldDF.groupby("line"):
    ax.hist(group["weight"], bins=edges, alpha=0.6, label=line)
ax.set(xlabel="제품 무게 (g)", ylabel="제품 수", title="라인별 제품 무게")
ax.legend(title="라인")
plt.show()
```

라인 A 평균은 **50.00g**, B는 **51.99g**이며 표준편차는 각각 약 **0.35g**이다. 전체 평균 **50.99g** 하나로는 각 라인의 중심을 설명하기 어렵다. 막대 높이에는 그룹별 관측 수의 차이도 반영된다.

## 7. groupby는 개수·중심·퍼짐을 함께 비교한다

```python
print(moldDF.groupby("supplier")["strength"].describe().round(2))
print(moldDF.groupby(["line", "shift"])["mold_temp"].agg(["count", "mean", "std"]).round(2))
print(moldDF.groupby("result")["strength"].agg(["count", "mean", "median"]).round(2))
```

`count`는 해당 열의 비결측값 개수다. `size()`는 결측 여부와 관계없이 그룹의 행을 센다. 두 기준의 결과는 여러 단계의 인덱스를 가지므로 `.loc[("A", "야간"), "std"]`처럼 조합을 지정한다. `.unstack()`으로 마지막 인덱스를 열로 펼칠 수도 있다.

금형 온도 표준편차는 주간 약 **2.01℃**, 야간 약 **3.92℃**로 다르다. 평균 차이뿐 아니라 퍼짐과 관측 수도 비교해야 한다. 평균 차이가 표준편차보다 작다는 사실만으로 차이가 없다고 결론 내리지는 않는다. 차이의 불확실성은 이후 추정·검정에서 다룬다.

## 8. rolling과 resample의 차이

| 도구 | 묶는 기준 | 결과 |
| --- | --- | --- |
| `rolling(120).mean()` | 최근 120개 관측, 겹치는 창 | 관측 시점별 매끈한 흐름 |
| `resample("D").mean()` | 달력의 하루, 겹치지 않는 묶음 | 하루당 요약값 |
| `resample("W").mean()` | 주 단위 | 주별 요약값 |
| `resample("ME").mean()` | 월말 기준 | 월별 요약값 |

```python
moldDF["datetime"] = pd.to_datetime(moldDF["datetime"])
timeDF = moldDF.set_index("datetime").sort_index()
tempSR = timeDF["mold_temp"]
rollSR = tempSR.rolling(120).mean()

ax = tempSR.plot(figsize=(10, 3), alpha=0.3, label="원래 온도")
rollSR.plot(ax=ax, color="red", label="120개 이동평균")
ax.set_ylabel("금형 온도 (℃)")
ax.legend()
plt.show()

print("첫 119개 결측:", rollSR.iloc[:119].isna().all())
print("9월 10일 이동평균의 일평균:", rollSR.loc["2026-09-10"].mean())
print("10월 10일 이동평균의 일평균:", rollSR.loc["2026-10-10"].mean())
print(tempSR.resample("D").agg(["count", "mean", "std"]).head())

ngDailySR = timeDF["result"].eq("NG").resample("D").sum()
print("일별 NG 건수 합계:", ngDailySR.sum())
```

이 데이터는 **24분 간격**이므로 120개는 약 이틀 분량이다. 기본 설정에서는 처음 119개가 `NaN`이며 큰 창은 더 매끈하지만 변화를 늦게 따른다. 측정 간격이 불규칙하면 120개를 이틀이라고 부를 수 없다. `rolling("2D")`처럼 기간으로 지정하는 방식과 구분한다.

9월 10일과 10월 10일의 이동평균 일평균은 **59.79℃ → 62.95℃**, 약 **3.16℃ 상승**이다. 두 시점의 비교와 전체 시간 추세는 선그래프로 함께 확인한다. 불량 건수를 비교할 때는 날짜별 생산량도 확인해야 하며, 필요하면 불량 비율을 계산한다.

## 9. Auto MPG: 전처리부터 비교까지

### 문자로 읽힌 마력을 숫자로 바꾸기

```python
print(autoDF["horsepower"].dtype)
autoDF["horsepower"] = pd.to_numeric(autoDF["horsepower"], errors="coerce")
print("마력 결측값:", autoDF["horsepower"].isna().sum())
autoDF["origin"] = autoDF["origin"].map({1: "USA", 2: "Europe", 3: "Japan"})
numCols = ["mpg", "displacement", "horsepower", "weight", "acceleration"]
print(autoDF[numCols].describe().round(2))
```

`horsepower`의 `?` 6개가 결측값이 되어 마력의 유효값은 **392개**다. 행 삭제는 하지 않으므로 전체는 398행이다. `origin`은 숫자 형태의 범주 코드다. 위 매핑 셀을 단독으로 두 번 실행하면 이미 바꾼 문자열이 키에 없어 결측값이 되므로 CSV부터 다시 읽는다.

### 중심·퍼짐·이상치 후보

연비 평균은 **23.51mpg**, 중앙값 **23.00mpg**, 표준편차 **7.82mpg**다. Q1 **17.5**, Q3 **29.0**, IQR **11.5mpg**로 가운데 50%의 범위를 확인했다. 단위가 다른 열의 표준편차는 직접 비교하지 않고, 양수의 비율척도인 이 자료에서는 `std / mean`으로 상대적인 퍼짐을 비교했다.

```python
hpSR = autoDF["horsepower"]
q1, q3 = hpSR.quantile([0.25, 0.75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
outDF = autoDF.loc[(hpSR < low) | (hpSR > high), ["car name", "horsepower", "cylinders", "mpg"]]
print("마력 기준:", low, high, "후보:", len(outDF))
print(outDF.sort_values("horsepower", ascending=False))
print("변환 전후 왜도:", round(hpSR.skew(), 3), round(np.log(hpSR).skew(), 3))
```

마력의 하한은 **-1.5hp**, 상한은 **202.5hp**, 후보는 **10대**다. 모두 8기통이고 208~230hp여서 실제 고마력 차량일 가능성을 확인할 단서가 있다. 실습에서는 유지하되 기록 정확성은 차량 제원과 대조할 수 있다. 로그 변환으로 왜도는 **1.087 → 0.370**으로 줄었다.

### 지역·실린더·연식으로 다시 비교하기

```python
regionDF = autoDF.groupby("origin")["mpg"].agg(["count", "mean", "median", "std"])
compareDF = autoDF.groupby(["origin", "cylinders"])["mpg"].mean().unstack()
print(regionDF.round(2))
print("같은 4기통:", compareDF[4].round(2))
yearMeanSR = autoDF.groupby("model year")["mpg"].mean().sort_index()
fig, ax = plt.subplots(figsize=(8, 3))
yearMeanSR.plot(ax=ax, marker="o", title="연식별 평균 연비", ylabel="연비 (mpg)")
plt.show()
```

| 제조 지역 | 전체 대수 | 전체 평균 mpg | 4기통 평균 mpg |
| --- | ---: | ---: | ---: |
| Europe | 70 | 27.89 | 28.41 |
| Japan | 79 | 30.45 | 31.60 |
| USA | 249 | 20.08 | 27.84 |

일본과 미국의 평균 차이는 전체 **10.37mpg**에서 같은 4기통끼리 **3.76mpg**로 줄었다. 지역별 전체 평균에는 실린더 구성의 차이도 섞여 있다. 연식별 평균은 1970년 **17.69mpg**에서 1982년 **31.71mpg**로 높아졌지만, 매년 증가한 것은 아니다. 같은 자동차를 여러 해 추적한 결과와 구분한다.

## 10. 해석은 사실 → 의미 → 다음 확인

Auto MPG 결과를 예로 들면 다음 세 문장을 연결할 수 있다.

1. **사실:** 마력 왜도는 로그 변환 전 1.087에서 변환 후 0.370으로 줄었다.
2. **의미:** 큰 값 사이의 간격이 압축되면서 오른쪽 치우침이 완화되었다.
3. **다음 확인:** 실린더 수별로 나누었을 때도 같은 치우침이 있는지 확인한다.

사실에는 출력에서 확인한 수치와 그래프의 관측을 쓴다. 의미에는 그 결과가 무엇을 시사하는지 적고, 다음 확인에는 구체적인 추가 계산이나 비교를 적는다. 펭귄 문제의 계산·해석 작성란은 직접 작성할 수 있도록 원본을 유지한다.

## 다시 확인할 질문

- 왜도가 0에 가까워도 왜 히스토그램을 봐야 하는가?
- 로그 변환으로 치우침과 두 봉우리를 모두 해결할 수 있는가?
- 그룹 평균 옆에 `count`와 `std`를 같이 적는 이유는 무엇인가?
- 관측 수 기준 이동평균과 일별 집계는 어떻게 다른가?
- 지역별 연비를 같은 4기통으로 비교하면 차이가 줄어드는 이유는 무엇인가?
- `plt.hist()`의 반환값으로 최다 구간을 어떻게 찾는가? [그래프 객체 정리](MATPLOTLIB_NOTES.md#3-그래프를-그린-뒤-값-꺼내기)에서 복습한다.
