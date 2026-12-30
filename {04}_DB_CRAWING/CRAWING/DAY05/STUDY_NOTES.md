# DAY05 학습 노트 · Playwright 기초와 페이지 클릭 수집

2026-12-30 · DATA_PY311 · [DAY04 노트](../DAY04/STUDY_NOTES.md)

## 1. 오늘 작성·확인한 내용

- [ex_playwright_basic.py](ex_playwright_basic.py): 브라우저 열기, 요소 대기, 첫·마지막 부품과 가격, 재고·품절 개수, 이름 목록 추출.
- [ex_playwright_click.py](ex_playwright_click.py): 쪽 번호와 개수를 기다린 후 1~3페이지를 클릭하며 36건 누적.
- expect import와 rows 초기화 위치를 확인했다. 현재 파일에는 둘 다 반영되어 있다.
- 더 보기·검색·스크롤·BeautifulSoup 결합 예제와 별도 실습 작성 칸은 남아 있다.

## 2. 제공 자료와 실습 연결

| 자료·쪽 | 내용 | 작성 파일 |
| --- | --- | --- |
| [DAY04 동적 크롤링](../DAY04/MATERIALS/DAY04_동적크롤링.pdf), 56쪽 자료 | requests와 동적 HTML, Network·요청 직접 호출 | DAY04 노트북·연습 서버 |
| [DAY05 브라우저 자동화](MATERIALS/DAY05_브라우저자동화.pdf), 4~18쪽 | 자동화 개념, 실행·sync, locator와 값 추출 | basic |
| DAY05 19~20쪽 | 마지막 부품, 재고·품절 확인 | 별도 실습1; 같은 기능을 basic에 작성 |
| DAY05 22~24쪽 | 클릭 후 대기, 3쪽 수집 | click |
| DAY05 25~33쪽 | 입력·검색, 더 보기·스크롤, 완성 HTML | 미작성 예제·실습2·3 |
| DAY05 35~37쪽 | 종합 실습 | 종합실습 파일 |
| DAY05 39~40쪽 | 수집 방법 선택·이용 조건 | 마무리 정리 |

쪽수는 PDF 페이지 기준이다. 이전 84쪽 통합 교안도 DAY04에 그대로 보관했다. 이번 DAY04 56쪽·DAY05 40쪽 자료와 서로 덮어쓰지 않는다. 제공 자료의 지시는 학습 범위 확인용으로 참고했으며 별도 실행 명령으로 취급하지 않았다. CodeReflector 저작권 표시는 유지한다.

## 3. 실행 방법 · 현재 사용한 CMD 기준

먼저 별도 터미널에서 연습 서버를 실행한다.

```cmd
conda activate DATA_PY311
cd /d "C:\Users\KDS18\Desktop\KDT_19SL\{04}_DB_CRAWING\CRAWING\DAY05"
python practice_server.py
```

서버 터미널을 켜 둔 채 다른 터미널에서 같은 환경·폴더로 이동해 실행한다.

```cmd
python ex_playwright_basic.py
python ex_playwright_click.py
```

CMD의 경로에는 큰따옴표를 쓴다. PowerShell에서 사용하는 작은따옴표 경로를 CMD에 그대로 넣으면 오류가 날 수 있다. 폴더 이름은 {04}_DB_CRAWING이며 {04}와 _ 사이에 역슬래시를 넣지 않는다.

현재 확인한 Playwright는 1.66.1이다. 수업의 sync API는 .py 파일을 터미널에서 실행하는 방식으로 진행한다. Jupyter는 이미 이벤트 루프를 사용하는 환경이라 sync API 실행 시 충돌할 수 있다.

## 4. 브라우저 준비와 종료

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=2000)
    page = browser.new_page()
    page.goto("http://localhost:8000/js")
    # 이 위치에서 요소 찾기와 데이터 추출
    browser.close()
```

- sync_playwright: 자동화 기능 시작.
- launch: 브라우저 실행. headless=False는 창을 보이게 한다.
- slow_mo=2000: 브라우저 동작을 천천히 관찰하도록 지연을 준다. 데이터 로딩 완료를 보장하는 대기 조건은 아니다.
- new_page: 탭 생성.
- goto: 주소 이동.
- browser.close: 브라우저 종료. with 블록이 끝나면 Playwright도 정리한다.

## 5. locator와 값 꺼내기

```python
cards = page.locator("div.part_card")
cards.first.wait_for()
```

locator는 선택자에 해당하는 요소를 가리킨다. requests·BeautifulSoup과 달리 실제 브라우저가 JavaScript를 실행한 뒤의 DOM을 대상으로 한다. /js는 requests로 받은 카드가 0건이지만 브라우저에서 로딩 후 12건이 된다.

| 표현 | 역할 |
| --- | --- |
| cards.count() | 현재 일치하는 개수 |
| cards.first / cards.last | 첫·마지막 요소 |
| card.locator("h3.name").inner_text() | 요소 안의 이름 글자 |
| card.get_attribute("data-id") | 속성값 |
| page.locator("h3.name").all_inner_texts() | 이름 글자 전체 목록 |
| page.locator("p.stock").all_inner_texts() | 재고 문구 전체 목록 |

stocks.count("품절")은 문자열 목록에서 품절과 정확히 같은 항목 수다. 작성된 기본 예제는 12건 중 품절 2건을 확인했다. .all()로 목록을 읽기 전에는 원하는 요소가 로딩되었는지 먼저 기다린다.

## 6. 클릭 뒤에는 바뀐 상태를 기다린다

```python
expect(page.locator("#page_no")).to_have_text(str(n))
expect(page.locator("div.part_card")).to_have_count(12)
```

expect를 사용하려면 from playwright.sync_api import sync_playwright, expect로 불러온다. 쪽마다 부품 수가 12개로 같으므로 개수만 확인하면 이전 쪽을 읽을 수 있다. 먼저 쪽 번호가 목표 번호인지 확인하고 카드 개수도 확인한다.

```python
if n < 3:
    page.locator("#next").click()
```

마지막 3쪽에서는 다음 버튼을 누르지 않는다. /click은 주소가 바뀌지 않고 페이지 내부 목록과 번호만 바뀌는 연습용 페이지다.

## 7. rows 초기화 위치

```python
rows = []
for n in range(1, 4):
    # 쪽 이동·대기 후 현재 쪽의 부품을 rows에 추가
    pass
```

rows는 페이지 반복문보다 바깥에서 한 번 만든다. with 블록 안이어도 for보다 바깥이면 된다. 페이지 반복문 안에 rows = []를 쓰면 새 쪽마다 초기화되어 마지막 쪽의 12건만 남는다. 부품 반복문 안에 쓰면 상품마다 초기화된다. 빈 목록을 만드는 문법은 rows = []이며 rows[]가 아니다.

현재 click의 각 행은 **[쪽 번호, 부품 번호, 이름]**이다. 가격은 아직 저장 항목에 포함하지 않았다. 누적 출력은 12 → 24 → 36이며, 최종 결과는 고유 부품 번호 36개다. 현재 코드는 메모리 목록과 화면 출력까지 작성되어 있고 별도 CSV 저장 기능은 없다.

## 8. 확인 결과

| 작성본 | 실제 확인 결과 |
| --- | --- |
| basic | 부품 12건, 품절 2건, 첫 LED 헤드램프 모듈, 마지막 라이트 스위치 |
| click | 쪽별 12건, 누적 12·24·36, 중복 번호 0건 |
| click 첫 행 | [1, P1001, LED 헤드램프 모듈] |
| click 마지막 행 | [3, P1036, 클러치 페달] |

Python 파일 11개의 구문을 확인하고 두 작성본은 실제 Chromium으로 실행했다. 검증 시에만 headless=True·slow_mo=0과 임시 로컬 포트를 사용했다. 원본의 headless=False·slow_mo=2000·localhost:8000 설정은 변경하지 않았다. 기존 서버를 종료하거나 외부 사이트에 접속하지 않았다.

## 9. 남은 작성 칸

| 파일 | 상태 |
| --- | --- |
| ex_playwright_실습1.py | 마지막 부품·가격, 재고·품절 2문제의 작성 칸은 비어 있음. 해당 기능은 basic에 이미 구현 |
| ex_playwright_실습2.py | 다음 쪽·이전 쪽·스위치 검색 3문제 미작성 |
| ex_playwright_실습3.py | 더 보기 한 번·끝까지 스크롤 2문제 미작성 |
| ex_playwright_종합실습.py | 램프 검색 후 가격 상위 3건 미작성 |
| ex_playwright_search.py | 검색·입력 기본 예제 주석 칸 |
| ex_playwright_more.py | 더 보기 기본 예제 주석 칸 |
| ex_playwright_scroll.py | 스크롤 기본 예제 주석 칸 |
| ex_playwright_bs4.py | 완성 HTML 분석·CSV 저장 기본 예제 주석 칸 |

별도 실습 파일의 빈칸을 대신 채우지는 않았다. 파일 미작성과 학습 기능 미구현은 구분한다. 상세 검증은 [실행 기록](EXECUTION_2026-12-30.json), 범위와 제한은 [검증 결과](RESULTS_2026-12-30.md)를 참고한다.
