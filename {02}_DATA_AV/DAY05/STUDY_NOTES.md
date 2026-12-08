# DAY05 데이터 시각화 학습 노트

2026년 12월 8일 실습. 설비 센서와 타이타닉 데이터를 사용해 **필요한 행·열 선택 → 숫자 확인 → 그래프 작성 → 근거를 들어 해석**하는 방법을 연습했다.

| 실습 | 내용 |
| --- | --- |
| [pandas 그래프](ex_df_plot.ipynb) | 설비별 고장 건수, 71번 설비의 진동 변화와 센서 분포, 전압과 다른 센서값의 관계 |
| [Matplotlib 기본](ex_matplot_01.ipynb) | 진동 관측값 10개와 그 값을 1.5배한 선을 겹쳐 그린 뒤 [이미지](Vibration비교.jpg)로 저장 |
| [설비 그래프와 해석](ex_test01.ipynb) | 부품별 고장 건수, 99번 설비의 압력 변화, 전체 설비의 진동 분포 |
| [타이타닉 복습문제](%5B복습문제%5D_1208_titanic.ipynb) | 성별·객실 등급·연령대에 따른 생존 비교, 나이·요금 분포, 나이와 요금의 관계, [어린이 생존 그래프](child.png) 저장 |

## 1. 데이터 확인과 선택

DAY05 폴더에서 노트북을 실행한다. `koreanize_matplotlib`는 그래프의 한글 제목과 축 이름을 표시하는 데 사용한다.

```python
import pandas as pd
import matplotlib.pyplot as plt
import koreanize_matplotlib

teleDF = pd.read_csv("../DATA/CSV/telemetry.csv")
failDF = pd.read_csv("../DATA/CSV/failures.csv")
titanicDF = pd.read_csv("../DATA/CSV/titanic_train.csv")

print(titanicDF.shape)       # (891, 12)
print(titanicDF.head())
```

| 할 일 | 다시 쓸 코드 | 반환값 또는 쓰임 |
| --- | --- | --- |
| 열 하나 선택 | `df["pressure"]` | Series. 평균이나 분포를 구할 때 사용 |
| 여러 열 선택 | `df[["datetime", "pressure"]]` | DataFrame. 두 열을 그래프의 축으로 지정할 때 사용 |
| 조건에 맞는 행과 열 선택 | `df.loc[df["machineID"] == 99, ["datetime", "pressure"]]` | 99번 설비의 측정 시각과 압력 |
| 위치 기준으로 앞부분 선택 | `df.iloc[:50]` | 앞 50행. 시계열의 처음 50건이 필요하면 시간순으로 먼저 정렬 |
| 조건을 만족하는 인원 세기 | `(df["Age"] < 10).sum()` | 조건을 만족한 `True`의 수 |
| 값별 개수와 표시 순서 | `df["Survived"].value_counts().sort_index()` | `0 → 1` 순으로 정렬된 사망·생존 인원 |
| 값이 큰 기록부터 보기 | `df.sort_values("pressure", ascending=False).head(20)` | 높은 압력부터 20행 |
| 인덱스 이름으로 값 찾기 | `survSR.loc[1]` | 인덱스 이름이 1인 생존자 수 |

`sort_index()`와 `sort_values()`는 정렬한 결과를 반환한다. 뒤에서도 정렬 결과를 사용하려면 변수에 대입하거나 `value_counts().sort_index()`처럼 이어서 호출한다. `reset_index(drop=True)`는 행 이름을 0부터 다시 매긴다. 시간축이 필요하면 `datetime` 열을 지정한다.

## 2. 질문에 맞는 그래프 선택

| 질문 | 그래프 | 코드 형태 | 읽을 항목 |
| --- | --- | --- | --- |
| 어느 종류가 더 많은가 | 막대그래프 | `counts.plot(kind="bar", rot=0)` | 막대 높이와 범주별 차이 |
| 시간에 따라 값이 어떻게 변하는가 | 선그래프 | `df.plot(kind="line", x="datetime", y="pressure")` | 추세, 최고·최저 시점, 높은 값이 이어진 구간 |
| 값이 어느 범위에 모이는가 | 히스토그램 | `sr.plot(kind="hist", bins=20)` | 가장 높은 구간, 퍼진 범위, 드문 값 |
| 두 숫자 변수가 함께 변하는가 | 산점도 | `df.plot(kind="scatter", x="Age", y="Fare", alpha=0.4)` | 점의 방향, 밀집 영역, 떨어진 점 |

### 막대그래프와 히스토그램

```python
failSR = failDF["failure"].value_counts().sort_index()
print(failSR)
failSR.plot(kind="bar", title="부품별 고장 건수",
            xlabel="부품", ylabel="고장 건수", rot=0)
plt.show()

ageSR = titanicDF["Age"]
mean_age = ageSR.mean()
print(f"나이가 기록된 승객 {ageSR.count()}명, 평균 {mean_age:.2f}살")
ageSR.plot(kind="hist", bins=16, range=(0, 80),
           title="타이타닉 승객의 나이 분포", xlabel="나이", ylabel="승객 수",
           grid=True, edgecolor="black")
plt.axvline(mean_age, color="red", linestyle="--")
plt.show()
```

- 막대그래프의 가로축은 부품이나 생존 여부처럼 범주를 나타낸다. 두 그래프의 높이를 비교할 때 같은 `ylim`을 적용한다.
- 히스토그램의 가로축은 수치 구간이다. `bins=16, range=(0, 80)`이면 구간 너비는 5살이다. `range=(0, 100)`으로 요금 히스토그램을 그리면 해당 범위의 데이터만 구간별로 집계한다.

### 선그래프와 수평 기준선

```python
cond = teleDF["machineID"] == 99
tele99DF = teleDF.loc[cond, ["datetime", "pressure"]].copy()
tele99DF["datetime"] = pd.to_datetime(tele99DF["datetime"])
tele99DF = tele99DF.sort_values("datetime")
mean99 = tele99DF["pressure"].mean()

high20 = tele99DF.sort_values("pressure", ascending=False).head(20)
print(high20)

ax = tele99DF.plot(
    kind="line", x="datetime", y="pressure",
    title="99번 설비의 시간에 따른 압력 변화",
    xlabel="측정 시각", ylabel="압력", figsize=(18, 4)
)
ax.axhline(mean99, color="red", linestyle="--", label=f"평균 {mean99:.2f}")
ax.legend()
plt.show()
```

압력만 담은 Series를 그리면 인덱스가 가로축에 쓰인다. 위 예제는 측정 시각과 압력을 모두 담은 DataFrame으로 그려 날짜를 가로축에 표시한다. 높은 압력 20건은 별도로 출력하고, 선을 그리는 데이터는 시간순으로 둔다. 평균선 위치에는 계산한 평균을 사용하고, 소수 둘째 자리 표시는 범례에서 처리한다.

### 산점도와 그림 저장

```python
titanicDF.plot(
    kind="scatter", x="Age", y="Fare", alpha=0.4, s=12,
    title="승객의 나이와 요금", xlabel="나이", ylabel="요금", grid=True
)
highFareDF = titanicDF[titanicDF["Fare"] >= 200]
print(highFareDF["Pclass"].value_counts())
plt.show()
```

그래프 파일은 `plt.savefig("child.png", dpi=150)`처럼 **`plt.show()` 전에** 저장한다. 상대 경로로 저장하면 노트북 커널의 현재 작업 폴더에 파일이 생긴다.

| 스타일 | 코드 | 효과 |
| --- | --- | --- |
| 선 색·모양·굵기 | `color="blue", linestyle="--", linewidth=1` | 파란 점선과 선 굵기 지정 |
| 선 위의 마커 | `marker="o", markersize=4` | 관측 위치에 원을 표시 |
| 마커 안쪽·테두리 | `markerfacecolor="white", markeredgecolor="blue"` | 선 위 마커의 색을 각각 지정 |
| 선 스타일 줄임 표기 | `plt.plot(values, "ro--")` | 빨간색 원 마커를 점선으로 연결 |
| 산점도의 점 크기·투명도 | `s=12, alpha=0.4` | 점이 많이 겹치는 영역을 읽기 쉽게 표시 |
| 산점도의 점 모양·테두리 | `marker="o", edgecolors="gray", linewidths=0.5` | 점과 테두리의 모양을 지정 |
| 산점도에서 수치 열로 색상 지정 | `c="pressure", colormap="viridis"` | 압력의 크기를 색으로 표시 |
| 수평선·수직선 | `plt.axhline(y값)`, `plt.axvline(x값)` | 평균값 또는 특정 시점 표시 |

선 형식 문자열에 색을 넣었다면 같은 호출에는 그 색 지정만 사용한다. 산점도는 모든 점을 한 색으로 칠할 때 `color`, 열의 값에 따라 색을 달리할 때 `c`를 사용한다.

## 3. 실습 결과와 해석

| 질문 | 관찰과 해석 | 다음에 확인할 것 |
| --- | --- | --- |
| 어떤 부품의 고장이 많았나 | 53건 중 `comp2`와 `comp4`가 각각 14건, `comp1`이 13건, `comp3`가 12건이다. 최대와 최소의 차이는 2건이다. | 고장 건수를 설비와 발생 시점별로 다시 나눠 본다. |
| 99번 설비의 압력은 언제 높았나 | 전체 평균은 100.94이고, 2015년 3월 2일 23시에 최고 149.02를 기록했다. 3월 3일 일평균도 130.75로 높았다. | 같은 시각의 오류·고장 기록과 대조한다. |
| 전체 설비의 진동값은 어디에 모였나 | 40 부근에 모였고, 30~50에 전체의 93.8%가 들어갔다. 25 미만은 0.12%, 55 초과는 0.82%였다. | 진동값이 큰 기록이 특정 설비나 시점에 모이는지 살펴본다. |
| 타이타닉 승객의 나이는 어디에 모였나 | 나이가 기록된 714명 중 387명이 20살 이상 40살 미만이고, 평균 나이는 29.70살이다. | 나이가 기록된 승객을 연령 구간으로 나누어 생존율을 비교한다. |
| 요금은 고르게 퍼졌나 | 요금 50 미만은 730명, 200 이상은 20명이고, 중앙값은 14.45였다. | 객실 등급별 요금 분포를 비교한다. |
| 나이와 요금은 함께 증가했나 | 산점도에서 뚜렷한 증가 경향은 약했고, 나이와 요금의 상관계수는 약 0.10이었다. 요금 200 이상인 20명은 모두 1등석이었다. | 같은 객실 등급 안에서 나이와 요금의 관계를 다시 확인한다. |

### 타이타닉의 생존 비교

아래 비교에서 생존율은 **해당 그룹의 생존자 수 ÷ 해당 그룹의 전체 승객 수**로 계산했다.

| 그룹 | 전체 인원 | 생존자 | 생존율 |
| --- | ---: | ---: | ---: |
| 전체 | 891 | 342 | 38.4% |
| 여성 | 314 | 233 | 74.2% |
| 남성 | 577 | 109 | 18.9% |
| 1등석 | 216 | 136 | 63.0% |
| 2등석 | 184 | 87 | 47.3% |
| 3등석 | 491 | 119 | 24.2% |
| 10살 미만 | 62 | 38 | 61.3% |

1. 전체 승객과 생존자의 성별 막대그래프를 비교하면 여성은 314명 중 233명이, 남성은 577명 중 109명이 생존해 여성의 생존율이 더 높았다.
2. 객실 등급별 막대그래프에서 3등석의 전체 인원이 491명으로 가장 많았고, 1등석의 생존자는 136명으로 가장 많았다.
3. 어린이와 전체 승객의 생존 여부 막대그래프를 비교하면 10살 미만 승객의 생존율은 61.3%로 전체 승객의 38.4%보다 약 22.9%포인트 높았다.

## 4. 강의자료에서 함께 복습할 내용

| 읽은 자료 | 다시 볼 부분 |
| --- | --- |
| `DAY03_데이터_추출.pdf` | 조건 필터링, `loc`·`iloc`, 인덱스 설정, 정렬, 관찰·해석·다음 확인 |
| `DAY04_05_그래프와_데이터_정리.pdf` | 그래프 네 가지, Matplotlib, 결측값과 자료형, 중복·이상값 확인 |
| `[보충]_선그래프_스타일_설정.pdf` | 마커와 선 스타일, 선 굵기, 여러 선의 스타일과 범례 |
| `[보충]_산점도_스타일_설정.pdf` | 점 크기와 투명도, 테두리, 값에 따른 색·크기, 그룹별 산점도 |

강의자료의 데이터 정리 부분도 복습했다. `titanicDF["Age"].isna().sum()`으로 누락된 나이 177건을 확인하고, 분포의 기준 인원은 `.count()`로 셀 수 있다. 문자열이 섞인 숫자 열은 `pd.to_numeric(sr, errors="coerce")`로 바꾼 뒤 새로 생긴 결측값을 확인한다. 중복은 `df.duplicated().sum()`으로 수를 세고, 이상값은 `.describe()`와 히스토그램으로 확인한 뒤 설비의 정상 범위나 측정 맥락을 기준으로 처리 여부를 판단한다.
