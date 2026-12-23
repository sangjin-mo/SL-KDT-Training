## 가상환경 설치 패키지 버전 체크
## -------------------------------------------------------------------
## 모듈 로딩
## -------------------------------------------------------------------
import pandas as pd
import matplotlib as mt
import seaborn as se
import requests as re
import bs4
import oracledb as odb

## 모듈별 버전 출력
## -------------------------------------------------------------------
print(f'pandas v.{pd.__version__}')
print(f'matplotlib v.{mt.__version__}')
print(f'seaborn v.{se.__version__}')
print(f'requests v.{re.__version__}')
print(f'beautifulsoup4 v.{bs4.__version__}')
print(f'oracledb v.{odb.__version__}')
