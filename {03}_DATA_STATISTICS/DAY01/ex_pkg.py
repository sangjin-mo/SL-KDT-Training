## 사용 패키지 버전 체크
## ============================================
## 모듈 로딩
import pandas as pd          # 데이터 분석
import scipy as sc           # 데이터 통계
import statsmodels as sm     # 데이터 통계 검증
import matplotlib as mp      # 시각화용
import seaborn as se         # 시각화용
import numpy as np           # 실제 데이터 저장용
## 모듈별 버전 출력 => 패키지이름 v.1.1.1
print(f'pandas     v.{pd.__version__}')
print(f'scipy      v.{sc.__version__}')
print(f'statsmoels v.{sm.__version__}')
print(f'matplotlib v.{mp.__version__}')
print(f'seaborn    v.{se.__version__}')
print(f'numpy      v.{np.__version__}')