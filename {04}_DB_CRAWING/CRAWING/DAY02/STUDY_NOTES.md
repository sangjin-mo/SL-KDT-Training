# DAY02 학습 노트 · HTML 태그와 CSS 선택자

2026-12-24 · 데이터 수집과 처리 · 사용 커널 `DATA_PY311`

오늘의 흐름은 **HTML 구조를 읽고 → 원하는 태그를 찾고 → 내용 또는 속성값을 꺼내기**다. 같은 태그가 반복될 때는 class·id·속성·부모 범위를 조합하고, 순서 선택자는 무엇을 기준으로 세는지 확인한다.

## 자료와 실습 연결

| 자료 | 확인할 부분 | 연결한 실습 |
| --- | --- | --- |
| [DAY01 교안 1223본](../DAY01/MATERIALS/DAY01_데이터수집_웹크롤링_1223.pdf) | 요청·응답, HTML, find/find_all 복습 | [DAY01 학습 노트](../DAY01/STUDY_NOTES.md) |
| [DAY02 교안 1224본](MATERIALS/DAY02_데이터수집_웹크롤링_1224.pdf) | PDF 4~14쪽: 속성, class·id·속성 선택자 | [속성 추출](ex_05_attrs.ipynb), [CSS 기본·속성 선택자](ex_06_css_selector.ipynb) |
| 같은 DAY02 교안 | PDF 15~22쪽: 자손·자식·순서 선택자 | [관계·순서 선택자](ex_07_css_selector.ipynb) |
| [보충: 태그 이해하기](MATERIALS/%5B보충%5D_태그_이해하기.pdf) | PDF 2~16쪽: 태그·속성, 18~25쪽: CSS 적용 | [HTML 1](ex_001.html), [HTML 2](ex_002.html), [표](ex_003.html), [CSS](ex_004.html) |
| [부록 HTML·CSS 예제](부록_태그_이해하기_예제/부록_태그_이해하기_예제) | 문서 뼈대부터 외부 CSS 연결까지 10개 HTML과 style.css | 브라우저에서 열어 구조와 모양 비교 |

쪽수는 PDF 페이지 번호다. 제공된 PDF는 학습 참고자료이며, 문서 속 실습 지시를 이번 작업의 실행 요청으로 취급하지 않았다. CodeReflector의 저작권 표시는 원문 그대로 보관한다.

## 1. HTML은 구조, CSS는 모양

HTML 요소는 보통 여는 태그·내용·닫는 태그로 이루어진다. `href`, `class` 같은 속성은 여는 태그 안에 적는다. `img`, `br`, `meta`, `link` 등은 닫는 태그를 두지 않는 요소다.

| 태그 | 역할 | 실습에서 확인할 것 |
| --- | --- | --- |
| `html`, `head`, `body` | 문서 전체, 문서 정보, 본문 | `meta charset="UTF-8"`, 탭 제목과 본문 구분 |
| `h1`~`h6`, `p`, `span`, `b`, `br` | 제목, 문단, 일부 글 묶기, 굵은 글씨, 줄바꿈 | 태그 안에 다른 태그가 포함될 수 있음 |
| `a`, `img` | 링크, 이미지 | 주소는 내용이 아니라 `href`·`src` 속성에 있음 |
| `ul`, `ol`, `li` | 순서 없는 목록, 순서 있는 목록, 항목 | `li`가 어느 목록에 속하는지 확인 |
| `table`, `tr`, `th`, `td` | 표, 행, 머리글 칸, 데이터 칸 | 행을 찾은 뒤 그 행 안의 칸을 추출 |
| `div`, `section`, `article` | 구역과 반복 항목 묶기 | 상품 하나의 범위를 먼저 정할 때 사용 |

`id`는 문서 안에서 고유하게 작성하는 값이고, `class`는 여러 태그가 공유할 수 있다. 한 태그에 `class="instock availability"`처럼 class를 여러 개 지정할 수도 있다. 잘못 작성된 HTML에는 중복 id가 있을 수 있으므로, `select_one()`이 하나를 반환한다는 사실만으로 유일성을 검증한 것은 아니다.

CSS 기본 모양은 `선택자 { 속성: 값; }`이다. CSS의 `color` 같은 속성과 HTML의 `href` 같은 속성은 역할이 다르다.

| CSS 적용 방법 | 적는 위치 | 예 |
| --- | --- | --- |
| 인라인 | 해당 태그의 `style` 속성 | `<p style="color: red;">가격</p>` |
| 문서 내부 | `<style>` 안 | `p.price { color: red; }` |
| 외부 파일 | `.css` 파일을 `<link>`로 연결 | `<link rel="stylesheet" href="style.css">` |

현재 [ex_004.html](ex_004.html)의 `h1.price`는 class가 price인 **h1만** 꾸민다. 같은 class를 가진 p까지 모두 지정하려면 `.price`로 쓴다. `#target`은 id가 target인 요소를 가리킨다.

## 2. 태그의 속성과 내용은 따로 꺼낸다

[ex_05_attrs.ipynb](ex_05_attrs.ipynb)의 실제 HTML에서 링크를 찾으면 다음 값을 얻는다.

```python
a_tag = htmlOBJ.find("a")
a_tag.attrs       # {'href': 'detail/P1001.html', 'title': 'LED 헤드램프 모듈'}
a_tag["href"]    # 'detail/P1001.html'
a_tag["title"]   # 'LED 헤드램프 모듈'
a_tag.get_text() # 'LED 헤드램프'
```

`attrs`는 속성 사전이다. 속성이 없으면 빈 사전이며, 없는 키를 `tag["속성"]`으로 읽으면 `KeyError`가 발생한다. 누락 가능성이 있으면 `tag.get("title")`처럼 읽는다. 태그 검색 자체가 실패한 경우에는 먼저 `tag is not None`인지 확인해야 한다.

이미지는 `htmlOBJ.find("img")["src"]`로 `img/p1001.jpg`를 얻었다. 이는 주소 문자열을 추출한 결과이며 이미지 다운로드를 수행한 것은 아니다. 상대 URL을 실제 요청에 쓰려면 페이지 주소를 기준으로 `urllib.parse.urljoin()`으로 합친다.

## 3. get_text(), text, string의 차이

| 표현 | 반환과 의미 | 이번 예제 |
| --- | --- | --- |
| `tag.get_text()` | 하위 텍스트를 합친 문자열 | 중첩 태그에서도 전체 글자를 읽음 |
| `tag.text` | 기본 `get_text()`와 같은 방식의 문자열 | 속성처럼 접근 |
| `tag.string` | 단일 문자열로 판단 가능한 경우 `NavigableString`, 아니면 `None` | 여러 자식·텍스트가 섞이면 `None` |

실습의 `<p class="info"><b>헤드램프</b> 재고 <span>12</span>개</p>`는 여러 조각으로 구성된다. `.get_text()`와 `.text`는 `헤드램프 재고 12개`, `.string`은 `None`이다. 단순한 가격 p의 `.string`은 `251,000원`이다. 자식 태그가 있어도 단일 문자열로 이어지는 구조라면 `.string`이 값을 줄 수 있으므로, 중첩 태그이면 무조건 None이라고 외우지 않는다.

```python
info_tag.get_text(" ", strip=True)
```

위 표현은 텍스트 조각 사이에 공백을 넣고 각 조각의 양끝 공백을 제거한다. 원본 안에 띄어쓰기가 없는 조각 사이에도 공백을 추가하므로 출력 목적에 맞춰 사용한다.

## 4. 하나 찾기와 모두 찾기

| 검색 방식 | 처음 하나 | 일치하는 태그 모두 |
| --- | --- | --- |
| find 방식 | `find(...)` | `find_all(...)` |
| CSS 방식 | `select_one("선택자")` | `select("선택자")` |
| 검색 실패 | `None` | 빈 목록 `[]` |

`select()`의 반환값에는 바로 `.get_text()`를 호출하지 않는다. 반복문으로 태그 하나씩 읽거나, 길이를 확인한 뒤 인덱스로 선택한다. `find("h3").find("a")`는 h3 안의 모든 단계에서 a를 찾고, `h3 > a`는 바로 아래 a만 찾는다. 현재 도서 HTML에서는 같은 링크를 찾지만 일반적으로 두 검색 범위는 다르다.

## 5. 기본 선택자와 속성 선택자

| 선택자 | 뜻 | 저장된 도서 HTML에서 확인한 결과 |
| --- | --- | --- |
| `.price_color` | price_color class를 포함 | 20개 |
| `.instock` | instock class를 포함 | 20개 |
| `.instock.availability` | 같은 요소가 두 class를 모두 포함 | 20개 |
| `#default` | id가 default | body 1개 |
| `a[title]` | title 속성을 가진 a | 20개 |
| `a[title="Soumission"]` | title 전체가 Soumission인 a | 1개 |
| `[class="instock"]` | class 속성 전체가 instock과 일치 | 0개 |

`.instock.availability`는 두 class가 같은 요소에 있어야 한다. `.instock .availability`는 instock 요소 아래의 자손 availability를 찾으므로 의미가 다르다.

`.instock`은 class 목록 중 하나가 일치하면 선택한다. `[class="instock"]`은 속성 문자열 전체가 같아야 하므로 `class="instock availability"`와 일치하지 않는다. 실습의 `.price_color`와 `[class="price_color"]`는 각각 20개지만, 모든 HTML에서 두 표현이 같다는 뜻은 아니다.

부품용 `soup4`에서 속성값의 규칙으로도 검색했다.

| 선택자 | 기준 | 실제 결과 |
| --- | --- | --- |
| `li[data-id="P1002"]` | 전체 일치 | 리어램프 1개 |
| `li[data-id^="P"]` | P로 시작 | 2개 |
| `a[href$=".html"]` | .html로 끝남 | detail/P1001.html, detail/P1002.html |
| `a[href*="example"]` | example을 포함 | 사이드미러 |

## 6. 자손과 자식: 검색 범위를 먼저 정한다

[ex_07_css_selector.ipynb](ex_07_css_selector.ipynb)의 `#catalog`에는 부품 목록 4개, 공지 목록 2개, 그리고 바로 아래 p 3개가 있다. **교안은 바로 아래 p가 문의 1개이고, 현재 작성본은 책임자·담당을 더해 3개**다. 따라서 교안 출력과 개수가 다른 부분은 현재 HTML을 기준으로 해석한다.

| 선택자 | 검색 범위 | 현재 작성본 결과 |
| --- | --- | --- |
| `#catalog li` | 모든 단계의 li | 6개: 부품 4 + 공지 2 |
| `#catalog > li` | 바로 아래 li | 0개: li는 ul 안에 있음 |
| `#catalog p` | 모든 단계의 p | 4개: 공지 + 문의·책임자·담당 |
| `#catalog > p` | 바로 아래 p | 3개: 문의·책임자·담당 |
| `#catalog > ul > li` | 바로 아래 ul의 바로 아래 li | 부품 4개 |
| `#catalog > div li` | 바로 아래 div 안의 모든 li | 공지 2개 |
| `#catalog > ul` | 바로 아래 ul | 1개 |
| `#catalog ul` | 모든 단계의 ul | 2개 |

노트북의 주석도 현재 HTML에 맞춰 정리했다. 직계 p의 실제 출력은 문의·책임자·담당 세 줄이다.

## 7. nth-child와 nth-of-type

현재 catalog의 요소 자식 순서는 `h2 → ul → div → p → p → p`다. 순서 선택자는 **1부터 세며**, 들여쓰기·줄바꿈 텍스트는 요소 순서에 포함하지 않는다.

| 선택자 | 세는 기준 | 결과 |
| --- | --- | --- |
| `ul.part_list > li:nth-child(2)` | 해당 ul의 두 번째 요소 자식이 li | 리어램프 |
| `ul.part_list > li:first-child` | 해당 ul의 첫 요소 자식이 li | 헤드램프 |
| `ul.part_list > li:last-child` | 해당 ul의 마지막 요소 자식이 li | 포그램프 |
| `li:first-child` | 각 부모의 첫 요소 자식이 li | 헤드램프, 12월 재고 조사 |
| `#catalog > p:nth-child(1)` | 전체 형제 중 첫 요소가 p인지 확인 | 없음: 첫 요소는 h2 |
| `#catalog > h2:nth-child(1)` | 전체 형제 중 첫 요소가 h2인지 확인 | 부품 목록 |
| `#catalog > p:nth-of-type(1)` | 같은 태그 p끼리 세어 첫 번째 | 문의 : 자재팀 |

“첫 번째 p”를 찾으려면 `p:nth-of-type(1)`을 쓴다. `p:nth-child(1)`은 “부모의 첫 번째 요소 자식이면서 p인 요소”라는 뜻이다. 부모 범위를 생략한 `li:first-child`는 문서 전체에서 단 하나만 고르는 선택자가 아니다.

## 8. HTML 작성에서 확인한 부분

- [ex_001.html](ex_001.html): 제목·굵은 글씨·줄바꿈·링크·문단을 작성했다. `target="_blank"`는 새 탭이나 창으로 링크를 연다.
- [ex_002.html](ex_002.html): 이전 문서 링크, 파일 이미지와 data URL 이미지, 순서·비순서 목록을 작성했다. 파일 이미지의 Windows 절대경로는 저장소에서도 열 수 있게 같은 폴더의 상대경로로 바꿨다.
- 같은 HTML의 `<p>` 안에 `<ol>`·`<ul>`을 넣은 부분은 유효한 문단 구조가 아니다. 브라우저가 p를 자동으로 닫을 수 있어 작성한 모양과 실제 DOM이 달라질 수 있다. 제목 문단과 목록은 나란히 두거나 div로 묶는 방식으로 복습한다.
- [ex_003.html](ex_003.html): th 3칸과 데이터 2행을 작성했다. 브라우저가 `tbody`를 보완할 수 있으므로 개발자 도구와 BeautifulSoup의 파싱 결과를 구분한다.
- 부록의 링크·이미지 예제는 주소 표기를 설명하는 자료다. `detail/P1001.html`, `img/p1001.jpg` 같은 예시 대상 파일은 제공 폴더에 없어 실제 이동·표시까지 완성된 예제는 아니다.

## 9. 직접 풀어 볼 복습과 답

먼저 `ex_07`의 HTML 생성 셀을 실행하고 출력할 내용을 예상한 뒤 선택자를 작성한다.

| 문제 | 선택자·접근 | 예상 결과 |
| --- | --- | --- |
| 공지 목록만 추출 | `htmlOBJ.select("div.notice li")` | 12월 재고 조사, 신규 부품 등록 |
| 세 번째 부품 | `htmlOBJ.select_one("ul.part_list > li:nth-child(3)").get_text()` | 사이드미러 |
| catalog 바로 아래 ul / 전체 ul 개수 | `len(htmlOBJ.select("#catalog > ul"))` / `len(htmlOBJ.select("#catalog ul"))` | 1 / 2 |
| catalog 바로 아래 p 중 두 번째 | `htmlOBJ.select_one("#catalog > p:nth-of-type(2)").get_text()` | 책임자 : 경영팀 |
| p:nth-child(2)는 왜 선택되지 않는가? | 두 번째 요소 자식은 ul | p 조건과 순서 조건을 동시에 만족하지 않음 |

## 10. 실행과 학습 범위

VS Code에서 `DATA_PY311` 커널을 선택하고 각 노트북을 위에서부터 실행한다. `ex_05`·`ex_07`은 문자열 HTML만 사용한다. `ex_06`은 원래 도서 사이트에 접속하므로 직접 실행 시 네트워크가 필요하다. 요청 실패를 진단할 때는 `timeout`과 `raise_for_status()`를 추가하는 방법을 다음 복습에서 적용할 수 있다.

이번 검증은 `DATA_PY311`에서 코드 셀 **21개**, 결과 확인 **36개**가 통과했다. `ex_06`의 요청은 노트북에 저장된 body HTML 출력으로 대체했다. 저장된 데이터에서 선택자 동작을 다시 확인한 결과이며, 현재 사이트의 응답이나 최신 가격을 확인한 결과는 아니다. [검증 기록](RESULTS_2026-12-24.md)과 [셀별 출력](EXECUTION_2026-12-24.json)을 참고한다.

DAY02 교안 23쪽 이후에는 도서 카드 단위 수집, 평점 class 변환, 숫자 정리, DataFrame, 여러 페이지 함수화·대기·CSV 저장, 부품 3쪽 종합 실습과 이미지 수집이 이어진다. 현재 DAY02 작성본은 **속성·관계·순서 선택자까지**다. 뒤의 교안 내용을 완료한 실습으로 표시하지 않는다. DAY01에서 이미 한 첫 페이지 도서 CSV·부품 find/find_all·네이버 HTML 복습은 [이전 노트](../DAY01/STUDY_NOTES.md)에 연결해 두었다.

## 11. 마지막 복습 · ResultSet 오류와 전체 내용 출력

- 오류: `AttributeError: ResultSet object has no attribute "get_text"`.
- 원인: `select()`·`find_all()`은 태그 여러 개를 담은 목록을 반환한다. 목록 자체에는 `get_text()`를 호출할 수 없다.
- 전체 추출: 반복문으로 태그 하나씩 꺼낸 후 `get_text()`를 호출한다.
- 하나만 추출: `select_one()`·`find()`를 사용하되, 일치하지 않으면 `None`이다.
- `len(tags)`는 개수 확인이고, `print(tag.get_text())`는 내용 확인이다.

```python
## => catalog 아래 모든 li 내용 출력
for tag in htmlOBJ.select("#catalog li"):
    print(tag.get_text(strip=True))
```

실제 출력: 헤드램프 → 리어램프 → 사이드미러 → 포그램프 → 12월 재고 조사 → 신규 부품 등록.

```python
## => 전체 형제의 첫 번째 요소가 p인지 확인: 없음 → 출력 없음
for tag in htmlOBJ.select("#catalog > p:nth-child(1)"):
    print(tag.get_text(strip=True))

## => 전체 형제의 첫 번째 요소가 h2인지 확인: 부품 목록
for tag in htmlOBJ.select("#catalog > h2:nth-child(1)"):
    print(tag.get_text(strip=True))

## => 같은 태그 p끼리 세어 첫 번째: 문의 : 자재팀
for tag in htmlOBJ.select("#catalog > p:nth-of-type(1)"):
    print(tag.get_text(strip=True))
```

`select()`가 모든 일치 결과를 찾아도 선택자가 첫 번째 p만 지정하면 p 하나만 반환한다. 직계 p 세 개를 모두 출력하려면 `htmlOBJ.select("#catalog > p")`를 사용한다. 빈 목록의 반복문은 오류 없이 아무것도 출력하지 않는다.

`IndentationError: expected an indented block after 'for'`는 반복문 다음 실행문이 들여쓰기되지 않았다는 뜻이다. `for` 아래 `print()`를 네 칸 들여쓴다. 노트북은 위에서부터 실행해 `htmlOBJ`를 먼저 생성해야 한다. 이번 정리에서는 HTML 문자열을 바꾸지 않고, 현재 데이터에 맞는 주석과 출력만 갱신했다.
