# 데이터베이스·웹 크롤링 학습 기록

## DAY05 · 2026-12-30

- [Playwright 기초·페이지 클릭 학습 노트](CRAWING/DAY05/STUDY_NOTES.md)
- [실행 확인·미완성 작성 칸](CRAWING/DAY05/RESULTS_2026-12-30.md) · [실제 브라우저 실행 기록](CRAWING/DAY05/EXECUTION_2026-12-30.json)
- [기본 조회 작성본](CRAWING/DAY05/ex_playwright_basic.py) · [3페이지 클릭 작성본](CRAWING/DAY05/ex_playwright_click.py) · [연습 서버](CRAWING/DAY05/practice_server.py)
- [DAY05 교안 40쪽](CRAWING/DAY05/MATERIALS/DAY05_브라우저자동화.pdf) · [분리된 DAY04 교안 56쪽](CRAWING/DAY04/MATERIALS/DAY04_동적크롤링.pdf)

Python 파일 11개 구문과 작성본 2개를 확인했다. 실제 Chromium에서 기본 12건·품절 2건, 클릭 36건·고유 번호 36개를 검증했다. 검증 중에만 창과 느린 동작을 끄고 임시 로컬 포트로 실행했으며 원본 코드는 그대로다. 별도 실습 작성 칸과 미작성 예제를 표시했다.

## DAY04 · 2026-12-29

- [정적·동적 페이지와 브라우저 자동화 학습 노트](CRAWING/DAY04/STUDY_NOTES.md)
- [검증 결과·미작성 문제](CRAWING/DAY04/RESULTS_2026-12-29.md) · [실행 기록](CRAWING/DAY04/EXECUTION_2026-12-29.json)
- [동적 크롤링 작성본](CRAWING/DAY04/ex_동적크롤링.ipynb) · [연습 서버](CRAWING/DAY04/practice_server.py)
- [Playwright 예제·실습 폴더](CRAWING/DAY04) · [DAY04 교안](CRAWING/DAY04/MATERIALS/DAY04_데이터수집_동적크롤링_브라우저자동화.pdf)
- [추가 완료한 Open API 실습](CRAWING/DAY03/ex_openAPI.ipynb) · [박스오피스 CSV](CRAWING/DAY03/boxoffice_20261226.csv)
- [SL Award 과제](CRAWING/DAY03/과제_SL_Award_뉴스수집_4페이지.ipynb) · [52건 CSV](CRAWING/DAY03/SL_award.csv) · [표시 연도별 그래프](CRAWING/DAY03/SL_award_연도별.png)

구문 59개와 작성 코드 11셀을 확인했다. 정적 12건·동적 0건·숨겨진 탭 36건을 로컬 서버로 비교했다. Open API 실습 6개는 작성·실행 기록이 있고, DAY04 뒤쪽 문제는 미작성으로 구분했다. 인증키·다운로드 이미지·사진 ZIP은 공개하지 않는다.

## DAY03 · 2026-12-28

- [여러 페이지·이미지·URL·Open API 학습 노트](CRAWING/DAY03/STUDY_NOTES.md)
- [검증 결과와 미작성 실습](CRAWING/DAY03/RESULTS_2026-12-28.md) · [실행 기록](CRAWING/DAY03/EXECUTION_2026-12-28.json)
- [도서 50쪽 수집](CRAWING/DAY03/ex_01_book.ipynb) · [원본 CSV](CRAWING/DAY03/book_scrape.csv) · [열 정리 CSV](CRAWING/DAY03/book_scrape_정리.csv)
- [SL 뉴스 수집](CRAWING/DAY03/ex_SL.ipynb) · [뉴스 CSV](CRAWING/DAY03/SL_news.csv)
- [URL 분해·결합](CRAWING/DAY03/ex_urlparser.ipynb) · [이미지 수집](CRAWING/DAY03/ex_검색%20결과%20수집_icrawler.ipynb) · [Open API](CRAWING/DAY03/ex_openAPI.ipynb)
- [DAY03 교안](CRAWING/DAY03/MATERIALS/DAY03_openAPI활용%20크롤링.pdf)
- [DAY02 34쪽까지의 실습](CRAWING/DAY02/%5B복습문제%5D_1224_CSS선택자와_한쪽수집_34p.ipynb): 예제는 제공하고 교안 실습 9문제만 직접 작성.

코드 28셀을 외부 요청 없이 확인했다. 뉴스 CSV 5행·3열, 도서 데이터 1,000건을 확인했다. 원본 도서 CSV의 쉼표 문제 137건은 원본을 보존하고 별도 수정본에 반영했다. Open API 실습 6개·이미지 실습 3개·DAY02 남은 실습 6개를 표시했다. 인증키가 없어 KOBIS 실제 요청은 하지 않았다. 검색 이미지와 표지는 업로드하지 않는다.

## DAY02 · 2026-12-24

- [HTML 태그·CSS 선택자 학습 노트](CRAWING/DAY02/STUDY_NOTES.md)
- [실행 확인·다음 학습 범위](CRAWING/DAY02/RESULTS_2026-12-24.md) · [검증 출력 JSON](CRAWING/DAY02/EXECUTION_2026-12-24.json)
- [태그의 속성과 텍스트](CRAWING/DAY02/ex_05_attrs.ipynb)
- [class·id·속성 선택자](CRAWING/DAY02/ex_06_css_selector.ipynb)
- [자손·자식·순서 선택자](CRAWING/DAY02/ex_07_css_selector.ipynb)
- [HTML 기초](CRAWING/DAY02/ex_001.html) · [링크·이미지·목록](CRAWING/DAY02/ex_002.html) · [표](CRAWING/DAY02/ex_003.html) · [CSS 적용](CRAWING/DAY02/ex_004.html)
- [DAY02 교안 1224본](CRAWING/DAY02/MATERIALS/DAY02_데이터수집_웹크롤링_1224.pdf) · [태그 보충자료](CRAWING/DAY02/MATERIALS/%5B보충%5D_태그_이해하기.pdf) · [부록 HTML·CSS](CRAWING/DAY02/부록_태그_이해하기_예제/부록_태그_이해하기_예제)
- [DAY01 교안 1223본](CRAWING/DAY01/MATERIALS/DAY01_데이터수집_웹크롤링_1223.pdf): 기존 DAY01 PDF와 별도 보관

노트북 3개의 코드 셀 21개·결과 확인 36개를 DATA_PY311에서 검증했다. 도서 사이트는 저장된 HTML 출력으로 재검증했으며 새 요청은 하지 않았다. 현재 실습의 직계 p가 교안보다 2개 많은 점을 설명하고, 교안 후반의 여러 페이지·이미지 수집은 미작성 범위로 구분했다.

## DAY01 · 2026-12-23

- [웹 크롤링 복습 노트](CRAWING/DAY01/STUDY_NOTES.md)
- [Oracle 설치·접속 복습 노트](SQL/STUDY_NOTES.md)
- [실행 확인·미완성 부분](CRAWING/DAY01/RESULTS_2026-12-23.md)
- [페이지 요청·도서 추출 실습](CRAWING/DAY01/ex02_crawing.ipynb)
- [robots.txt 실습 원본](CRAWING/DAY01/ex_robots.ipynb)
- [HTML 구조 연습](CRAWING/DAY01/my_home.html)
- [패키지 버전 확인](CRAWING/DAY01/check.py)
- [실습 결과 book.csv](CRAWING/DAY01/book.csv)
- [실습 계정 생성 SQL](SQL/add_user.sql)

## 추가 복습 · find/find_all · 네이버 영화 CSV

- [find/find_all 복습문제 작성본](CRAWING/DAY01/%5B복습문제%5D_find_find_all.ipynb): 저장된 확인 결과 **29개 중 29개 맞음**, 결론 작성 포함.
- [부품 실습 HTML 1쪽](CRAWING/DAY01/parts_page1.html) · [2쪽](CRAWING/DAY01/parts_page2.html) · [3쪽](CRAWING/DAY01/parts_page3.html) · [CSS 연습 HTML](CRAWING/DAY01/books_css.html)
- [네이버 영화 추출 노트북](CRAWING/DAY01/네이버영화_CSV_초안.ipynb) · [naver.csv](CRAWING/DAY01/naver.csv) · [영화 HTML 실습 샘플](CRAWING/DAY01/naver_movies_sample.html)

네이버 실습은 사용자가 브라우저에서 제공한 HTML에 포함된 **8편의 스냅샷**을 처리한다. 현재 상영작 전체나 실시간 정보를 검증한 결과는 아니다. 자동 웹 요청 없이 로컬 파일에서 제목·개봉·별점·출연정보를 추출하며, 정확한 헤더와 쉼표가 있는 출연정보의 4열 보존을 확인했다.

전체 브라우저 HTML `naver.html`은 업로드하지 않는다. 원본이 없으면 노트북이 `naver_movies_sample.html`을 자동 선택한다. 샘플에는 필요한 영화 태그만 남겼으며 브라우저 메타데이터·스크립트·이벤트 처리·외부 링크는 제거했다. 샘플만으로 실행해도 원본 HTML에서 만든 CSV와 같은 8행을 얻는다.

## 강의자료

- [DAY01 데이터수집·웹크롤링](CRAWING/DAY01/MATERIALS/DAY01_데이터수집_웹크롤링.pdf)
- [보충 robots.txt 읽는 법](CRAWING/DAY01/MATERIALS/[보충]_robots.txt%20읽는%20법.pdf)
- [DAY01 Oracle 설치와 접속 확인](SQL/MATERIALS/DAY01_Oracle%20설치와%20접속%20확인.pdf)

## 실행 환경·파일 상태

실제 사용 환경은 `DATA_PY311` / Python 3.11이다. 교안의 환경 이름 `DATA_311`과 구분한다.

```powershell
conda activate DATA_PY311
conda install requests beautifulsoup4 oracledb
python CRAWING/DAY01/check.py
```

`check.py`는 기존 학습 패키지 pandas·matplotlib·seaborn도 함께 확인한다. 크롤링 노트북은 VS Code에서 `DATA_PY311` 커널을 선택하고 위에서부터 실행한다. 상대경로 `./book.csv`는 실행 작업 폴더 기준이다.

실습 코드는 사용자가 작성한 상태를 보존했다. `ex_robots.ipynb`는 검토 중 단독 `T`가 제거된 최신본을 확인했고 로컬 규칙으로 실행 흐름을 검증했다. 실제 Google 규칙 재요청은 이번 검증에서 하지 않았다. 삭제했던 `robots_utils.py`는 업로드하지 않는다.

공개 저장소의 `SQL/add_user.sql`에는 실제 비밀번호 대신 `YOUR_PASSWORD`를 넣었다. 실행 전 본인 실습 비밀번호로 바꾼다. 로컬 원본 SQL 파일은 변경하지 않았다. 계정 생성·권한 부여를 이번 검증에서 다시 실행하지 않았다.

강의 PDF는 제공받은 수업자료다. 원 저작자 CodeReflector의 표시를 유지하며 저장소 코드와 동일한 라이선스라고 간주하지 않는다.
