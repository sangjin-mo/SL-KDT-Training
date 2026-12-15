# Matplotlib 보충 정리

2026년 12월 15일. [보충 PDF](MATERIALS/%5B보충%5D_데이터_시각화_Matplotlib.pdf)와 [예제 노트북](DAY02_MAT/DAY02_MAT)을 참고했다. 분포 분석에 필요한 그림을 선택하고, 반환 객체를 받아 실제 값을 확인하는 데 초점을 둔다.

## 1. 질문에 맞는 그래프 고르기

| 질문 | 그래프와 함수 | 확인할 점 |
| --- | --- | --- |
| 시간에 따라 어떻게 바뀌는가? | 선 `plot()` | 시간순 정렬, 기울기와 흐름 |
| 범주별 크기는 얼마인가? | 막대 `bar()`, `barh()` | 관측 수·평균·합계 중 무엇인지 |
| 두 수치형 변수는 어떤 관계인가? | 산점도 `scatter()` | 점의 위치·겹침, 관계가 인과는 아님 |
| 전체에서 차지하는 비중은? | 파이 `pie()` | 분모와 범주 수, 비중 비교 |
| 수치형 값은 어디에 몰리는가? | 히스토그램 `hist()` | 구간 경계·도수·꼬리·봉우리 |
| 중심과 퍼짐, 극단값 후보는? | 상자그림 `boxplot()` | Q1·중앙값·Q3·수염·후보 |
| 기준선과의 차이·누적 크기는? | 영역 `fill_between()` | 면적·겹침과 기준선 |
| 오차나 퍼짐을 함께 보려면? | 에러바 `errorbar()` | `yerr`가 표준편차인지 표준오차인지 명시 |

PDF 11~60쪽은 기본 그래프, 61~92쪽은 분포와 상자그림, 94~105쪽은 반환 객체에서 값 꺼내기, 106~118쪽은 여러 축과 눈금·이중 축을 다룬다.

## 2. Figure와 Axes를 나누어 생각하기

`Figure`는 전체 그림이며 `Axes`는 데이터를 그리는 한 칸이다. `plt.subplots()`로 먼저 칸을 만들고 `ax=`로 각 데이터를 어디에 그릴지 지정한다.

아래 코드는 `DAY02` 폴더에서 순서대로 실행한다.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib

autoDF = pd.read_csv("../DATA/CSV/auto_mpg.csv")
fig, axes = plt.subplots(1, 3, figsize=(12, 3))
axes[0].hist(autoDF["mpg"], bins=20)
axes[0].set(title="연비 분포", xlabel="연비 (mpg)", ylabel="자동차 수")
axes[1].boxplot(autoDF["mpg"].dropna())
axes[1].set(title="연비 상자그림", ylabel="연비 (mpg)")
axes[2].scatter(autoDF["weight"], autoDF["mpg"], s=10, alpha=0.5)
axes[2].set(title="무게와 연비", xlabel="무게 (파운드)", ylabel="연비 (mpg)")
fig.tight_layout()
plt.show()
```

한 줄 배치에서는 `axes[0]`처럼 접근하고, 2행 이상 배치에서는 `axes[행, 열]`로 접근한다. `axes.ravel()`로 펼치면 반복문으로 같은 설정을 적용하기 쉽다. `figsize`는 인치 단위다. `label=`은 범례 이름이고 `legend()`를 호출해야 표시된다.

## 3. 그래프를 그린 뒤 값 꺼내기

### 히스토그램: 도수, 구간 경계, 막대

```python
fig, ax = plt.subplots(figsize=(8, 3))
n, bins, patches = ax.hist(autoDF["mpg"].dropna(), bins=10, edgecolor="white")
ax.bar_label(patches, fmt="%.0f")
ax.set(xlabel="연비 (mpg)", ylabel="자동차 수", title="연비 구간별 도수")

freqDF = pd.DataFrame({"start": bins[:-1], "end": bins[1:], "count": n.astype(int)})
idx = n.argmax()
print(freqDF)
print("가장 많은 구간:", bins[idx], "~", bins[idx + 1], "/ 도수:", int(n[idx]))
print("도수 합계 일치:", n.sum() == autoDF["mpg"].count())
plt.show()
```

`n`과 `patches`는 구간 수만큼, `bins`는 구간 수보다 하나 더 많다. 위치 `idx`는 길이나 연비 자체가 아니다. 기본 구간은 시작을 포함하고 끝을 제외하며, 마지막 구간만 오른쪽 끝도 포함한다. `argmax()`는 동률이면 첫 번째 위치를 반환한다.

`density=True`는 단순한 비율이 아니라 **확률밀도**다. `막대 높이 × 구간 폭`의 합이 1이 된다. 서로 다른 집단의 분포를 비교할 때는 같은 구간 경계를 사용하고, 관측 수가 다르면 밀도로 비교할 필요도 검토한다.

### 막대그래프: 각 막대의 높이

```python
countSR = autoDF["cylinders"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(6, 3))
bars = ax.bar(countSR.index.astype(str), countSR.values)
ax.bar_label(bars)
heights = [bar.get_height() for bar in bars]
bars[int(np.argmax(heights))].set_color("coral")
ax.set(xlabel="실린더 수", ylabel="자동차 수", title="실린더 수별 자동차 대수")
print("막대 높이:", heights)
print("전체 대수:", int(sum(heights)))
plt.show()
```

`bar()`는 `BarContainer`를 돌려준다. 개별 막대는 `get_x()`, `get_width()`, `get_height()`로 위치·너비·높이를 확인한다. `barh()`에서는 막대의 길이가 `get_width()`에 해당한다.

### 상자그림: 선과 점의 좌표

```python
fig, ax = plt.subplots(figsize=(5, 3))
box = ax.boxplot(autoDF["mpg"].dropna())
low = box["whiskers"][0].get_ydata()
high = box["whiskers"][1].get_ydata()
print("Q1, Q3:", low[0], high[0])
print("아래·위 수염 끝:", low[1], high[1])
print("중앙값:", box["medians"][0].get_ydata()[0])
print("이상치 후보:", box["fliers"][0].get_ydata())
ax.set(title="연비 상자그림", ylabel="연비 (mpg)")
plt.show()
```

반환값은 `boxes`, `medians`, `whiskers`, `caps`, `fliers` 등을 담은 딕셔너리다. 위 코드는 세로 상자그림이므로 측정값은 `get_ydata()`에 있다. 가로 그림이면 `get_xdata()`로 읽는다.

수염 끝은 기본 1.5 × IQR 경계 안에서 가장 멀리 있는 **실제 관측값**이다. 계산한 경계 자체나 전체 최솟값·최댓값과 항상 같지는 않다. 후보 점 개수는 같은 값의 겹침 때문에 눈으로 보이는 점 개수와 다를 수 있다.

## 4. 여러 열과 여러 종류를 배치하기

```python
cols = ["mpg", "weight", "acceleration", "displacement"]
axes = autoDF[cols].hist(bins=20, layout=(2, 2), figsize=(9, 6))
for ax in axes.ravel():
    ax.set_ylabel("자동차 수")
plt.tight_layout()
plt.show()
```

열마다 범위가 다르면 `DataFrame.hist()`로 각각의 구간을 계산하는 편이 읽기 쉽다. 같은 축에 겹쳐 그릴 때는 단위·범위·구간 경계를 맞추어 비교한다. 여러 종류의 그림은 `subplots()`의 축을 각각 전달한다.

## 5. 축·눈금·이중 Y축

| 설정 | pyplot 방식 | Axes 방식 |
| --- | --- | --- |
| 제목·축 이름 | `title`, `xlabel`, `ylabel` | `set_title`, `set_xlabel`, `set_ylabel` |
| 범위 | `xlim`, `ylim` | `set_xlim`, `set_ylim` |
| 눈금 위치 | `xticks`, `yticks` | `set_xticks`, `set_yticks` |
| 범례 | `legend()` | `ax.legend()` |
| 격자 | `grid()` | `ax.grid()` |

범위는 그래프가 전달하는 인상에 영향을 준다. 범주별 막대 길이를 비교할 때는 0 기준을 확인한다. 시계열은 날짜순으로 정렬하고 눈금이 많으면 글자를 회전하거나 표시 간격을 조절한다.

```python
yearDF = autoDF.groupby("model year")[["mpg", "weight"]].mean().sort_index()
fig, ax1 = plt.subplots(figsize=(8, 3))
ax1.plot(yearDF.index, yearDF["mpg"], "o-", color="tab:blue", label="연비")
ax1.set(xlabel="연식 (70=1970년)", ylabel="평균 연비 (mpg)")
ax1.tick_params(axis="y", colors="tab:blue")
ax2 = ax1.twinx()
ax2.plot(yearDF.index, yearDF["weight"], "s--", color="tab:red", label="무게")
ax2.set_ylabel("평균 무게 (파운드)", color="tab:red")
ax2.tick_params(axis="y", colors="tab:red")
fig.tight_layout()
plt.show()
```

`twinx()`는 X축을 공유하면서 Y축이 다른 새 `Axes`를 만든다. 두 선이 화면에서 만나는 위치는 같은 수치를 뜻하지 않으며, 축 범위를 바꾸면 모양도 달라진다. 관계의 크기를 판단하려면 원래 수치와 별도 분석을 확인한다.

## 예제 노트북 실행 위치

원본 예제는 [DAY02_MAT/DAY02_MAT](DAY02_MAT/DAY02_MAT)에 보관했다. 내부의 `../DATA/CSV/auto_mpg.csv`는 **작업 위치가 DAY02일 때** 맞는 경로다. 해당 하위 폴더에서 노트북을 열었다면 첫 셀에서 `%cd ../..`로 `DAY02`로 이동한 다음 실행하거나, 데이터 경로를 `../../../DATA/CSV/auto_mpg.csv`로 지정한다. 기존 코드·출력은 보존했다.

보충 PDF에는 정규분포 기준이 3인 첨도 설명이 있으며 수업의 pandas 초과첨도 기준은 0이다. 또한 히스토그램의 `density=True`는 면적을 기준으로 정규화한다. 이 두 기준과 상자그림 수염의 의미를 구분해서 복습한다.
