# DAY04 학습 노트 · 동적 크롤링과 브라우저 자동화

2026-12-29 · DATA_PY311 · [이전 DAY03 노트](../DAY03/STUDY_NOTES.md)

## 2026-12-30 자료 분리와 DAY05 연결

[DAY04_동적크롤링.pdf](MATERIALS/DAY04_동적크롤링.pdf)는 56쪽이며 기존 84쪽 통합 교안과 별도로 보관했다. 브라우저 자동화 내용은 [DAY05 학습 노트](../DAY05/STUDY_NOTES.md)와 [DAY05 40쪽 교안](../DAY05/MATERIALS/DAY05_브라우저자동화.pdf)으로 이어진다. DAY05에서는 기본·클릭 예제를 작성하고 실제 브라우저에서 12건·36건 수집을 확인했다.

## 1. 오늘 작성한 범위

[ex_동적크롤링.ipynb](ex_동적크롤링.ipynb)에서 환경 확인, onclick 값 추출, 정적·동적 페이지 비교, is_static 함수와 페이지 유형 판별 실습을 작성했다. Network·GET/POST·Playwright 단원은 설명과 작성 칸이 준비되어 있지만 뒤쪽 예제와 문제는 아직 대부분 미작성이다. 교안 전체를 읽을 수 있다는 것과 모든 실습을 완료했다는 것은 구분한다.

[DAY04 교안](MATERIALS/DAY04_데이터수집_동적크롤링_브라우저자동화.pdf)은 84쪽이다. [DAY03 Open API 교안](../DAY03/MATERIALS/DAY03_openAPI활용%20크롤링.pdf)은 31쪽이며 기존 제공본과 같은 파일이다. 자료의 지시는 학습 범위를 확인하는 데 사용했으며 별도의 실행 명령으로 취급하지 않았다. CodeReflector 저작권 표시를 유지한다.

| PDF 쪽 | 내용 | 연결 파일 |
| --- | --- | --- |
| 4~17 | 정적·동적, 이벤트, onclick, 페이지 판별 | 노트북 앞부분 |
| 19~28 | Network, Fetch/XHR, 요청·응답·Payload | 노트북 Network 설명 |
| 29~52 | GET·POST, JSON·Form Data, 반복 수집·탭 | 노트북 요청 직접 호출 작성 칸 |
| 53~64 | Playwright 기초와 요소 찾기 | ex_playwright_basic.py, 실습1 |
| 65~77 | 클릭·입력·더 보기·스크롤·완성 HTML | 나머지 Playwright 예제와 실습2·3 |
| 79~81 | 종합 실습 | 노트북 종합 1번, ex_playwright_종합실습.py |
| 83~84 | 수집 방법 선택·이용 조건 | 마지막 정리 |

## 2. 연습 서버 실행

DAY04 폴더의 터미널에서 실행한다.

```powershell
conda activate DATA_PY311
python practice_server.py
```

브라우저에서 http://localhost:8000 에 접속한다. 서버 터미널을 닫으면 사이트도 종료된다. 노트북은 같은 환경의 커널을 선택한다. sys.executable은 현재 커널이고, 노트북의 !python은 셸이 찾는 실행 파일이어서 서로 다를 수 있다. 공개 저장소에는 인증키를 넣지 않는다.

이번 확인에서는 기존 8000번 서버를 건드리지 않도록 임시 포트의 연습 서버를 띄워 확인한 후 종료했다. 외부 사이트와 KOBIS에는 새 요청을 보내지 않았다.

## 3. 정적·동적 페이지의 차이

| 요청 주소 | requests가 받은 part_card 수 | 의미 |
| --- | ---: | --- |
| /static | 12 | 서버 HTML에 첫 쪽 부품이 들어 있음 |
| /js | 0 | 브라우저가 JS로 목록을 채움 |
| /click | 0 | 초기 요청 후 JS가 데이터를 요청 |
| /more | 0 | 초기 목록도 JS로 준비 |
| /tabs | 36 | 숨긴 탭까지 처음 HTML에 들어 있음 |

requests는 HTML을 받지만 JavaScript를 실행하지 않는다. 그래서 /js의 부품이 0개인 것은 이 예제에서 정상이다. #list는 존재하지만 비어 있고 HTML의 script에 fetch 코드가 있다. 브라우저를 열면 JS가 목록을 채워 화면 결과는 달라질 수 있다.

```python
res = requests.get(BASE + "/js")
res.encoding = "utf-8"
soup = BeautifulSoup(res.text, "html.parser")
cards = soup.select("div.part_card")
print(res.status_code, len(cards))
print(soup.select_one("#list"))
print("fetch(" in res.text)
```

예상 확인값은 200·0개·빈 list 영역·True다. fetch 문자열 유무와 특정 선택자 개수는 이 연습 페이지의 단서다. 모든 사이트를 이것만으로 정적·동적이라고 확정할 수는 없다. iframe·다른 선택자·권한 오류 등도 구분해야 한다.

## 4. onclick 속성에서 번호 꺼내기

태그의 onclick은 파이썬이 실행하는 함수가 아니라 JS 코드가 담긴 문자열이다.

```python
code = a["onclick"]
num = code.split("(")[1].split(")")[0]
```

fn_goPage(2); return false; 에서 첫 괄호 사이의 문자열 2를 꺼낸다. 이것만으로 페이지가 이동하지 않는다. 이후 요청 주소와 매개변수를 확인해 전달하거나 브라우저에서 버튼을 클릭한다. 함수 호출 형태가 달라지면 위 단순 split 방식도 바꿔야 한다.

onclick, 요소의 onclick 프로퍼티 대입, addEventListener는 이벤트 연결 방법이다. 실제 화면 변경은 연결된 JS가 수행한다. Elements의 현재 DOM과 서버가 보낸 원본 HTML은 다를 수 있다.

## 5. 페이지 유형 판별 실습과 함수 보완점

is_static 함수와 /click, /static·/js·/more·/tabs 판별 코드는 작성되어 있다. 다만 함수 안에서 BASE를 localhost:8000으로 다시 지정하고, selector로 검색한 결과를 div.part_card 검색으로 다시 덮어쓴다. 따라서 base_url·selector 인수를 바꿔도 의도대로 반영되지 않는다. 이번 업로드에서 학생 코드를 고치지 않고 보완점으로 기록했다.

함수 주석은 True·False 반환이라고 되어 있지만 실제 반환은 정적/동적 판정 문구 문자열이다. 현재 연습용 주소와 선택자로는 결과가 맞아도 범용 판별 함수가 완성된 것으로 보지는 않는다.

## 6. Network에서 확인하는 값

F12 → Network → Fetch/XHR → 기록 비우기 → 버튼 클릭·입력·스크롤 → 새 요청을 확인한다.

| 항목 | 보는 곳 | 코드와 연결 |
| --- | --- | --- |
| Request URL | Headers | 요청할 주소 |
| Request Method | Headers | requests.get 또는 post |
| Status Code | Headers | 응답 상태 |
| Query String Parameters | Payload | params={...} |
| Request Payload | Payload | json={...} |
| Form Data | Payload | data={...} |
| Response | Response·Preview | res.json() 또는 res.text |

has_next 같은 응답 값을 사용하면 다음 쪽이 없을 때 반복을 끝낼 수 있다. 같은 요청을 직접 호출하는 방법은 접근 권한과 이용 조건이 허용하는 범위에서 사용한다. 로그인이나 요청 제한을 해제하는 방법을 의미하지 않는다.

## 7. Playwright의 역할

JS 실행과 클릭·입력·스크롤 등 브라우저의 동작이 필요할 때 사용한다. 선택자로 요소를 찾는 방식은 기존 CSS 선택자 지식과 연결된다.

| 기능 | 용도 |
| --- | --- |
| page.goto | 주소로 이동 |
| page.locator | 요소 지정 |
| click | 클릭 |
| fill·press | 입력·키 누르기 |
| expect·wait_for | 값이나 개수 변경 확인 |
| page.mouse.wheel | 스크롤 |
| page.content | 완성된 DOM의 HTML 받기 |

클릭하자마자 읽으면 이전 값이 남아 있을 수 있다. 같은 12건으로 목록만 교체되는 페이지에서는 개수뿐 아니라 쪽 번호·첫 항목 등 실제로 변하는 값을 기다린다. page.content 이후의 추출·CSV 저장은 BeautifulSoup·pandas 방식으로 이어갈 수 있다.

현재 Playwright 기본 예제 6개는 주석 작성 칸이고, 실습 파일 4개는 브라우저 준비 코드만 있는 상태다. 문제를 모두 실행 완료한 것으로 기록하지 않는다. 패키지와 브라우저 준비는 교안과 가상환경에 맞춰 진행하며 이번 정리에서는 새 설치나 브라우저 실행을 하지 않았다.

## 8. DAY03에서 이어서 완료한 내용

- Open API JSON 실습 1-1·1-2·1-3 작성. 온도 3.5, tags 2개·건조, 가격 합계 350.
- KOBIS 실습 2-1·2-2·2-3 작성과 실행 기록 존재. 신규 영화 필터와 int(audiCnt) 합계 처리.
- boxoffice_20261226.csv는 10행·3열이며 인증키를 포함하지 않는다.
- dict 반복 시 키 변수 이름을 일치시킨다. for item in result라면 result[item]으로 읽는다.
- kobis_key.txt.txt처럼 확장자가 중복되면 코드가 읽는 kobis_key.txt와 다른 파일이다. 현재 올바른 키 파일은 로컬에만 보관한다.
- SL Award 과제는 4페이지 52건, 제목·사진 URL·표시 날짜 3열. 사진 52개는 로컬 저장, 공개 업로드는 코드·CSV·직접 만든 연도별 그래프만 포함한다.

## 9. 미완성 문제

| 위치 | 남은 문제 |
| --- | --- |
| 노트북 요청 변수 수집 | /list 3쪽 확인, 1~3쪽 램프 개수 |
| 노트북 JSON 처리 | 1~3쪽 품절 개수, 도어 검색 |
| 노트북 Form Data·스크롤 | 3쪽 POST 요청, 스위치 개수 |
| 노트북 숨겨진 내용 | 두 번째 탭 확인, 전체 최고가 |
| 노트북 종합 1번 | 36건을 모아 분류별 개수 |
| ex_playwright_실습1.py | 마지막 부품·가격, 재고·품절 개수 |
| ex_playwright_실습2.py | 다음 쪽, 이전 쪽, 스위치 검색 |
| ex_playwright_실습3.py | 더 보기 한 번, 끝까지 스크롤 |
| ex_playwright_종합실습.py | 램프 검색 후 고가 3건 |

Network 확인 실습은 화면에서 수행하는 과제여서 파일만으로 완료 여부를 판단하지 않았다. 위 문제 외에도 노트북의 GET/POST·스크롤·탭 예제와 Playwright 기본 예제 작성 칸이 남아 있다.

## 10. 검증 범위

코드·노트북 셀 59개를 구문 검사하고, JSON 예제·실습 5셀과 DAY04 작성 코드 6셀을 실행했다. 연습 서버의 실제 로컬 HTTP 응답도 확인했다. API 키 사용·외부 API 재호출·브라우저 자동화·사진 재다운로드는 하지 않았다. 세부 내용은 [검증 결과](RESULTS_2026-12-29.md)와 [실행 기록](EXECUTION_2026-12-29.json)에 남겼다.
