# DAY03 학습 노트 · 여러 페이지 수집, 이미지, URL, Open API

2026-12-28 · 사용 환경 DATA_PY311 · 이전 [DAY02 노트](../DAY02/STUDY_NOTES.md)

## 2026-12-29 추가 학습 · 현재 작성 상태

- Open API 실습 1-1~1-3, 2-1~2-3 모두 작성·실행 기록 확인.
- boxoffice_20261226.csv 10행·3열 저장. kobis_key.txt는 로컬에만 보관하고 업로드 제외.
- SL Award 1~4페이지 52건 수집. [노트북](과제_SL_Award_뉴스수집_4페이지.ipynb) · [CSV](SL_award.csv) · [연도별 그래프](SL_award_연도별.png).
- Award CSV는 제목·사진 URL·표시 날짜 3열이다. 실제 사진 52개와 ZIP은 로컬에만 남긴다.
- [DAY04 노트](../DAY04/STUDY_NOTES.md)에서 정적·동적 페이지, onclick, Network, 요청 변수와 Playwright 개념으로 이어진다.
- 최신 검증: [DAY04 및 DAY03 결과](../DAY04/RESULTS_2026-12-29.md). 외부 API 재호출 없이 JSON·로컬 서버 코드 11셀 확인.

## 1. 오늘까지의 학습 흐름

| 단계 | 배운 내용 | 실습 |
| --- | --- | --- |
| HTML 수집 | requests → 인코딩 → BeautifulSoup → CSS 선택자 | SL 뉴스·도서 |
| 여러 페이지 | 주소의 page 번호 변경 → 함수 → 반복 수집 | 도서 1~50쪽 |
| URL 다루기 | urlparse·urlsplit으로 분해, urljoin으로 결합 | URL 예제 |
| 이미지 | src 추출 → 절대 주소 → 바이너리 저장 → 크기 확인 | 책 표지·icrawler |
| Open API | 요청 변수 → JSON → dict·list → DataFrame | JSON 예제·KOBIS 준비 |

작성된 코드, 저장된 결과, 실제로 다시 실행한 범위는 구분한다. 12/28 정리에서는 키 파일이 없어 KOBIS를 호출하지 않았다. 12/29 추가 작성 상태는 위에 구분했다. 교안의 영화명·관객 수는 예시이며 현재 실측 결과로 사용하지 않는다.

## 2. 강의자료와 연결

| 자료 | 내용과 실습 연결 |
| --- | --- |
| [DAY01 1223본](../DAY01/MATERIALS/DAY01_데이터수집_웹크롤링_1223.pdf) | 요청·응답, HTML, find/find_all 복습 |
| [DAY02 1224본](../DAY02/MATERIALS/DAY02_데이터수집_웹크롤링_1224.pdf) | 4~34쪽 선택자·한 쪽 수집, 35~47쪽 값 정리·여러 쪽, 53~66쪽 이미지 |
| [DAY03 Open API](MATERIALS/DAY03_openAPI활용%20크롤링.pdf) | 4~16쪽 API·params·JSON·키 관리, 17쪽 JSON 실습, 20~29쪽 KOBIS, 30쪽 실습 |

페이지는 PDF 페이지 기준이다. 제공 자료의 실습 지시는 학습 범위 확인에만 사용했다. 원 저작자 CodeReflector 표시를 유지하며 저장소 코드와 같은 라이선스로 간주하지 않는다.

## 3. 게시판 목록과 상세 페이지를 구분한다

[ex_SL.ipynb](ex_SL.ipynb)은 첫 페이지의 뉴스 5건을 수집한다. 전체 게시판 수집 코드는 아직 작성본에 포함하지 않았다.

1. requests.get(URL)로 목록 HTML을 받는다.
2. BeautifulSoup(response.text, "html.parser")로 객체를 만든다.
3. 뉴스 영역을 반복하며 a의 href와 목록 날짜를 얻는다.
4. 각 href로 상세 페이지를 요청한다.
5. 상세 제목·본문과 목록 날짜를 사전으로 묶어 rows에 추가한다.
6. DataFrame으로 변환하고 SL_news.csv에 저장한다.

| 실제 선택자 | 찾는 정보 | 꺼내는 방식 |
| --- | --- | --- |
| td.td_subject div.bo_tit | 뉴스 한 건의 영역 | select로 여러 건 |
| a.listSbjA | 상세 주소 | ["href"] |
| .listInfo > u | 목록의 작성일 | get_text(strip=True) |
| #bo_v_title | 상세 제목 | get_text(strip=True) |
| #bo_v_con | 본문 글자 전체 | get_text("\n", strip=True) |

목록의 줄인 내용 대신 상세 본문을 읽는다. 제목도 상세 페이지에서 읽어 목록의 공지 표시가 섞이지 않게 했다. 본문 속 이미지를 내려받는 것은 아니다. 줄바꿈을 구분자로 넣으면 텍스트 조각 사이에 줄바꿈이 생기며 원래 화면의 배치를 그대로 복제하는 것은 아니다.

row는 뉴스 한 건의 dict, rows는 여러 건의 list다. rows.append(row)는 한 건을 목록 끝에 추가한다. time.sleep(1)은 다음 요청 전 1초 쉬는 코드다.

CSV 확인 결과는 **5행 × 3열, 제목·내용·날짜 순서, 빈 값 0개**다. 본문 길이는 각각 1,212·963·680·839·1,148자다. 화면 표에서 말줄임표가 보여도 CSV 본문은 잘린 것이 아니다.

newsDF는 실행 중 메모리에 있는 표이고, SL_news.csv는 디스크 파일이다. 커널을 재시작하면 pd.read_csv("SL_news.csv")로 다시 표를 만들 수 있다. 저장 당시 사이트 내용의 스냅샷이며 이번 정리에서 사이트에 재요청하지 않았다.

## 4. 도서 50쪽 수집과 CSV의 쉼표 문제

[ex_01_book.ipynb](ex_01_book.ipynb)의 get_bookdata(url)는 한 쪽 HTML에서 20권의 이름·가격·상세 주소·이미지 주소를 추출한다. urljoin(URL, f"page-{idx}.html")으로 주소를 만들고 1~50쪽의 결과를 파일에 이어 쓴다.

- 이름: h3 > a의 title 속성으로 전체 제목을 읽는다.
- 가격: p.price_color의 글자이며 £가 붙은 문자열이다.
- 도서·이미지 주소: 현재 결과에는 상대 주소로 남아 있다.
- 현재 all_books.extend(books)는 주석이므로 전체 목록은 메모리에 누적하지 않고 파일에만 기록한다.
- 현재 50쪽 루프에는 요청 사이 sleep이 없다. 재수집 시 앞서 배운 대기를 넣는 것이 보완점이다.

원본 [book_scrape.csv](book_scrape.csv)는 데이터 1,000건이다. 하지만 제목에 쉼표가 있어 일반 CSV 리더로 열면 **137건이 4열을 초과**한다. 원인은 제목을 쉼표와 함께 문자열로 직접 이어 쓰면서 CSV 인용 처리를 하지 않은 것이다.

[book_scrape_정리.csv](book_scrape_정리.csv)는 기존 파일의 각 줄을 오른쪽에서 3번 나누어 이름·가격·주소·이미지를 복원하고 csv.writer로 저장했다. 가격 형식과 1,000건·4열 보존을 확인했다. 제목의 쉼표를 지우지 않았다. 원본 노트북·원본 CSV는 보존했으므로 원래 노트북으로 다시 수집하면 원본 CSV의 문제는 재발한다. 이후 수집 코드에서는 csv.writer 또는 DataFrame.to_csv를 사용해야 한다.

## 5. URL 분해와 결합

[ex_urlparser.ipynb](ex_urlparser.ipynb)은 외부 요청 없이 실행할 수 있다.

| 함수 | 역할 | 주의 |
| --- | --- | --- |
| urlparse(url) | scheme·netloc·path·params·query·fragment 6요소 | 마지막 경로 구간의 params를 분리 |
| urlsplit(url) | 5요소로 분해 | params를 path에 포함 |
| urljoin(base, relative) | 상대 주소를 기준 주소와 결합 | 단순 문자열 덧셈과 다름 |
| parse_qs(query) | 질의 문자열을 dict로 변환 | 값은 목록 |

기준 주소 끝에 /가 없으면 마지막 부분을 파일처럼 보고 대체한다. /로 시작하는 상대 경로는 호스트 바로 아래부터 적용한다. //로 시작하면 호스트도 바뀌고, 절대 URL을 전달하면 그 주소를 사용한다.

개발자 도구의 Copy selector는 BeautifulSoup.select에 넣는 CSS 선택자다. Copy XPath·full XPath는 XPath 표현이므로 select에 넣지 않는다. 복사한 경로는 브라우저 DOM 기준이어서 requests가 받은 HTML과 차이가 있을 수 있다.

## 6. 이미지 다운로드와 파일 확인

[ex_검색 결과 수집_icrawler.ipynb](ex_검색%20결과%20수집_icrawler.ipynb)

- 글자 HTML: response.text / 텍스트 모드.
- 이미지 파일: response.content / wb 모드.
- img["src"]를 urljoin으로 절대 주소로 바꾼다.
- urlretrieve(이미지주소, 저장경로)로 파일을 저장할 수도 있다.
- BingImageCrawler의 root_dir은 저장 폴더, keyword는 검색어, max_num은 최대 개수다. 실제 수집 수는 더 적을 수 있다.
- min_size=(200, 200)은 최소 크기, file_idx_offset은 파일 번호를 이어 붙일 때 사용한다.

현재 저장된 파일을 읽기 전용으로 확인한 결과:

| 로컬 폴더 | 파일 수 | 가로 또는 세로 200 미만 |
| --- | ---: | ---: |
| CRAWING/images/headlamp | 15 | 0 |
| DAY03/images/headlamp | 20 | 0 |
| DAY03/images/taillamp | 20 | 0 |
| DAY03/images/sidemirror | 20 | 0 |
| CRAWING/covers | 1 | 1 (cover_20.jpg) |

현재 존재하는 파일 수이지 처음 수집한 총수나 삭제 이력 전체를 증명하는 값은 아니다. covers의 남은 파일도 이번 작업에서 삭제하지 않았다. 검색 이미지와 표지 파일은 이번 GitHub 업로드에 포함하지 않는다.

### 경로와 파일 잠금 오류에서 배운 점

- folder = "sidemirror"는 현재 작업 폴더 바로 아래를 뜻한다. 실제 경로는 DAY03/images/sidemirror였다.
- for folder in targets.values()가 끝나면 folder에는 마지막 문자열 sidemirror가 남는다. 이전 경로 변수를 덮어쓸 수 있다.
- ../images/headlamp와 images/headlamp는 다른 위치다. 현재 4-3 옵션 셀은 저장 경로와 확인 경로가 서로 달라 수집 수 확인이 잘못될 수 있다.
- WinError 32는 다른 프로그램 또는 열린 이미지 객체 때문에 삭제하지 못할 때 발생할 수 있다. with Image.open(path) as img로 열면 블록을 벗어날 때 파일이 닫힌다.
- 크기 보기 셀에는 아직 img = Image.open(path)가 남아 있어 이전 실행의 객체가 파일을 잡고 있을 수 있다. 커널 재시작이나 뷰어 닫기가 필요할 수 있다.
- 삭제 후보 목록에는 열기 오류가 난 파일도 들어간다. 모든 오류가 이미지 손상을 의미하는 것은 아니다. 후보를 확인하고 삭제 여부를 판단한다.

## 7. HTML 크롤링과 Open API

[ex_openAPI.ipynb](ex_openAPI.ipynb)

| 구분 | HTML 크롤링 | API 수집 |
| --- | --- | --- |
| 응답 | HTML | 이번 예제는 JSON |
| 값 찾기 | select·get_text·속성 | dict 키·list 인덱스 |
| 준비 | 페이지 구조 확인 | 문서·인증키·요청 변수 확인 |
| 결과 정리 | list → DataFrame → CSV | 동일 |

API를 사용해도 인증 방식·호출 한도·응답 형식은 서비스별 문서로 확인한다. API는 화면 HTML이 아니라 정해진 데이터 응답을 다루는 인터페이스다.

### JSON과 요청 변수

```python
import json
text = '{"name": "헤드램프", "lines": ["A", "B"]}'
data = json.loads(text)
print(data["lines"][0])
```

json.loads는 JSON 문자열을 파이썬 값으로 변환한다. requests 응답의 res.json()도 JSON 내용을 파이썬 값으로 변환한다. dict는 키, list는 인덱스로 접근한다.

KOBIS 예제의 요청 변수는 params = {"key": KEY, "targetDt": "20261226"}다. requests.get(URL, params=params)가 주소의 query를 조립한다. 영화 목록 위치는 data["boxOfficeResult"]["dailyBoxOfficeList"]다. rank·audiCnt가 문자열이면 int로 변환한 뒤 계산한다. HTTP 200이어도 faultInfo가 있으면 정상 영화 목록 응답이 아닐 수 있다.

kobis_key.txt는 노트북과 같은 폴더에 본인이 생성해야 한다. 키를 코드·출력·저장소에 공개하지 않는다. 12/28 확인 당시에는 키 파일·박스오피스 CSV가 없었다. 12/29에는 키가 로컬에 준비되고 실제 실행 출력과 박스오피스 CSV 10건이 저장된 상태를 확인했다. 이번 업로드 검증에서는 API를 다시 호출하지 않았다.

## 8. 작성 상태와 보완 사항

| 파일 | 남은 부분 |
| --- | --- |
| DAY02 34쪽 복습문제 | 실습 1~3은 코드 작성됨. 실습 4~9의 작성 칸은 비어 있음. 확인 셀 입력 여부는 별도로 확인 필요 |
| ex_openAPI.ipynb | 12/29 기준 실습 6개 모두 작성·실행 기록 확인. 키는 로컬 보관, 박스오피스 CSV는 10건 |
| 이미지 수집 노트북 | 마지막 실습 1~3 미작성. 경로 변수·열린 이미지 객체 보완 필요 |
| ex_01_book.ipynb | 수집 결과는 존재. 원본 CSV 인용 처리, 상대 주소 사용 목적, 요청 간 대기 보완 필요 |
| ex_SL.ipynb | 첫 페이지 완료. 전체 페이지 수집은 작성본에 포함되지 않음 |

## 9. 검증 범위

구문 검사를 전체 작성본에 적용했다. URL 예제·JSON 예제와 저장 HTML을 사용한 도서 추출 코드 **28셀**을 실행했다. 현재 뉴스 사이트·KOBIS·검색 엔진을 다시 요청하지 않았고, 50쪽 재수집·이미지 다운로드·삭제 코드도 실행하지 않았다. 실제 저장된 CSV와 이미지 크기는 읽어서 확인했다. [검증 결과](RESULTS_2026-12-28.md)와 [실행 기록](EXECUTION_2026-12-28.json)에 범위를 남겼다.
