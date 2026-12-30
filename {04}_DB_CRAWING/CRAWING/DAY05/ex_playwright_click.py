## ------------------------------------------------------------
## DAY05 · 02 이벤트 처리 : 주소가 바뀌지 않는 다음 쪽 버튼 클릭
## 실행 : python ex_playwright_click.py   ( 먼저 python practice_server.py 실행 )
## ------------------------------------------------------------
## => Playwright 와 대기 명령 expect 불러오기
from importlib.metadata import version
import playwright
from playwright.sync_api import sync_playwright, expect
print(f'playwright v.{version("playwright")}')

with sync_playwright() as p:
    ## => [1] 크롬 계열 브라우저 열기 및 원하는 웹 페이지 로딩, headless=False : 브라우저 창을 화면에 표시
    ## => slow_mo : ms 단위 딜레이
    browser = p.chromium.launch(headless=False, slow_mo = 2000)
    ## => 새 탭 열기
    page = browser.new_page()
    ## => 주소로 이동 (click가 목록을 채우는 페이지)
    page.goto("http://localhost:8000/click")
    
    ## => 페이지 제목
    print("웹 페이지 제목=>", page.title())

    ## => [2] 클릭 결과가 화면에 로딩 될 때까지 대기 후 데이터 추출
    ## => 3페이지 부품 모두 저장
    rows = []
    for n in range(1, 4):
        # 페이지 별 부품 수 저장
        # => 쪽 번호가 n 이 될 때까지 대기
        expect(page.locator("#page_no")).to_have_text(str(n))
        # => 부품 12건이 나타날 때까지 대기
        expect(page.locator("div.part_card")).to_have_count(12)
        # => 현재 쪽의 부품을 하나씩 수집
        for card in page.locator("div.part_card").all():
            rows.append([n,
                card.get_attribute("data-id"),
                card.locator("h3.name").inner_text()])
        print(n, "쪽까지 누적:", len(rows), "건")
        # => 마지막 쪽이 아니면 다음 쪽 버튼 클릭
        if n < 3:
            page.locator("#next").click()                   
        ## => 1 ~ 3쪽

        ## => 쪽 번호 표시가 n 이 될 때까지 대기 (내용이 바뀐 것을 확인)

        ## => 부품 12건이 화면에 나타날 때까지 대기

        ## => 현재 쪽의 부품 상자를 하나씩 꺼내 값 수집

        ## => 쪽별 누적 건수와 현재 주소 출력

        ## => 마지막 쪽이 아니면 다음 쪽 버튼 클릭

    # => 수집된 부품 정보 출력
    for r in rows: print(r)

    ## => [3] 브라우저 닫기
    browser.close()




