## ------------------------------------------------------------
## DAY04 · 05 실습 : 클릭과 입력
## 실행 : python ex_playwright_실습2.py   ( 먼저 python practice_server.py 실행 )
## ------------------------------------------------------------
## => 실습 : 클릭과 입력 : 표시한 자리에 코드를 작성
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    ## => 1번 : /click 에서 다음 쪽 버튼을 한 번 눌러 2쪽의 첫 번째 부품 이름 출력
    page.goto("http://localhost:8000/click")


    ## => 2번 : 3쪽까지 간 뒤 이전 쪽 버튼을 눌러 쪽 번호 표시 출력


    ## => 3번 : /search 에서 "스위치" 검색, 결과 건수 문구와 이름 목록 출력
    page.goto("http://localhost:8000/search")


    browser.close()
