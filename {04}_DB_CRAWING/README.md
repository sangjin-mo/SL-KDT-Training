# 데이터베이스·웹 크롤링 학습 기록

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
