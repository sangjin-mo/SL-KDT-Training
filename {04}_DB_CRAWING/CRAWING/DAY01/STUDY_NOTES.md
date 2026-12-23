# DAY01 복습 · 웹 크롤링

학습일: 2026-12-23. 수업 실습과 [웹 크롤링 강의자료](MATERIALS/DAY01_데이터수집_웹크롤링.pdf), [robots.txt 보충자료](MATERIALS/[보충]_robots.txt%20읽는%20법.pdf)를 바탕으로 정리했다.

## 1. 오늘 실제 진행한 순서

**환경 확인 → robots.txt 확인 → HTML 구조 작성 → 페이지 요청 → 인코딩 확인 → BeautifulSoup 객체화 → 태그 검색 → 첫 페이지 20권 추출 → CSV 저장**

| 파일 | 작성한 내용 |
|---|---|
| check.py | pandas·matplotlib·seaborn·requests·bs4·oracledb의 `__version__` 출력 |
| ex_robots.ipynb | RobotFileParser로 Google 규칙 읽기·주소별 확인. 단독 `T`가 제거된 최신본 기준 |
| my_home.html | html/head/title/body/h1/div, id·class 구분 |
| ex02_crawing.ipynb | 첫 페이지 요청·인코딩·태그 속성·도서명/가격 추출·파일 저장 |
| book.csv | 20권의 화면 제목과 통화 기호를 뺀 가격. 헤더 없음 |

## 2. 패키지 설치 이름과 import 이름

```python
import requests
from bs4 import BeautifulSoup
import oracledb
```

- `requests`: URL에 요청하고 응답을 받는다.
- 설치 이름 `beautifulsoup4`, import 이름 `bs4`: HTML 문자열을 검색 가능한 객체로 만든다.
- `oracledb`: Python에서 Oracle에 접속해 SQL을 실행하는 패키지. 오늘 크롤링 코드에는 아직 DB 저장이 없다.
- `urllib.robotparser`: Python 표준 라이브러리. 별도 설치 불필요.
- `requests as re`는 현재 check.py에서 사용한 별칭이다. 보통 정규식 모듈도 `re`이므로 같은 파일에서 함께 쓰면 이름이 겹치지 않도록 주의한다.

## 3. robots.txt 읽기

강의 연결: 보충자료 2~8쪽, 웹 크롤링 교안 16쪽.

| 문법 | 의미 |
|---|---|
| User-agent | 규칙을 적용할 크롤러 이름. `*`는 일반적인 전체 대상 |
| Disallow | 수집 제한 경로 |
| Allow | 허용 경로 |
| Sitemap | 사이트 지도 위치 |
| `/` | 루트 경로. `Disallow: /`는 전체 제한 |
| 빈 Disallow | 해당 묶음에 제한 경로 없음 |
| `*`, `$` | 경로 패턴의 와일드카드·끝 표시. 파서 지원 범위 확인 필요 |

```python
from urllib.robotparser import RobotFileParser

rp = RobotFileParser()
rp.set_url("https://www.google.com/robots.txt")
rp.read()
print(rp.can_fetch("*", "https://www.google.com/search?q=python"))
```

- `set_url()`: 읽을 규칙 문서 주소 지정.
- `read()`: 규칙 문서 요청·해석.
- `can_fetch()`: 읽은 규칙으로 주소를 판단. 타겟 페이지 본문을 수집하는 함수는 아니다.
- `True/False`는 robots 규칙 판단 결과다. robots 문서 읽기 실패·차단까지 포함한 상태인지도 구분해야 한다.
- 보충자료는 허용·제한이 겹치면 더 구체적인 경로를 따른다고 설명한다. 같은 자료 7쪽은 Python 버전에 따른 차이도 명시한다. 겹치는 경로의 `can_fetch()` 결과는 문서 규칙과 직접 대조한다.
- 앞서 단독 `T`가 있던 버전은 NameError가 발생할 수 있었으나, 검토 중 해당 셀이 제거된 최신 저장본을 확인했다. 이번 정리에서 원본 코드는 임의 수정하지 않았다.

## 4. HTML 구조

```html
<html>
  <head><title>MY HOME_탭</title></head>
  <body bgcolor="yellow">
    <h1>헤드라인</h1>
    <div id="one" class="div_part">사용자 보여지는 부분1</div>
    <div id="two" class="div_part">사용자 보여지는 부분2</div>
  </body>
</html>
```

- `head`: 문서 정보, `title`: 브라우저 탭 제목, `body`: 화면 본문.
- `h1`: 제목, `div`: 영역 구분.
- `id`: 문서 내 요소의 고유 식별값, `class`: 여러 요소를 같은 그룹으로 묶는 값.
- 두 div의 id는 다르지만 class는 같다. 속성 이름만으로 디자인이 적용되지는 않는다.
- 현대 HTML에서는 문자 인코딩을 `<meta charset="UTF-8">`로 명시하고 색상은 CSS로 지정하는 방식도 학습할 수 있다. 현재 실습 파일은 그대로 보존했다.

## 5. 요청·응답·인코딩

강의 연결: 22쪽, 26~34쪽.

```python
response = requests.get(URL)
print(response.status_code)
response.encoding = "utf-8"
htmlBS = BeautifulSoup(response.text, "html.parser")
```

- `requests.get()`: `Response` 객체 반환.
- `status_code`: 200 성공, 404 페이지 없음 등 요청 결과.
- `response.text`: HTML 전체 문자열. 화면에서 보이는 텍스트만 있는 것이 아니다.
- 인코딩 지정 전 가격은 `Â£51.77`, UTF-8 지정 후 `£51.77`로 확인됐다.
- 문자열 인덱스는 인코딩을 바꾸면 위치가 달라질 수 있다. 실제 데이터 추출에는 태그 검색을 사용한다.
- 현재 요청 코드는 타임아웃·실패 처리가 없는 학습 원본이다. 추가 학습 시 `timeout`과 상태 코드 확인을 붙인다.

## 6. 태그 객체에서 무엇을 꺼내는가?

강의 연결: 36~44쪽.

| 코드 | 결과 |
|---|---|
| `htmlBS.find("h1")` | 첫 h1 태그. 없으면 None |
| `htmlBS.find_all("article")` | 조건에 맞는 모든 태그의 목록 형태 ResultSet |
| `tag.name` | 태그 이름 |
| `tag.attrs` | 속성 사전 |
| `tag.string` | 단일 문자열로 볼 수 있으면 문자열, 복합 구조에 따라 None |
| `tag.text`, `tag.get_text()` | 자손 태그 안의 텍스트까지 추출 |
| `tag["title"]` | title 속성. 없으면 KeyError |
| `tag.get("title")` | title 속성. 기본값이 없으면 None |
| `find(..., class_="price_color")` | class 속성 조건 검색. Python 예약어 class와 구분 |

**도서 제목에서 가장 중요한 차이**

```html
<a title="A Light in the Attic">A Light in the ...</a>
```

```python
aTag.get_text()   # A Light in the ... : 화면의 축약 제목
aTag["title"]    # A Light in the Attic : 전체 제목
```

현재 작성본의 제목 추출과 CSV는 `get_text()`를 사용하므로 긴 제목이 축약돼 있다. 출력 성공과 전체 제목 추출 완료는 구분한다.

## 7. 한 페이지에서 제목·가격을 맞춰 추출

현재 강의 풀이 방식:

```python
artList = htmlBS.find_all("article")
for art in artList:
    book_name = art.find_all("a")[1].get_text()
    book_price = art.find("p", class_="price_color").get_text()
```

- 한 권의 `article` 안에서 두 값을 함께 꺼내 제목·가격의 대응을 유지한다.
- `find_all("a")[1]`은 해당 구조에서 두 번째 링크다. 페이지 구조가 달라지면 다시 확인한다.
- `section`의 a 태그는 이미지 링크·제목 링크가 번갈아 나오고 NEXT가 붙어 현재 41개다. `range(1, len(aTGList)-1, 2)`는 그 구조에 의존한다.
- 일반화할 때는 제목 위치인 `art.find("h3").find("a")["title"]` 또는 `art.select_one("h3 > a")["title"]`로 범위를 좁힌다.

## 8. CSV 저장과 현재 결과

현재 마지막 셀:

```python
with open("./book.csv", mode="w", encoding="utf-8") as F:
    for art in htmlBS.find_all("article"):
        book_name = art.find_all("a")[1].get_text()
        book_price = art.find("p", class_="price_color").get_text()
        F.write(f"{book_name},{book_price[1:]}\n")
```

- `with`: 파일 사용 후 닫기.
- `w`: 같은 이름의 파일이 있으면 덮어쓰기.
- `book_price[1:]`: 맨 앞 `£` 문자 제외. 아직 float 변환은 아니다.
- 결과 파일은 헤더 없이 20행 × 2필드다. 읽을 때 `header=None` 또는 `names`를 지정해야 첫 책이 헤더로 사라지지 않는다.

```python
bookDF = pd.read_csv("book.csv", header=None, names=["도서명", "가격"])
```

**추가 복습 예시: 전체 제목과 CSV 인용 처리** — 원본 셀에 적용한 코드가 아니라 개선 예시다.

```python
import csv

with open("book_review.csv", "w", encoding="utf-8-sig", newline="") as F:
    writer = csv.writer(F)
    writer.writerow(["도서명", "가격"])
    for art in htmlBS.find_all("article"):
        title = art.find_all("a")[1]["title"]
        price = art.find("p", class_="price_color").get_text(strip=True)
        writer.writerow([title, float(price.removeprefix("£"))])
```

문자열을 쉼표로 직접 합치면 전체 제목 안의 쉼표·따옴표가 열 구조를 깨뜨릴 수 있다. `csv.writer()`나 DataFrame의 `to_csv(index=False)`를 사용하면 CSV 인용 처리를 맡길 수 있다.

## 9. 사실 → 의미 → 다음 확인

- **사실:** 첫 페이지에서 article 20개, 가격 20개를 확인했고 제목·가격 CSV 20행을 작성했다.
- **의미:** 요청→객체화→상위 영역 안에서 값 추출→파일 저장의 기본 흐름을 구현했다.
- **다음 확인:** 전체 제목 속성 추출·CSV 인용 처리·요청 실패 처리·여러 페이지 수집·Oracle 저장은 현재 코드와 구분해 확장한다.

## 10. 강의자료 기준 남은 복습

아래는 교안에 있지만 현재 파일에서 완료 기록을 확인하지 못한 항목이다. 모든 슬라이드를 오늘 실습 완료한 것으로 표시하지 않는다.

| 위치 | 남은 내용 |
|---|---|
| robots 원본 | 실제 Google 응답과 세 경로의 판단 결과 대조. 단독 T는 최신본에서 제거됨 |
| 웹 교안 33쪽 | 2쪽 요청·UTF-8의 £ 확인·100쪽 실패 상태 처리 |
| 웹 교안 46쪽 | 두 번째 책 전체 제목, 가격 목록 길이·앞 3개, Page 1 of 50 추출 |
| 웹 교안 41~45쪽 | CSS 선택자·select/select_one·평점 속성 추출 |
| 웹 교안 49~60쪽 | 숫자형 가격 변환·urljoin·get_books 함수·요청 간격·여러 쪽·book_id |
| 웹 교안 61쪽 | 3쪽 가격 필터·상위 3권·4~5쪽 추가 수집 |
| DB 연계 | oracledb 연결·테이블 생성·도서 저장 코드는 아직 없음 |

## 11. 추가 복습 완료 · find/find_all 12단계

[복습문제 작성본](%5B복습문제%5D_find_find_all.ipynb)의 저장된 최종 확인은 **29/29**다. 원래의 확인 도구·문제·사용자 답안은 수정하지 않았다. 사용자 코드만 로컬 HTML로 재생해 핵심 추출 결과를 추가 확인했다.

| 배운 부분 | 구분·확인 결과 |
|---|---|
| 문서 전체와 태그 하나 | soup는 전체 문서, h1_tag는 제목 태그 하나. 부품 상자는 soup에서 검색 |
| class_ | HTML 속성은 class, Python 예약어와 구분하는 인자가 class_ |
| 속성 검색 | `attrs={"data-id": "P1005"}`. 소문자 p1005는 다른 값 |
| find와 find_all | 첫 태그/None 대 여러 태그의 ResultSet/빈 목록 |
| 순회·제한 | `limit=3`, 태그 이름 목록 `["h1", "h3"]`, for로 태그 객체 순회 |
| 여러 class | class_="out"은 stock out처럼 여러 class 중 out이 있는 태그도 검색 |
| 문자열 정리 | 쉼표·원을 지우고 int로 변환. 합계 2,390,500원, 최대 314,500원, 최소 44,000원 |
| 재고 조건 | 카드 안의 품절 태그가 None이 아니면 전체 이름 수집. 품절 2개 |
| 없는 태그 | find 결과는 None 확인 후 메서드 사용. find_all 결과의 [0]은 비어 있지 않을 때 사용 |

제출 결론에는 반환 모양과 태그가 없는 경우의 차이를 적었다. 반복문에서 문자열 태그 이름과 실제 태그 객체를 혼동하지 않는 것이 중요했다.

## 12. 네이버 영화 CSV · 제공 HTML에서 로컬 추출

[작성 노트북](네이버영화_CSV_초안.ipynb)은 자동 수집 대신 사용자가 제공한 HTML 스냅샷을 사용한다. 저장소의 정리된 [샘플 HTML](naver_movies_sample.html)로도 같은 결과를 재현한다.

| 범위·항목 | 실제 확인한 구조 |
|---|---|
| 영화 목록 | div의 class `_au_movie_list_content_wrap` |
| 영화 한 편 | div의 class `card_item`, 8개 |
| 제목 | a.this_text의 화면 글자. 포스터 img의 alt가 전체 제목이어서 우선 사용 |
| 개봉 | dl.info_group에서 첫 dt가 개봉/재개봉인 묶음의 dd |
| 별점 | 같은 영화 안의 span.num |
| 출연정보 | 첫 dt가 출연인 묶음의 dd |
| 저장 | csv.writer, utf-8-sig, 첫 줄 `제목,개봉,별점,출연정보` |

- `movie.find("dd")`만 쓰면 첫 값인 장르(예: 액션)가 나올 수 있었다. 라벨을 확인해 개봉과 출연을 구분했다.
- 링크 제목 한 개는 ...으로 축약돼 있었다. 실제 제공 HTML의 포스터 alt에서 전체 제목을 확인했다.
- 재개봉 항목도 날짜를 개봉 열에 넣었다.
- 출연자 이름에 쉼표가 있으므로 csv.writer로 하나의 필드에 보존했다.
- **검증:** 헤더 + 영화 8행, 각 행 4열, 누락 0. 샘플만 있는 폴더에서 실행해 원본 HTML 결과와 일치했다.
- 이는 제공 데이터의 추출 검증이며 영화 정보의 사실성·실시간성까지 검증한 것은 아니다.
