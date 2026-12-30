# KDT_19SL 학습 기록

SL KDT 교육의 날짜별 학습 노트와 실습 코드입니다. 과정마다 DAY 번호를 따로 사용하므로 과정 폴더부터 선택하세요.

| 과정 | 범위 | 주요 내용 |
| --- | --- | --- |
| [`{00}_PRE` 준비교육](%7B00%7D_PRE/README.md) | DAY01~04 | 개발환경, 변수, 입력·출력, 형 변환, 문자열 |
| [`{01}_PYTHON` 파이썬교육](%7B01%7D_PYTHON/README.md) | DAY02~07 | 컨테이너, 조건·반복, 함수, 클래스, 파일 입출력, 예외 처리 |
| [`{02}_DATA_AV` 데이터 분석](%7B02%7D_DATA_AV/README.md) | DAY01~06 | Jupyter 환경, pandas 기초, CSV 읽기, 행·열 선택·정렬, 시각화, 전처리 |
| [`{03}_DATA_STATISTICS` 데이터 통계](%7B03%7D_DATA_STATISTICS/README.md) | DAY01~05 | 기술통계, 분포·확률, 그룹·시간 요약, Auto MPG 분석, 전처리 함수 |
| [`{04}_DB_CRAWING` 데이터베이스·크롤링](%7B04%7D_DB_CRAWING/README.md) | DAY01~05 | Oracle, HTML·CSS 선택자, 수집·Open API, 동적 페이지·Playwright |

[파이썬 종합 학습 노트](%7B01%7D_PYTHON/STUDY_NOTES.md)에서 전체 수업의 개념과 복습 문제를 확인할 수 있습니다.

각 과정 안내에서 날짜별 `STUDY_NOTES.md`와 실습 폴더를 바로 열 수 있습니다. 두 과정을 순서대로 복습할 때는 [누적 학습 노트](docs/STUDY_NOTES.md)에서 강의자료와 대표 실습을 함께 확인하세요.

## 최근 학습 · 2026-12-30 · 웹 크롤링 DAY05

[학습 노트](%7B04%7D_DB_CRAWING/CRAWING/DAY05/STUDY_NOTES.md) · [실행 결과·미작성 부분](%7B04%7D_DB_CRAWING/CRAWING/DAY05/RESULTS_2026-12-30.md) · [실습 폴더](%7B04%7D_DB_CRAWING/CRAWING/DAY05)

Playwright 요소 찾기·값 추출, 클릭 후 대기, rows 초기화 위치와 CMD 실행 방법을 정리했습니다. 실제 로컬 브라우저에서 기본 12건과 3페이지 36건을 확인하고 코드 11개의 구문을 검사했습니다. DAY04·DAY05 분리 교안을 추가하고, 미작성 예제·실습은 그대로 표시했습니다.

## 최근 학습 · 2026-12-29 · 웹 크롤링 DAY04

[학습 노트](%7B04%7D_DB_CRAWING/CRAWING/DAY04/STUDY_NOTES.md) · [결과·미작성 목록](%7B04%7D_DB_CRAWING/CRAWING/DAY04/RESULTS_2026-12-29.md) · [실습 폴더](%7B04%7D_DB_CRAWING/CRAWING/DAY04)

정적·동적 HTML, onclick 값 추출, Network의 GET·POST와 Payload, 브라우저 자동화 개념을 연결했습니다. 작성 코드 11셀과 구문 59개를 확인하고 미작성 예제·실습을 표시했습니다. Open API 실습 6개 작성본, 박스오피스 CSV 10건, SL Award CSV 52건과 직접 만든 그래프를 추가했습니다. 인증키·수집 사진·사진 ZIP은 제외했습니다.

## 최근 학습 · 2026-12-28 · 웹 크롤링 DAY03

[학습 노트](%7B04%7D_DB_CRAWING/CRAWING/DAY03/STUDY_NOTES.md) · [결과·미작성 실습](%7B04%7D_DB_CRAWING/CRAWING/DAY03/RESULTS_2026-12-28.md) · [실습 폴더](%7B04%7D_DB_CRAWING/CRAWING/DAY03)

SL 뉴스 제목·본문·날짜, 도서 50쪽 수집, URL 분해·결합, 이미지 확인과 Open API·JSON을 정리했습니다. 뉴스 5건과 도서 1,000건을 확인하고, 제목의 쉼표로 열이 나뉜 도서 CSV는 원본과 별도로 정리했습니다. 코드 28셀을 오프라인 확인했으며 KOBIS 키 준비와 미작성 실습은 남은 작업으로 표시했습니다. 제공된 DAY03 PDF를 추가하고 이미지 파일·인증키는 공개 업로드에서 제외했습니다.

## 최근 학습 · 2026-12-24 · 웹 크롤링 DAY02

[HTML·CSS 선택자 학습 노트](%7B04%7D_DB_CRAWING/CRAWING/DAY02/STUDY_NOTES.md) · [검증 결과](%7B04%7D_DB_CRAWING/CRAWING/DAY02/RESULTS_2026-12-24.md) · [실습 폴더](%7B04%7D_DB_CRAWING/CRAWING/DAY02)

태그·속성, `get_text`·`text`·`string`, class·id·속성 선택자, 자손·자식, `nth-child`·`nth-of-type`을 실제 작성한 HTML과 연결해 정리했습니다. 노트북 3개의 코드 셀 21개와 결과 확인 36개가 오프라인 검증을 통과했습니다. 제공 PDF 3개와 부록 예제를 보관하고, 여러 페이지 수집·이미지 수집은 다음 학습 범위로 표시했습니다.

## 최근 학습 · 2026-12-23 · 데이터베이스·크롤링 DAY01

[웹 크롤링 복습 노트](%7B04%7D_DB_CRAWING/CRAWING/DAY01/STUDY_NOTES.md) · [Oracle 설치·접속 정리](%7B04%7D_DB_CRAWING/SQL/STUDY_NOTES.md) · [검증·미완성 부분](%7B04%7D_DB_CRAWING/CRAWING/DAY01/RESULTS_2026-12-23.md)

요청·응답·UTF-8·태그/속성·첫 페이지 도서 20권 추출과 CSV 저장을 복습했습니다. find/find_all 복습문제의 저장된 29/29 결과와, 제공 HTML 기반 네이버 영화 8편 CSV 추출도 추가했습니다. 강의 PDF 3개를 함께 보관하고, robots 규칙의 해석 차이·축약 제목·여러 페이지 수집의 미작성 상태를 구분했습니다. SQL 공개용 사본의 비밀번호는 자리표시자로 바꿨습니다.

## 미니프로젝트 · 2026-12-22

[피싱 웹사이트 특성 분석](%7BMINI_PROJECT_03%7D/README.md) · [담당 분석 노트북](%7BMINI_PROJECT_03%7D/mini_project_03_사용자정보입력_분석초안.ipynb) · [최신 팀 발표 작업본](%7BMINI_PROJECT_03%7D/MATERIALS/7조_미니프로젝트_발표자료.pptx)

사용자 정보 입력 기능의 카이제곱 검정·비율 신뢰구간·효과크기, 개수형 이상치 탐색과 추출값 검증을 정리했습니다. 데이터 준비 방법과 원본 품질의 확인 한계를 프로젝트 README에 기록했습니다.

## 최근 학습 · 2026-12-21 · DAY05

[가설검정과 피처 선택 학습노트](%7B03%7D_DATA_STATISTICS/DAY05/STUDY_NOTES.md) · [실행 결과와 미완성 문제](%7B03%7D_DATA_STATISTICS/DAY05/RESULTS_2026-12-21.md) · [강의 PDF](%7B03%7D_DATA_STATISTICS/DAY05/MATERIALS/DAY05_가설검정과_피처_선택.pdf)

가설·p-value·카이제곱, 정규성·t-검정, 상관분석·분산분석과 피처 선별을 정리했습니다. 백신 보충 예제의 실행 결과와 공정 데이터 참고 계산을 확인하고, 실습 24문제 및 예제·해석의 미작성 상태를 표시했습니다.

## 같은 날 복습 · 2026-12-21 · DAY04

[DAY04 타이타닉 복습 결과](%7B03%7D_DATA_STATISTICS/DAY04/RESULTS_2026-12-21.md) · [학습노트](%7B03%7D_DATA_STATISTICS/DAY04/STUDY_NOTES.md)

다른 컴퓨터에서 작성한 타이타닉 복습을 현재 데이터 경로에서 재실행했습니다. 검증 21개가 통과했으며 표본분포·평균과 비율의 신뢰구간을 복습했습니다. 50명 표본의 오차범위 계산도 추가해 200명 결과와 비교했습니다. DAY03 이항분포 실습 작성본을 함께 반영했습니다.

## 이전 학습 · 2026-12-18

[DAY04 표본분포와 신뢰구간](%7B03%7D_DATA_STATISTICS/DAY04/STUDY_NOTES.md) · [실습 결과와 진행 상태](%7B03%7D_DATA_STATISTICS/DAY04/RESULTS_2026-12-18.md)

모집단과 표본, 무작위 추출, 리스트 컴프리헨션, 표본분포, 표준오차와 sem(), 중심극한정리, 평균·비율의 신뢰구간을 정리했습니다. 제공한 PDF·보충 코드와 작성된 실습을 연결하고, 미작성 문제를 표시했습니다.

## 이전 학습 · 2026-12-17

[DAY03 확률과 정규분포](%7B03%7D_DATA_STATISTICS/DAY03/STUDY_NOTES.md) · [전처리 흐름과 함수](%7B03%7D_DATA_STATISTICS/DAY03/PREPROCESS_NOTES.md)

관측 비율·조건부 확률, 이항분포의 `pmf`·`cdf`, 정규분포의 표준화·`cdf`·`ppf`와 전처리 함수를 수업 PDF·실습 코드와 연결해 정리했습니다.

12월 17일에는 [v2 강의자료](%7B03%7D_DATA_STATISTICS/DAY03/MATERIALS/DAY03_확률과_정규분포_v2.pdf)의 기댓값·포아송분포를 반영하고, [실습 결과](%7B03%7D_DATA_STATISTICS/DAY03/RESULTS_2026-12-17.md)에 표·확률·그래프 실행 현황을 정리했습니다.

## 이전 학습 · 2026-12-15

[DAY02 분포와 그룹별 요약](%7B03%7D_DATA_STATISTICS/DAY02/STUDY_NOTES.md) · [Matplotlib 정리](%7B03%7D_DATA_STATISTICS/DAY02/MATPLOTLIB_NOTES.md)

강의 PDF 두 개와 실습 노트북을 연결해 히스토그램·왜도·첨도·로그 변환, `groupby`·`rolling`·`resample`, Auto MPG 분석 결과를 정리했습니다.

## 실행 환경

준비교육에서 Windows 11, Anaconda, VS Code와 Python 3.11 환경 `PY311`을 사용했습니다. [개발환경 정리](%7B00%7D_PRE/DAY01/STUDY_NOTES.md)와 [Conda 패키지 기록](docs/environment)을 참고하세요. 현재 파일 디버그 실행에는 [공통 VS Code 설정](.vscode)을 사용합니다.

데이터 통계 수업은 Python 3.12의 `STAT_PY312` 커널을 사용합니다. 각 실습의 상대 경로는 해당 `DAY` 폴더를 기준으로 합니다.

