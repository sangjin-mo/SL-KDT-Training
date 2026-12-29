## ------------------------------------------------------------
## DAY04 · 05 실습 : 더 보기와 스크롤
## 실행 : python ex_playwright_실습3.py   ( 먼저 python practice_server.py 실행 )
## ------------------------------------------------------------
## => 실습 : 더 보기와 스크롤 : 표시한 자리에 코드를 작성
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    ## => 1번 : /more 에서 더 보기를 한 번만 눌렀을 때의 부품 수
    page.goto("http://localhost:8000/more")


    ## => 2번 : /scroll 을 끝까지 불러온 뒤 재고 문구의 전체 개수와 "품절" 의 개수
    page.goto("http://localhost:8000/scroll")


    browser.close()
