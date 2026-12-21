# DAY05 학습노트 · 가설검정과 피처 선택

2026-12-21에 제공된 [강의 PDF · 80쪽](MATERIALS/DAY05_가설검정과_피처_선택.pdf)와 DAY05 노트북을 바탕으로 정리했다. [실행 결과와 미완성 문제](RESULTS_2026-12-21.md)에서 현재 작성 상태를 확인할 수 있다. 아래 코드는 강의 내용을 복습하기 위한 참고 예제이며, 비어 있는 실습 답안에 자동으로 채우지 않았다.

## 1. 오늘의 분석 흐름

가설을 세우고, 데이터의 종류에 맞는 검정을 선택하고, p-value와 유의수준을 비교한다. 해석에는 집단별 개수, 평균이나 비율, 차이의 크기도 함께 적는다. 피처 선택에서는 타겟과의 관련성을 확인한 다음 피처끼리 겹치는 정보도 살핀다.

| 용어 | 뜻 | 예 |
| --- | --- | --- |
| 귀무가설 H0 | 검정에서 기준으로 놓는 주장 | 근무조별 불량 확률이 같다 |
| 대립가설 H1 | H0에 대비해 확인하는 주장 | 근무조별 불량 확률이 다르다 |
| 유의수준 α | 분석 전에 정하는 판단 기준 | 수업에서는 0.05 |
| p-value | H0와 검정의 가정 아래, 관측한 검정통계량만큼 또는 더 극단적인 결과가 나올 확률 | 두 근무조 개수 표의 검정 결과 |
| 타겟 | 설명·예측하려는 열 | result, strength |
| 피처 | 타겟과의 관계를 살필 열 | mold_temp, pressure, shift |

수업 기준으로 p-value < 0.05이면 H0를 기각하고, p-value ≥ 0.05이면 기각하지 못한다. 기각하지 못했다는 결과는 두 집단이 같다는 증명이 아니다. p-value는 H0가 참일 확률이나 차이의 크기를 직접 나타내는 값도 아니다.

강의 PDF 3~30쪽의 가설검정·p-value 설명과 연결된다.

## 2. 백신 숫자 예제로 p-value 읽기

보충 노트북의 숫자 예제에서는 접종 집단 100명 중 3명, 미접종 집단 100명 중 10명이 감염된 표를 사용한다. 접종 집단 감염률 0.03과 두 집단을 함께 검정한 p-value를 구분한다. 실제 의료 효과를 판단하는 자료로 사용하지 않고 수업의 검정 계산을 연습한다.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib
from scipy import stats

moldDF = pd.read_csv('../DATA/CSV/molding.csv')
moldDF.loc[moldDF['thickness'] > 10, 'thickness'] /= 10
numCols = ['mold_temp', 'pressure', 'hold_pressure', 'cool_time', 'cycle_time']
catCols = ['line', 'shift', 'supplier']
```

```python
## => 행은 집단, 열은 감염 여부인 개수 표
tableDF = pd.DataFrame(
    [[3, 97], [10, 90]],
    index=['접종', '미접종'], columns=['감염', '비감염']
)
rateSR = tableDF['감염'] / tableDF.sum(axis=1)
print('집단별 감염률')
print(rateSR)

## => 검정에는 개수 표를 전달
test = stats.chi2_contingency(tableDF)
print('기대 개수', test.expected_freq)
print('카이제곱', test.statistic)
print('p-value', test.pvalue)
print('판단', '기각' if test.pvalue < 0.05 else '기각하지 못함')
```

기본 보정을 사용한 p-value는 약 0.085256으로 0.05에서 기각하지 못한다. 2×2 표의 기본 연속성 보정을 끄면 p-value는 약 0.044664다. 보정 설정에 따라 수치와 판단이 달라질 수 있으므로 결과를 적을 때 설정을 함께 확인한다. 이번 노트의 기본 비교는 수업 코드처럼 기본 보정을 사용한다.

| 예제 | 접종 감염/전체 | 미접종 감염/전체 | 기본 보정 p-value | 수업 기준 판단 |
| --- | --- | --- | --- | --- |
| 기본 | 3/100 | 10/100 | 0.085256 | 기각하지 못함 |
| 실습 1 | 1/100 | 10/100 | 0.013091 | 기각 |
| 실습 2 | 30/1,000 | 45/1,000 | 0.099400 | 기각하지 못함 |
| 실습 3 | 3/100 | 3/100 | 1.000000 | 기각하지 못함 |

기본 예제와 실습 2는 접종 감염률이 모두 3%지만, 상대 집단의 감염률과 표본 수가 함께 달라진다. 따라서 표본 수만의 영향으로 해석하지 않는다. 차이를 고정한 채 표본 수를 비교하는 예제에서는 표본이 커질수록 같은 차이를 더 잘 검출하는 경향을 확인한다.

## 3. 카이제곱 검정과 교차표

범주형 열 두 개의 관련성을 개수 표로 검정한다. 독립을 가정한 기대 개수는 행 합계×열 합계÷전체 개수로 구한다. 보정하지 않은 카이제곱 통계량은 각 칸의 (관측 개수−기대 개수)²÷기대 개수를 더한 값이다.

```python
## => 실제 개수 표와 설명용 비율 표를 구분
countDF = pd.crosstab(moldDF['shift'], moldDF['result'])
ratioDF = pd.crosstab(moldDF['shift'], moldDF['result'], normalize='index')
test = stats.chi2_contingency(countDF)
print(countDF)
print('근무조별 불량 비율', ratioDF['NG'])
print('p-value', test.pvalue)
```

야간은 1,200개 중 NG 69개, 주간은 1,200개 중 47개다. 불량 비율은 각각 0.0575, 0.039167이며 차이는 약 1.833%p다. 기본 보정 검정 p-value는 0.045641로, 수업의 0.05 기준에서는 근무조와 판정이 독립이라는 H0를 기각한다. 이 관련성만으로 근무조가 불량의 원인이라고 확정하지 않는다.

`normalize='index'`는 각 행의 합이 1인 비율 표를 만든다. 검정 함수에는 정규화하기 전 개수 표를 넣는다. 기대 개수가 매우 작은 표는 카이제곱 근사의 적절성을 추가로 점검한다.

## 4. 타겟·피처 종류에 맞는 도구

| 타겟 | 피처 | 수업에서 사용하는 도구 | 함께 볼 크기 |
| --- | --- | --- | --- |
| 범주형 | 수치형 | 두 집단 t-검정, 여러 집단 분산분석 | 집단별 평균과 평균 차이 |
| 범주형 | 범주형 | 카이제곱 검정 | 집단별 비율과 비율 차이 |
| 수치형 | 수치형 | 피어슨·스피어만·켄달 상관분석 | 상관계수의 부호와 크기 |
| 수치형 | 범주형 | 두 집단 t-검정, 여러 집단 분산분석 | 집단별 평균과 평균 차이 |

그림, 요약, 검정, 크기를 차례로 확인한다. 수업 자료의 분류를 출발점으로 삼고, 같은 대상의 반복 측정인지 서로 독립인 관측인지도 확인한다.

강의 PDF 31~35쪽과 연결된다.

## 5. 정규성 확인과 t-검정

히스토그램·왜도로 모양을 살피고, Q-Q 그림과 샤피로-윌크 검정을 함께 본다. 샤피로-윌크의 H0는 자료가 정규분포를 따른다는 것이다. p-value가 크면 정규성을 기각할 근거가 부족하다고 읽는다. 이것만으로 정규성을 증명하지 않는다.

```python
## => 강도의 Q-Q 그림
stats.probplot(moldDF['strength'], dist='norm', plot=plt)
plt.show()

## => 분포 모양과 검정 결과를 함께 출력
for col in ['strength', 'cycle_time', 'weight']:
    test = stats.shapiro(moldDF[col])
    print(col, '왜도', moldDF[col].skew(), 'p-value', f'{test.pvalue:.6g}')
```

강도는 p-value 약 0.811364다. 사이클 타임과 무게는 각각 약 3.95e-39, 5.91e-38이다. 무게는 왜도가 약 0.002로 대칭에 가깝지만 정규성은 기각된다. 대칭성과 정규성을 구분하는 예다. 평균 비교를 위한 정규성은 비교하는 집단 안의 분포도 살핀다.

```python
## => 판정별 공정 조건의 평균 차이와 Welch t-검정
ngDF = moldDF[moldDF['result'] == 'NG']
okDF = moldDF[moldDF['result'] == 'OK']
rows = []
for col in numCols:
    test = stats.ttest_ind(ngDF[col], okDF[col], equal_var=False)
    rows.append([col, ngDF[col].mean(), okDF[col].mean(),
                 ngDF[col].mean() - okDF[col].mean(), test.pvalue])
meanDF = pd.DataFrame(rows, columns=['feature', 'NG_mean', 'OK_mean', 'diff', 'pvalue'])
print(meanDF.to_string(index=False))
```

`equal_var=False`는 두 집단의 분산이 같다고 가정하지 않는 Welch t-검정이다. `diff`는 NG 평균−OK 평균이므로 음수이면 NG 쪽 평균이 작다.

| 피처 | NG 평균 | OK 평균 | NG−OK | Welch p-value |
| --- | --- | --- | --- | --- |
| 금형 온도 | 58.6362 | 60.7605 | −2.1243 | 2.01e-08 |
| 압력 | 789.7414 | 799.1887 | −9.4473 | 0.012743 |
| 보압 | 473.8621 | 479.4672 | −5.6051 | 0.017248 |
| 냉각 시간 | 13.7112 | 13.8657 | −0.1545 | 0.620598 |
| 사이클 타임 | 33.1741 | 33.0638 | 0.1103 | 0.944074 |

해석 예문은 다음과 같다. 불량품의 금형 온도는 평균 58.64℃로 정상품의 60.76℃보다 약 2.12℃ 낮았고, Welch 검정 p-value는 약 2.01e-08이었다. 다음에는 온도 구간별 불량 비율과 다른 공정 조건의 분포를 함께 확인한다.

강의 PDF 39~55쪽과 연결된다.

## 6. 상관분석과 여러 집단 비교

피어슨 상관계수는 선형 관계를, 스피어만과 켄달은 순위에 기반한 관계를 살핀다. 계수의 부호로 방향을, 크기로 해당 관계의 강도를 읽는다. r이 0에 가깝다고 모든 형태의 관계가 없다고 결론 내리지 않는다.

```python
## => 수치형 피처와 강도의 관계
rows = []
for col in numCols:
    pear = stats.pearsonr(moldDF[col], moldDF['strength'])
    spear = stats.spearmanr(moldDF[col], moldDF['strength'])
    rows.append([col, pear.statistic, pear.pvalue, spear.statistic])
corrDF = pd.DataFrame(rows, columns=['feature', 'pearson_r', 'pvalue', 'spearman_r'])
print(corrDF.to_string(index=False))
```

금형 온도와 강도의 피어슨 r은 약 0.621336이다. 사이클 타임과 강도는 p-value 약 0.005224지만 r은 약 −0.056993으로 선형 관계의 크기가 작다. 통계적 유의성과 실제 관계의 크기를 따로 읽는다.

```python
## => 범주형 피처의 집단별 강도 평균과 분산분석
for col in catCols:
    groups = [oneDF['strength'] for _, oneDF in moldDF.groupby(col)]
    test = stats.f_oneway(*groups)
    print(col, moldDF.groupby(col)['strength'].mean().to_dict())
    print('ANOVA p-value', test.pvalue)
```

ANOVA의 H0는 모든 집단 평균이 같다는 것이다. 기각되면 적어도 한 집단 평균이 다르다는 뜻이며 어느 집단 쌍이 다른지는 별도의 비교가 필요하다. 기본 일원분산분석은 등분산 가정 등을 확인한다. 같은 두 집단을 비교한 기본 ANOVA는 등분산 t-검정과 연결되며, `equal_var=False`인 Welch 검정과 수치가 항상 같지는 않다.

수업에서는 치우친 분포를 비교하는 대안으로 두 집단의 `mannwhitneyu()`, 여러 집단의 `kruskal()`도 소개한다. 이들은 순위·분포에 관한 검정이며 일반적으로 평균이 같다는 가설을 직접 검정하는 도구로 해석하지 않는다. 분포 형태가 비슷한지 등 해석 조건도 살핀다.

강의 PDF 55~71쪽과 연결된다.

## 7. 피처별 결과를 표로 모으기

강의의 `test_features()`는 범주형 타겟의 집단으로 나누어 수치형 피처를 ANOVA로, 범주형 피처를 카이제곱으로 검정한다. 아래는 같은 흐름을 복습하는 참고 코드다. 선택 판단에는 반올림 전 p-value를 사용하고, 반올림은 표를 보여줄 때 적용한다.

```python
def test_features(dataDF, target, numCols, catCols):
    rows = []
    for col in numCols:
        groups = [oneDF[col].dropna() for _, oneDF in dataDF.groupby(target)]
        pvalue = stats.f_oneway(*groups).pvalue
        rows.append([col, '수치형', pvalue])
    for col in catCols:
        tableDF = pd.crosstab(dataDF[col], dataDF[target])
        pvalue = stats.chi2_contingency(tableDF).pvalue
        rows.append([col, '범주형', pvalue])
    return pd.DataFrame(rows, columns=['feature', 'type', 'pvalue']).sort_values('pvalue')

resultDF = test_features(moldDF, 'result', numCols, catCols)
pickList = resultDF.loc[resultDF['pvalue'] < 0.05, 'feature'].tolist()
print(resultDF.to_string(index=False))
print('수업 기준의 후보', pickList)
print('피처끼리의 상관계수')
print(moldDF[numCols].corr())
```

현재 데이터에서 이 함수의 기준을 통과하는 후보는 `mold_temp`, `pressure`, `hold_pressure`, `shift`다. 압력과 보압의 상관계수는 약 0.969271이므로 중복 정보를 검토한다. 높은 상관은 후보를 줄이는 참고 기준이며, 하나를 반드시 제거해야 한다는 규칙은 아니다. 음의 강한 상관도 살피려면 상관계수의 절댓값을 확인한다.

실제 예측 모델의 피처 선택은 p-value만으로 확정하지 않고 차이의 크기, 현장 의미, 중복 정보와 예측 성능도 함께 본다. 여러 검정을 반복하면 우연히 작은 p-value가 나올 수 있으며, 모델 평가에서는 검증용 데이터의 정보를 피처 선택에 미리 사용하지 않도록 구분한다. 이 내용은 수업 예제의 단순 선별 기준을 확장해서 이해하는 참고 사항이다.

강의 PDF 72~80쪽과 연결된다.

## 8. 결과를 적는 방법과 남은 실습

- 사실은 개수·평균·비율·차이·검정 종류·p-value로 확인한다.
- 의미는 H0 기각 여부와 차이의 크기를 함께 설명한다.
- 다음 확인은 다른 조건, 분포, 관련 피처를 비교할 구체적인 질문으로 적는다.
- `0.0000`으로 출력된 p-value는 반올림 표시일 수 있다. 작은 값은 지수 표기나 `0.001 미만`으로 표현한다.
- 관련성이 확인되어도 곧바로 인과관계로 해석하지 않는다.

현재 저장본에서 백신 보충 예제에는 실습 풀이까지 코드가 있다. ex01~ex04의 실습 24문제, 예제 코드 11칸과 실습별 해석란 8곳은 미작성 상태다. [결과 기록](RESULTS_2026-12-21.md)에 파일·문제 번호별로 표시했다. 실행 성공과 직접 풀이 완료를 구분한다.
