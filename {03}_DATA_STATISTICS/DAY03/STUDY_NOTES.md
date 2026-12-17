# DAY03 확률과 정규분포

2026년 12월 16~17일. [수업 PDF v2 · 94쪽](MATERIALS/DAY03_확률과_정규분포_v2.pdf)를 바탕으로 관측 비율, 조건부 확률, 기댓값, 이항·포아송·정규분포를 연결한다. [이전 수업 PDF](MATERIALS/DAY03_확률과_정규분포.pdf)와 전처리 흐름의 [별도 노트](PREPROCESS_NOTES.md)도 함께 참고한다.

| 자료 | 내용 |
| --- | --- |
| [확률의 기초](ex01_확률의_기초.ipynb) | 조건의 개수·비율, 조건부 확률, 상대도수 분포 |
| [기댓값 실습](ex01_2_기댓값.ipynb) | 값 × 확률의 합, 주사위 실험, 제품당 평균 결점 수 |
| [이항분포](ex02_이항분포.ipynb) | 베르누이 시행, 기대 개수, pmf·cdf, 상자 시뮬레이션 |
| [포아송분포 실습](ex02_2_포아송분포.ipynb) | 제품당 결점 수, 실제 비율과 모형 확률 비교 |
| [정규분포](ex03_정규분포.ipynb) | 밀도곡선, 표준화, cdf·ppf |
| [Auto MPG 실습](ex04_분석_실습_auto_mpg.ipynb) | 고연비 확률과 이항분포, 가속 시간의 정규분포 근사 |
| [전처리 함수 실습](ex05_전처리_함수_만들기.ipynb) | 데이터 점검·정리 함수를 직접 구현 |

아래 코드는 `DAY03` 폴더에서 `STAT_PY312` 환경으로 위에서부터 실행한다. 수업 노트북의 답안과 해석은 직접 작성한다.

```python
import random
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib
from scipy import stats

moldDF = pd.read_csv("../DATA/CSV/molding.csv")
autoDF = pd.read_csv("../DATA/CSV/auto_mpg.csv")
moldDF["ng"] = moldDF["result"] == "NG"
```

## 1. 조건식의 sum과 mean

`True`를 1, `False`를 0으로 보면 합계는 조건에 맞는 개수이고 평균은 조건에 맞는 비율이다. 이 비율로 데이터에서 관측한 확률을 추정한다.

```python
print("NG 개수:", moldDF["ng"].sum())
print("전체 제품:", len(moldDF))
print("P(NG):", moldDF["ng"].mean())
print("P(결점 3개 이상):", (moldDF["defects"] >= 3).mean())
```

NG는 2,400개 중 116개, 관측 비율은 약 **0.0483**, 즉 **4.83%**다. 분모가 무엇인지 먼저 확인한다. 비교할 원래 열에 결측값이 있다면 포함·제외 기준도 확인해야 한다.

## 2. 조건부 확률은 분모가 달라진다

전체 P(NG)는 전체 제품을 분모로 삼지만, P(NG | 야간)은 야간 제품만 분모로 삼는다.

```python
print(moldDF.groupby("shift")["ng"].mean())
crossDF = pd.crosstab(moldDF["line"], moldDF["result"], normalize="index")
print(crossDF)
print("각 행의 확률 합:", crossDF.sum(axis=1))
```

`normalize="index"`는 각 행을 그 행의 합계로 나눈다. `groupby("line")["ng"].mean()`과 위 교차표의 `NG` 열은 같은 조건부 비율을 구한다. 그룹 간 차이를 해석할 때는 그룹별 관측 수도 함께 확인한다.

## 3. 확률분포·누적확률·기대값

```python
probSR = moldDF["defects"].value_counts(normalize=True).sort_index()
print(probSR)
print("확률 합:", probSR.sum())
print("2개 이하:", probSR.loc[probSR.index <= 2].sum())
print("3개 이상:", probSR.loc[probSR.index >= 3].sum())
print("기대 결점 수:", (probSR.index * probSR).sum())
print("실제 평균:", moldDF["defects"].mean())

fig, ax = plt.subplots(figsize=(7, 3))
probSR.plot(kind="bar", rot=0, label="결점 수별 상대도수", ax=ax)
ax.set(xlabel="제품당 결점 수 (개)", ylabel="상대도수 (비율)", title="제품당 결점 수의 확률분포")
ax.legend()
plt.show()
```

결점 2개 이하 비율은 약 **0.8692**, 기대 결점 수는 약 **1.2508개**다. 기대값은 값과 확률을 곱한 뒤 모두 더한 값이다. 관측 분포로 계산한 기대값은 원래 데이터의 평균과 일치한다. `probSR.cumsum()`은 인덱스를 수치순으로 정렬한 뒤 사용한다.

## 4. 난수 실험과 이론 확률을 구분한다

```python
random.seed(3)
nums = [random.randint(1, 10) for _ in range(10000)]
ratioSR = pd.Series(nums).value_counts(normalize=True).reindex(range(1, 11), fill_value=0)
print(ratioSR.round(3))

fig, ax = plt.subplots(figsize=(7, 3))
ratioSR.plot(kind="bar", rot=0, label="실험에서 나온 비율", ax=ax)
ax.set(xlabel="추출된 숫자", ylabel="상대도수 (비율)", title="숫자별 상대도수 분포 (10,000번 시행)")
ax.legend()
plt.show()
```

1~10을 균등하게 뽑는 모형의 이론 확률은 각각 0.1이다. 실험 비율은 시행마다 달라질 수 있다. 빨간 수평선은 `ax.axhline(0.1, color="red", label="이론 확률")`처럼 비교 기준이 있을 때 추가한다. 결점 수의 관측 분포처럼 값마다 확률이 다른 경우에는 공통 0.1선을 넣을 이유가 없다.

## 5. 이항분포: n번 중 조건을 만족하는 개수

결과가 두 가지이며, 시행 간 독립이고 각 시행의 확률 p가 같을 때 조건에 맞는 개수 X를 이항분포로 나타낸다. 평균은 `n * p`다. 평균이 0.97개라는 말은 모든 상자에 0.97개가 있다는 뜻이 아니라, 여러 상자의 개수를 평균낸 값이다.

| 묻는 확률 | 코드 |
| --- | --- |
| 정확히 k개 | `stats.binom.pmf(k, n=n, p=p)` |
| k개 이하 | `stats.binom.cdf(k, n=n, p=p)` |
| k개 초과 | `1 - stats.binom.cdf(k, n=n, p=p)` |
| k개 이상 | `1 - stats.binom.cdf(k - 1, n=n, p=p)` |

```python
p_ng = moldDF["ng"].mean()
k = np.arange(0, 6)
binomSR = pd.Series(stats.binom.pmf(k, n=20, p=p_ng), index=k)
print("상자당 기대 NG 개수:", 20 * p_ng)
print("NG가 없음:", stats.binom.pmf(0, n=20, p=p_ng))
print("NG 2개 이상:", 1 - stats.binom.cdf(1, n=20, p=p_ng))

fig, ax = plt.subplots(figsize=(7, 3))
binomSR.plot(kind="bar", rot=0, label="NG 개수별 이항확률", ax=ax)
ax.set(xlabel="상자당 NG 개수 (개)", ylabel="확률", title="제품 20개 중 NG 개수의 이항분포 (0~5개)")
ax.legend()
plt.show()
```

기대 NG 개수는 약 **0.9667개**, NG가 없을 확률은 **0.3713**, 2개 이상일 확률은 **0.2516**이다. 그림은 0~5개만 표시했으며, 가능한 전체 범위는 0~20개다. 표시한 막대의 확률 합은 1보다 작을 수 있다.

상자 시뮬레이션에서는 `int(random.random() < p_ng)`로 제품 하나의 NG 여부를 만들고, 이를 20번 더해 상자당 NG 개수를 만든다. 시뮬레이션과 이론을 비교할 때는 `simSR.reindex(k, fill_value=0)`로 같은 개수를 나란히 맞춘다. `.head(4)`는 '0~3개'가 아닌 관측된 앞 네 항목일 수 있다.

## 6. 오늘 풀이: Auto MPG 실습 1과 2

```python
autoDF["origin"] = autoDF["origin"].map({1: "USA", 2: "Europe", 3: "Japan"})
autoDF["good"] = autoDF["mpg"] >= 30
p_good = autoDF["good"].mean()
regionSR = autoDF.groupby("origin")["good"].mean()
print("전체 고연비 확률:", p_good)
print(regionSR)
print("전체와 차이가 가장 큰 지역:", (regionSR - p_good).abs().idxmax())

cylinderProbSR = autoDF["cylinders"].value_counts(normalize=True).sort_index()
print("실린더 4개 이하:", cylinderProbSR.loc[cylinderProbSR.index <= 4].sum())

goodCountSR = pd.Series(stats.binom.pmf(range(6), n=10, p=p_good), index=range(6))
print("10대 중 기대 고연비 대수:", 10 * p_good)
print("0~5대 중 확률이 가장 큰 대수:", goodCountSR.idxmax())
print("한 대도 없음:", stats.binom.pmf(0, n=10, p=p_good))
print("3대 이상:", 1 - stats.binom.cdf(2, n=10, p=p_good))
```

모형의 성공은 불량이 아니라 **연비 30 이상**이다. 그래프의 제목·X축·범례도 고연비 자동차 수와 10대라는 조건에 맞춰야 한다. 3대 이상은 2대 이하의 여사건이므로 `cdf(2)`를 뺀다. 여기서는 같은 p로 독립 시행하는 이항모형을 사용한다. 정해진 398대에서 비복원추출을 정확히 모형화하는 경우는 초기하분포와 구분한다.

## 7. 정규분포: 높이는 밀도, 면적이 확률

정규분포는 평균과 표준편차로 위치와 폭이 정해진다. `pdf()`는 곡선의 높이인 밀도이며 값 하나의 확률이 아니다. 정규분포에서 한 점의 확률은 0이고 구간의 면적으로 확률을 구한다. 실제 분포와 정규분포가 얼마나 맞는지 먼저 살핀다.

```python
strSR = moldDF["strength"]
m, s = strSR.mean(), strSR.std()
x = np.linspace(m - 4 * s, m + 4 * s, 200)
fig, ax = plt.subplots(figsize=(7, 3))
strSR.plot(kind="hist", bins=40, density=True, alpha=0.5, label="관측 밀도", ax=ax)
ax.plot(x, stats.norm.pdf(x, loc=m, scale=s), color="red", label="정규분포 근사")
ax.set(xlabel="강도 (MPa)", ylabel="확률밀도", title="강도 분포와 정규분포 곡선")
ax.legend()
plt.show()

for j in [1, 2, 3]:
    print(f"평균 ± {j} 표준편차:", strSR.between(m - j * s, m + j * s).mean())
```

`density=True`는 막대의 **면적 합**을 1로 맞춘다. 정규분포의 평균 ± 1·2·3 표준편차 구간에는 약 68.27%·95.45%·99.73%가 들어간다. 강도의 실제 비율은 약 68.96%·95.17%·99.67%다. 이 비율이 비슷하다는 것만으로 모든 구간의 적합성을 보장하지는 않는다. 여러 라인이 섞인 두 봉우리 분포는 그룹별로 다시 본다.

## 8. 표준화, cdf와 ppf

```python
strengthZ = (strSR - m) / s
print("표준화 후 평균·표준편차:", strengthZ.mean(), strengthZ.std())
print("강도 36 미만 — 모형:", stats.norm.cdf(36, loc=m, scale=s))
print("강도 36 미만 — 관측:", (strSR < 36).mean())
print("38~42 구간 — 모형:", stats.norm.cdf(42, m, s) - stats.norm.cdf(38, m, s))
print("하위 5% 기준 — 모형:", stats.norm.ppf(0.05, loc=m, scale=s))
print("하위 5% 기준 — 관측:", strSR.quantile(0.05))
print("가운데 95% 구간:", stats.norm.ppf([0.025, 0.975], loc=m, scale=s))
```

표준화는 `(값 - 평균) / 표준편차`다. 모양을 유지한 채 위치·폭을 바꾸므로 치우침을 없애지 않는다. 표준편차가 0인 열에는 그대로 적용할 수 없다. 정규분포에서 `z > 2`인 확률은 약 **2.28%**로, 수업의 '약 2.5%'는 95% 규칙에서 쓰는 근사 설명이다.

`cdf`는 **값 → 왼쪽 누적확률**, `ppf`는 **왼쪽 누적확률 → 기준값**이다. 상위 5%의 시작값은 `ppf(0.95)`다. `quantile()`은 관측 데이터에서 구하는 분위수이며 정규모형의 분위수와 구분한다.

## 9. 기댓값은 값에 확률을 곱한 합

v2 PDF 25~29쪽을 참고했다. 기댓값은 한 번에 반드시 나오는 결과가 아니라 반복 결과의 평균을 설명한다. 주사위의 기댓값 3.5는 실제 눈금이 아니다. 결점 수의 기댓값에는 '개'라는 단위가 있다.

```python
countSR = moldDF["defects"].value_counts().sort_index()
expectedDF = pd.DataFrame({"개수": countSR, "확률": countSR / countSR.sum()})
expectedDF.index.name = "결점 수"
expectedDF = expectedDF[["확률", "개수"]]
expectedDF["값 × 확률"] = expectedDF.index * expectedDF["확률"]
expected = expectedDF["값 × 확률"].sum()
print(expectedDF.round(3))
print(f"기댓값: {expected:.6f}개")
print("원래 데이터 평균:", moldDF["defects"].mean())
print("총결점 수:", (countSR.index * countSR).sum())
```

2,400개 제품의 총결점은 **3,002개**, 제품당 평균은 **3,002 / 2,400 = 1.250833개**다. 빈도표의 각 행에 대한 단순 평균과 제품 한 개당 평균은 다르다. 확률·개수·가중합을 먼저 구하고, 필요한 합계 행을 마지막에 붙인다. 합계 행을 포함해서 평균을 다시 계산하지 않는다.

`random.seed(1)`은 Python `random`의 난수 시작 상태를 고정한다. 같은 시드를 다시 설정하고 같은 순서로 뽑으면 같은 수열을 재현한다. 모든 값을 1로 만드는 설정은 아니다.

```python
diceSR = pd.Series([1 / 6] * 6, index=range(1, 7))
print("주사위의 이론 기댓값:", (diceSR.index * diceSR).sum())
random.seed(1)
rolls = [random.randint(1, 6) for _ in range(10000)]
print("10,000번 시행의 평균:", sum(rolls) / len(rolls))
```

표시할 때만 반올림한다. 반올림한 확률을 다시 기댓값 계산에 사용하면 오차가 쌓일 수 있다.

## 10. 포아송분포: 일정 범위의 발생 횟수

v2 PDF 46~59쪽을 참고했다. 이항분포가 '20개 중 NG가 몇 개'라면, 여기서 포아송분포는 '제품 한 개에 결점이 몇 개'를 다룬다. 평균 `mu`에는 제품 한 개, 하루 등 범위가 붙는다. 포아송 모형은 일정한 발생률과 독립적인 발생 같은 가정을 가지므로, 횟수 자료라는 이유만으로 자동 적용하지 않는다.

```python
defSR = moldDF["defects"]
mu = defSR.mean()
realSR = defSR.value_counts(normalize=True).sort_index()
cmpDF = pd.DataFrame({
    "실제 비율": realSR,
    "포아송 확률": stats.poisson.pmf(realSR.index, mu=mu),
})
print(cmpDF.round(3))
print("3개 이상 — 실제:", (defSR >= 3).mean())
print("3개 이상 — 포아송:", 1 - stats.poisson.cdf(2, mu=mu))

fig, ax = plt.subplots(figsize=(7, 3))
cmpDF["실제 비율"].plot(kind="bar", rot=0, color="lightgray", label="실제 비율", ax=ax)
# pandas 막대그래프의 범주 위치 0, 1, ... 에 맞춘다.
ax.plot(range(len(cmpDF)), cmpDF["포아송 확률"], "o-", color="red", label="포아송 확률")
ax.set(xlabel="제품당 결점 수 (개)", ylabel="비율 · 확률", title="결점 수: 실제 비율과 포아송 확률")
ax.legend()
fig.tight_layout()
plt.show()
```

관측 비율과 모형 확률은 구분한다. 결점이 3개 이상인 비율은 실제 약 **0.131**, 포아송 모형 약 **0.132**다. `1 - cdf(2)`가 3개 이상이고, `1 - cdf(3)`은 4개 이상이다. 관측된 결점 수 0~6개에 대응하는 모형 확률만 표에 담았으므로 그 열의 합은 1보다 작을 수 있다. 포아송분포는 7개 이상에도 확률을 가진다.

제품당 평균이 같은 독립적인 제품 네 개의 결점을 합치면 포아송 모형의 평균은 `4 * mu`다. 실제 비율과 그림이 가깝다는 관측만으로 모든 조건에서 모형이 정확하다고 결론 내리지는 않는다.

## 11. 표준점수·기준값을 확인할 때 고친 부분

- `zSR = moldDF["strength_z"]`로 표준화한 열을 선택한다. `strength`를 선택하면 축 이름만 z일 뿐 원래 강도 값이 그려진다.
- 표준화 후 평균은 약 0, 표본표준편차는 1인지 확인한다. 히스토그램 모양은 원래 값과 같다.
- 원래 강도에 대한 `ppf()`에는 원래 강도의 평균·표준편차를 사용한다. 강도 하위 5% 모형 기준은 약 36.55 MPa다.
- Auto MPG의 `acceleration`은 가속 시간(초)이다. 강도(MPa)·36 MPa 예제의 제목과 기준선을 그대로 사용하지 않는다.

```python
accSR = autoDF["acceleration"]
accM, accS = accSR.mean(), accSR.std()
print("가속 시간 평균·표준편차(초):", accM, accS)
print("12초 미만 — 모형:", stats.norm.cdf(12, accM, accS))
print("12초 미만 — 실제:", (accSR < 12).mean())
print("느린 쪽 상위 5% 기준(초):", stats.norm.ppf(0.95, accM, accS))
```

상위 5%는 시간이 긴 쪽이므로 95% 분위수를 사용한다. 이번까지 작성한 실습의 실행 상태와 주요 수치는 [12월 17일 실습 결과](RESULTS_2026-12-17.md)에 정리했다.

## 그래프 작성 때 확인한 점

- `ax = 자료.plot(...)`으로 그린 축을 받은 뒤 제목·축 이름·범례를 붙인다.
- 같은 그림을 만드는 `plot()`을 연속해서 두 번 호출하지 않는다.
- `label=`로 이름을 지정하고 `ax.legend()`로 범례를 표시한다.
- 상대도수·확률을 그린 막대와 확률밀도 히스토그램의 Y축 이름을 구분한다.
- 빨간 선은 이론 확률, 기준값, 모형 곡선처럼 설명할 비교 대상이 있을 때 사용한다.
