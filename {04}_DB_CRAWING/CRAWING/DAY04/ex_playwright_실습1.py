## ------------------------------------------------------------
## DAY04 · 04 실습 : Playwright 기초
## 실행 : python ex_playwright_실습1.py   ( 먼저 python practice_server.py 실행 )
## ------------------------------------------------------------
## => 실습 : Playwright 기초 : 표시한 자리에 코드를 작성
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("http://localhost:8000/js")

    cards = page.locator("div.part_card")
    cards.first.wait_for()

    ## => 1번 : 마지막 부품의 이름과 가격


    ## => 2번 : 재고 문구의 전체 개수와 "품절" 의 개수


    browser.close()
