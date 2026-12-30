## ------------------------------------------------------------
## DAY05 · 03 종합 실습 2번
## 실행 : python ex_playwright_종합실습.py   ( 먼저 python practice_server.py 실행 )
## ------------------------------------------------------------
## => 종합 실습 2 : 표시한 자리에 코드를 작성
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("http://localhost:8000/search")

    ## => "램프" 검색, 결과가 나타난 뒤에 완성된 HTML 받기


    browser.close()

## => BeautifulSoup 으로 분석해 가격이 높은 3건의 이름과 가격 출력
