## ------------------------------------------------------------
## DAY05 · 01 Playwright 기초 : 브라우저 열기, 요소 찾기, 값 꺼내기
## 실행 : python ex_playwright_basic.py   ( 먼저 python practice_server.py 실행 )
## ------------------------------------------------------------
## => Playwright 불러오기
from importlib.metadata import version
import playwright
print(f'playwright v.{version("playwright")}')

from playwright.sync_api import sync_playwright
## => Playwright 시작 (with 블록이 끝나면 자동으로 정리)
with sync_playwright() as p:
    ## => [1] 크롬 계열 브라우저 열기 및 원하는 웹 페이지 로딩, headless=False : 브라우저 창을 화면에 표시
    ## => slow_mo : ms 단위 딜레이
    browser = p.chromium.launch(headless=False, slow_mo = 2000)
    ## => 새 탭 열기
    page = browser.new_page()
    ## => 주소로 이동 (JS가 목록을 채우는 페이지)
    page.goto("http://localhost:8000/js")
    
    ## => 페이지 제목
    print("웹 페이지 제목=>", page.title())

    ## => [2] 페이지 내부 요소/태크에서 원하는 데이터 추출
    # => 선택자에 해당하는 요소
    cards = page.locator("div.part_card")
    # => 첫 요소가 나타날 때까지 대기
    cards.first.wait_for()
    print(cards.count())
    # => 첫 번째 부품의 이름 · 가격 · 속성
    first = cards.first
    print(first.locator("h3.name").inner_text())
    print(first.locator("p.price").inner_text())
    print(first.get_attribute("data-id"))

    # => 마지막 부품 이름.가격
    last = cards.last
    print(last.locator("h3.name").inner_text())
    print(last.locator("p.price").inner_text())
    
    # 전체 개수와 품절 개수
    stocks = page.locator("p.stock").all_inner_texts()
    print(len(stocks), stocks.count("품절"))

    # => 모든 이름을 list 로
    names = page.locator("h3.name").all_inner_texts()
    print("모든 부품 이름 : ", names)
    print(names[:2])

    ## => [3] 브라우저 닫기
    browser.close()
