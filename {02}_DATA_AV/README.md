# {02}_DATA_AV 데이터 분석

[데이터 처리·시각화 강의자료 모음](../SL_KDT_%EA%B0%95%EC%9D%98%EC%9E%90%EB%A3%8C/%EA%B0%95%EC%9D%98%EC%9E%90%EB%A3%8C/26_%EB%8D%B0%EC%9D%B4%ED%84%B0%EC%B2%98%EB%A6%AC)에서 수업 교안, 데이터 파일 설명, 그래프 스타일과 전처리 보충자료를 볼 수 있습니다.

## DAY01 개발환경 확인

- [check.ipynb](DAY01/check.ipynb)는 PY311 커널에서 pandas, Matplotlib, seaborn의 버전을 확인하는 노트북입니다.
- [check_pkg.py](DAY01/check_pkg.py)는 같은 확인을 터미널에서 실행하는 스크립트입니다.

## DAY02 pandas 기초

- [학습 노트와 실습 코드](DAY02/STUDY_NOTES.md)에서 Series·DataFrame, 통계·조건 비교, CSV 읽기를 복습합니다.
- [CSV 실습](DAY02/ex_csv01.ipynb)에 사용하는 [설비 정보](DATA/CSV/machines.csv)와 [공백 구분 예제](DATA/CSV/test.csv)를 함께 담았습니다.

## DAY03 열 다루기와 조건 필터링

- [학습 노트와 실습](DAY03/STUDY_NOTES.md)에서 열 선택·추가·삭제·이름 변경, 조건 필터링, 설비별 비교를 복습합니다. [센서 기록](DATA/CSV/telemetry.csv)은 노트북 실행에 사용합니다.

## DAY04 인덱스·행 선택·정렬

- [행과 셀 선택](DAY04/ex_select_row2.ipynb)과 [인덱스 설정·재설정](DAY04/ex_select_index.ipynb)을 실습합니다.
- [행 선택 실습](DAY04/ex_test01.ipynb), [정렬 실습](DAY04/ex_test02.ipynb), [자동차 연비 확인문제](DAY04/%5B확인문제%5D_1207_auto_mpg.ipynb)와 [복습문제](DAY04/%5B복습문제%5D_1207_auto_mpg.ipynb)를 함께 확인할 수 있습니다.

## DAY05 설비와 타이타닉 데이터 시각화

- [학습 노트](DAY05/STUDY_NOTES.md)에서 막대·선·히스토그램·산점도 작성법, 기준선·스타일·파일 저장, 그래프 해석을 복습합니다.
- [pandas 그래프](DAY05/ex_df_plot.ipynb), [Matplotlib 실습](DAY05/ex_matplot_01.ipynb), [설비 그래프와 해석](DAY05/ex_test01.ipynb)을 함께 볼 수 있습니다.
- [타이타닉 복습문제](DAY05/%5B복습문제%5D_1208_titanic.ipynb)와 실행에 필요한 [타이타닉 CSV](DATA/CSV/titanic_train.csv)를 담았습니다.

## DAY06 산점도 스타일과 데이터 전처리

- [학습 노트](DAY06/STUDY_NOTES.md)에서 센서 산점도의 색·크기·투명도, 타이타닉 결측치, Auto MPG 자료형과 연식 처리를 복습합니다.
- [산점도 스타일](DAY06/ex_scatter_style.ipynb), [자료형 변환](DAY06/ex_convert_type.ipynb), [자료형 변환 2](DAY06/ex_convert_type2.ipynb)를 함께 볼 수 있습니다. 연식 변환 예제는 학습 노트의 연식 코드 설명을 참고하세요.
- [압력 이상값 실습](DAY06/ex_outlier.ipynb)은 [전처리 전 센서 데이터](DATA/CSV/telemetry_raw.csv)의 압력값을 상자그림과 IQR로 확인하고 경계값으로 조정합니다.

파이썬 모듈 복습 코드는 [DAY07 모듈과 패키지](../%7B01%7D_PYTHON/DAY07/modules/STUDY_NOTES.md)에 있습니다.
