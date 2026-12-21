# 데이터 분석과 통계

사출 성형, 자동차 연비, 펭귄 데이터로 기술통계의 중심·퍼짐·분포를 살피고 그룹과 시간에 따라 다시 요약하는 과정이다.

| 수업 | 학습 노트와 자료 | 내용 |
| --- | --- | --- |
| DAY01 | [실습 폴더](DAY01) | 자료의 종류, 대표값, 퍼짐, 이상치 후보 |
| DAY02 · 2026-12-15 | [학습 노트](DAY02/STUDY_NOTES.md) · [Matplotlib 정리](DAY02/MATPLOTLIB_NOTES.md) | 히스토그램, 왜도·첨도, 로그 변환, 그룹·시간 요약, Auto MPG 분석 |
| DAY03 · 2026-12-16~17 | [학습 노트](DAY03/STUDY_NOTES.md) · [실습 결과](DAY03/RESULTS_2026-12-17.md) · [전처리 함수 정리](DAY03/PREPROCESS_NOTES.md) | 확률·기댓값, 이항·포아송·정규분포, pmf·cdf·ppf, 전처리 함수 |
| DAY04 · 2026-12-18~21 | [학습 노트](DAY04/STUDY_NOTES.md) · [12월 18일 결과](DAY04/RESULTS_2026-12-18.md) · [12월 21일 복습](DAY04/RESULTS_2026-12-21.md) · [강의 PDF](DAY04/MATERIALS/DAY04_표본분포와_신뢰구간.pdf) · [보충 코드](DAY04/MATERIALS/DAY04_슬라이드_55.txt) | 표본분포, 표준오차, 중심극한정리, 평균·비율 신뢰구간 |
| DAY05 · 2026-12-21 | [학습노트](DAY05/STUDY_NOTES.md) · [실행 결과·미완성 문제](DAY05/RESULTS_2026-12-21.md) · [강의 PDF](DAY05/MATERIALS/DAY05_가설검정과_피처_선택.pdf) | 가설검정, p-value, 카이제곱·t-검정, 상관·분산분석, 피처 선택 |

DAY02의 [강의 PDF](DAY02/MATERIALS/DAY02_분포의_모양과_그룹별_요약.pdf)와 [Matplotlib 보충 PDF](DAY02/MATERIALS/%5B보충%5D_데이터_시각화_Matplotlib.pdf)를 학습 노트와 함께 읽는다. 실습 데이터는 [DATA/CSV](DATA/CSV)에 있다.

DAY03은 [확률과 정규분포 PDF v2 · 94쪽](DAY03/MATERIALS/DAY03_확률과_정규분포_v2.pdf)와 [전처리 흐름과 함수 PDF](DAY03/MATERIALS/DAY03_데이터_분석_전처리_흐름과_함수.pdf)를 참고한다. [이전 PDF](DAY03/MATERIALS/DAY03_확률과_정규분포.pdf)도 보관한다. [공통 함수 폴더](../UTILS)와 DAY03의 `preprocess.py`는 함수 작성 실습 파일이고, `preprocess_code.py`는 참고 구현이다.

노트북과 노트의 실행 기준 위치는 각 `DAY` 폴더이며, 수업 환경은 `STAT_PY312`다. `pandas`, `numpy`, `matplotlib`, `scipy`, `koreanize_matplotlib`을 사용한다. 펭귄 복습 문제는 계산·해석을 스스로 작성하는 원본 문제다.
