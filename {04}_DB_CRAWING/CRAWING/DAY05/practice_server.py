# ==================================================
# 동적 페이지 크롤링 연습용 서버 (파이썬 표준 라이브러리만 사용)
# 실행 : python practice_server.py
# 접속 : http://localhost:8000
# 종료 : 터미널에서 Ctrl + C
# ==================================================
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

PORT = 8000
PER_PAGE = 12

# => 연습용 부품 데이터 36건 (가상의 데이터)
NAMES = [
    ("LED 헤드램프 모듈", "램프"), ("리어 콤비네이션 램프", "램프"), ("전동 사이드미러", "미러"),
    ("포그램프", "램프"), ("하이마운트 스톱램프", "램프"), ("도어 핸들 모듈", "도어"),
    ("룸 미러", "미러"), ("주간 주행등", "램프"), ("변속 레버", "변속"),
    ("전자식 변속 다이얼", "변속"), ("파워 윈도 스위치", "스위치"), ("라이트 스위치", "스위치"),
    ("턴 시그널 램프", "램프"), ("번호판 램프", "램프"), ("사이드 리피터", "램프"),
    ("아웃사이드 핸들", "도어"), ("도어 래치", "도어"), ("트렁크 래치", "도어"),
    ("와이드 룸 미러", "미러"), ("카메라 모니터 시스템", "미러"), ("변속 케이블", "변속"),
    ("파킹 브레이크 레버", "변속"), ("페달 모듈", "페달"), ("가속 페달", "페달"),
    ("브레이크 페달", "페달"), ("멀티펑션 스위치", "스위치"), ("시트 열선 스위치", "스위치"),
    ("비상등 스위치", "스위치"), ("매트릭스 헤드램프", "램프"), ("웰컴 라이트", "램프"),
    ("실내 무드 램프", "램프"), ("후진등", "램프"), ("도어 체커", "도어"),
    ("후드 래치", "도어"), ("전동 접이 미러", "미러"), ("클러치 페달", "페달"),
]
PARTS = []
for i, (name, cat) in enumerate(NAMES):
    PARTS.append({
        "id": "P%04d" % (1001 + i),
        "name": name,
        "category": cat,
        "price": 18000 + (i * 7919) % 240000 // 1000 * 1000,
        "stock": "품절" if i % 7 == 3 else "재고 있음",
    })
TOTAL_PAGES = (len(PARTS) + PER_PAGE - 1) // PER_PAGE


## ------------------------------------------------------------------------------------
## 함수기능 : 지정한 쪽에 해당하는 부품 12건을 꺼냄
## 함수이름 : page_items
## 매개변수 : page ( int, 쪽 번호 )
## 함수결과 : list ( 부품 dict 목록 )
## ------------------------------------------------------------------------------------
def page_items(page):
    start = (page - 1) * PER_PAGE
    return PARTS[start:start + PER_PAGE]


## ------------------------------------------------------------------------------------
## 함수기능 : 부품 한 건을 카드 HTML 로 만듦
## 함수이름 : card
## 매개변수 : p ( dict, 부품 정보 )
## 함수결과 : str ( div.part_card HTML )
## ------------------------------------------------------------------------------------
def card(p):
    return ('<div class="part_card" data-id="%s"><h3 class="name">%s</h3>'
            '<p class="category">%s</p><p class="price">%s원</p><p class="stock">%s</p></div>'
            % (p["id"], p["name"], p["category"], format(p["price"], ","), p["stock"]))


CSS = """
body{font-family:'Malgun Gothic',sans-serif;margin:24px;background:#f3f6fb;color:#1e293b}
h1{font-size:22px} a{color:#2f4b7c}
#list,.tab_panel{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.rows #list{grid-template-columns:1fr}
.part_card{background:#fff;border-radius:8px;padding:12px 16px;box-shadow:0 1px 4px rgba(0,0,0,.12)}
.part_card h3{margin:0 0 6px;font-size:16px}.part_card p{margin:2px 0;font-size:14px}
.price{font-weight:bold}.pager{margin:16px 0}
button{font-size:15px;padding:6px 14px;margin-right:6px} input{font-size:15px;padding:6px}
.rows .part_card{min-height:70px}
"""
JS_RENDER = """
function card(p){return '<div class="part_card" data-id="'+p.id+'"><h3 class="name">'+p.name+'</h3>'
 +'<p class="category">'+p.category+'</p><p class="price">'+p.price.toLocaleString()+'원</p>'
 +'<p class="stock">'+p.stock+'</p></div>';}
"""


## ------------------------------------------------------------------------------------
## 함수기능 : 제목, 본문, 스크립트를 넣어 완성된 HTML 문서를 만듦
## 함수이름 : html
## 매개변수 : title ( str, 제목 ),  body ( str, 본문 ),  script ( str, JS 코드 ),  cls ( str, 목록 영역의 class )
## 함수결과 : str ( HTML 문서 )
## ------------------------------------------------------------------------------------
def html(title, body, script="", cls=""):
    return ("<!DOCTYPE html><html lang='ko'><head><meta charset='utf-8'><title>%s</title>"
            "<style>%s</style></head><body class='%s'><h1>%s</h1><p><a href='/'>처음으로</a></p>%s"
            "<script>%s%s</script></body></html>" % (title, CSS, cls, title, body, JS_RENDER, script))


## ------------------------------------------------------------------------------------
## 함수기능 : 첫 화면의 HTML 을 만듦
## 함수이름 : page_index
## 매개변수 : 없음
## 함수결과 : str ( HTML )
## ------------------------------------------------------------------------------------
def page_index():
    links = [("/static", "정적 페이지", "서버가 완성한 HTML"),
             ("/js", "JS 렌더링", "페이지를 연 뒤 JS가 목록을 채움"),
             ("/list", "쪽 번호 (요청 변수)", "주소창은 그대로, pageIndex 로 쪽 이동"),
             ("/click", "쪽 번호 (클릭)", "버튼을 누르면 JS가 JSON을 받아 목록 교체"),
             ("/more", "더 보기", "버튼을 누르면 POST 요청으로 다음 쪽 추가"),
             ("/scroll", "스크롤", "아래로 내리면 다음 쪽 추가"),
             ("/tabs", "탭", "모든 쪽이 HTML에 있고 보이는 부분만 바뀜"),
             ("/search", "검색", "검색어를 입력하면 결과 표시")]
    body = "<ul>" + "".join("<li><a href='%s'>%s</a> : %s</li>" % x for x in links) + "</ul>"
    return html("동적 페이지 크롤링 연습용 사이트", body)


## ------------------------------------------------------------------------------------
## 함수기능 : 정적 페이지 ( /static ) 화면의 HTML 을 만듦
## 함수이름 : page_static
## 매개변수 : 없음
## 함수결과 : str ( HTML )
## ------------------------------------------------------------------------------------
def page_static():
    body = "<div id='list'>" + "".join(card(p) for p in page_items(1)) + "</div>"
    return html("부품 목록 (정적 페이지)", body)


## ------------------------------------------------------------------------------------
## 함수기능 : JS 렌더링 ( /js ) 화면의 HTML 을 만듦
## 함수이름 : page_js
## 매개변수 : 없음
## 함수결과 : str ( HTML )
## ------------------------------------------------------------------------------------
def page_js():
    body = "<p id='status'>불러오는 중…</p><div id='list'></div>"
    script = """
fetch('/api/parts?page=1').then(r=>r.json()).then(d=>{
  document.getElementById('list').innerHTML=d.items.map(card).join('');
  document.getElementById('status').textContent='부품 '+d.items.length+'건';});
"""
    return html("부품 목록 (JS 렌더링)", body, script)


## ------------------------------------------------------------------------------------
## 함수기능 : 쪽 번호를 요청 변수로 받는 목록 ( /list ) 화면의 HTML 을 만듦
## 함수이름 : page_list
## 매개변수 : page ( int, 쪽 번호 )
## 함수결과 : str ( HTML )
## ------------------------------------------------------------------------------------
def page_list(page):
    nums = "".join("<a href='#pageLink' title='%d페이지' onclick='go(%d);return false;'>%s</a> "
                   % (n, n, ("<b>%d</b>" % n) if n == page else str(n)) for n in range(1, TOTAL_PAGES + 1))
    body = ("<p>현재 <span id='page_no'>%d</span> / %d 쪽</p><div id='list'>%s</div>"
            "<div class='pager'>%s</div>"
            "<form id='listForm' method='post' action='/list'>"
            "<input type='hidden' name='pageIndex' id='pageIndex' value='%d'></form>"
            % (page, TOTAL_PAGES, "".join(card(p) for p in page_items(page)), nums, page))
    script = "function go(n){document.getElementById('pageIndex').value=n;document.getElementById('listForm').submit();}"
    return html("부품 목록 (쪽 번호 : 요청 변수)", body, script)


## ------------------------------------------------------------------------------------
## 함수기능 : 쪽 번호 클릭 ( /click ) 화면의 HTML 을 만듦
## 함수이름 : page_click
## 매개변수 : 없음
## 함수결과 : str ( HTML )
## ------------------------------------------------------------------------------------
def page_click():
    body = ("<p>현재 <span id='page_no'>1</span> / %d 쪽</p><div id='list'></div>"
            "<div class='pager'><button id='prev'>&lt;</button><button id='next'>&gt;</button></div>" % TOTAL_PAGES)
    script = """
let cur=1, last=%d;
function load(n){fetch('/api/parts?page='+n).then(r=>r.json()).then(d=>{
  cur=d.page; document.getElementById('list').innerHTML=d.items.map(card).join('');
  document.getElementById('page_no').textContent=cur;
  document.getElementById('prev').disabled=(cur<=1);
  document.getElementById('next').disabled=!d.has_next;});}
document.getElementById('prev').onclick=()=>{if(cur>1)load(cur-1);};
document.getElementById('next').onclick=()=>{if(cur<last)load(cur+1);};
load(1);
""" % TOTAL_PAGES
    return html("부품 목록 (쪽 번호 : 클릭)", body, script)


## ------------------------------------------------------------------------------------
## 함수기능 : 더 보기 ( /more ) 화면의 HTML 을 만듦
## 함수이름 : page_more
## 매개변수 : 없음
## 함수결과 : str ( HTML )
## ------------------------------------------------------------------------------------
def page_more():
    body = ("<p>부품 <span id='count'>0</span>건</p><div id='list'></div>"
            "<div class='pager'><button id='more'>더 보기</button></div>")
    script = """
let cur=0;
function load(){fetch('/api/more',{method:'POST',headers:{'Content-Type':'application/json'},
  body:JSON.stringify({page:cur+1})}).then(r=>r.json()).then(d=>{
  cur=d.page; document.getElementById('list').insertAdjacentHTML('beforeend',d.items.map(card).join(''));
  document.getElementById('count').textContent=document.querySelectorAll('.part_card').length;
  if(!d.has_next)document.getElementById('more').style.display='none';});}
document.getElementById('more').onclick=load; load();
"""
    return html("부품 목록 (더 보기)", body, script)


## ------------------------------------------------------------------------------------
## 함수기능 : 스크롤 ( /scroll ) 화면의 HTML 을 만듦
## 함수이름 : page_scroll
## 매개변수 : 없음
## 함수결과 : str ( HTML )
## ------------------------------------------------------------------------------------
def page_scroll():
    body = "<p>부품 <span id='count'>0</span>건</p><div id='list'></div><p id='end' style='display:none'>마지막입니다</p>"
    script = """
let cur=0, busy=false, done=false;
function load(){if(busy||done)return; busy=true;
  fetch('/api/parts?page='+(cur+1)).then(r=>r.json()).then(d=>{
  cur=d.page; document.getElementById('list').insertAdjacentHTML('beforeend',d.items.map(card).join(''));
  document.getElementById('count').textContent=document.querySelectorAll('.part_card').length;
  if(!d.has_next){done=true;document.getElementById('end').style.display='block';} busy=false;});}
window.addEventListener('scroll',()=>{
  if(window.innerHeight+window.scrollY>=document.body.offsetHeight-50)load();});
load();
"""
    return html("부품 목록 (스크롤)", body, script, cls="rows")


## ------------------------------------------------------------------------------------
## 함수기능 : 탭 ( /tabs ) 화면의 HTML 을 만듦
## 함수이름 : page_tabs
## 매개변수 : 없음
## 함수결과 : str ( HTML )
## ------------------------------------------------------------------------------------
def page_tabs():
    btns = "".join("<button class='tab_btn' data-tab='%d'>%d쪽</button>" % (n, n) for n in range(1, TOTAL_PAGES + 1))
    panels = "".join("<div class='tab_panel' id='tab%d' style='display:%s'>%s</div>"
                     % (n, "grid" if n == 1 else "none", "".join(card(p) for p in page_items(n)))
                     for n in range(1, TOTAL_PAGES + 1))
    script = """
document.querySelectorAll('.tab_btn').forEach(b=>b.onclick=()=>{
  document.querySelectorAll('.tab_panel').forEach(p=>p.style.display='none');
  document.getElementById('tab'+b.dataset.tab).style.display='grid';});
"""
    return html("부품 목록 (탭)", "<div class='pager'>%s</div>%s" % (btns, panels), script)


## ------------------------------------------------------------------------------------
## 함수기능 : 검색 ( /search ) 화면의 HTML 을 만듦
## 함수이름 : page_search
## 매개변수 : 없음
## 함수결과 : str ( HTML )
## ------------------------------------------------------------------------------------
def page_search():
    body = ("<div class='pager'><input id='q' placeholder='부품 이름'> <button id='btn'>검색</button></div>"
            "<p id='count'>검색어를 입력하세요</p><div id='list'></div>")
    script = """
function run(){const q=document.getElementById('q').value;
  fetch('/api/search?q='+encodeURIComponent(q)).then(r=>r.json()).then(d=>{
  document.getElementById('list').innerHTML=d.items.map(card).join('');
  document.getElementById('count').textContent='검색 결과 '+d.count+'건';});}
document.getElementById('btn').onclick=run;
document.getElementById('q').addEventListener('keydown',e=>{if(e.key==='Enter')run();});
"""
    return html("부품 검색", body, script)


## ------------------------------------------------------------------------------------
## 함수기능 : 지정한 쪽의 부품 목록을 JSON 응답용 dict 로 만듦
## 함수이름 : api_page
## 매개변수 : page ( int, 쪽 번호 )
## 함수결과 : dict ( page, total_pages, has_next, items )
## ------------------------------------------------------------------------------------
def api_page(page):
    page = max(1, min(TOTAL_PAGES, page))
    return {"page": page, "total_pages": TOTAL_PAGES, "has_next": page < TOTAL_PAGES, "items": page_items(page)}


class Handler(BaseHTTPRequestHandler):

    ## ------------------------------------------------------------------------------------
    ## 함수기능 : 응답 내용을 UTF-8 로 변환해 브라우저에 전송
    ## 함수이름 : send
    ## 매개변수 : body ( str, 응답 내용 ),  ctype ( str, 내용의 종류 ),  code ( int, 상태 코드 )
    ## 함수결과 : 없음 ( 응답 전송 )
    ## ------------------------------------------------------------------------------------
    def send(self, body, ctype="text/html; charset=utf-8", code=200):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        # => 브라우저가 응답을 받기 전에 닫힌 경우는 무시
        try:
            self.wfile.write(data)
        except ConnectionError:
            pass

    ## ------------------------------------------------------------------------------------
    ## 함수기능 : dict 를 JSON 문자열로 바꿔 0.3초 뒤에 전송
    ## 함수이름 : send_json
    ## 매개변수 : obj ( dict, 응답할 값 )
    ## 함수결과 : 없음 ( 응답 전송 )
    ## ------------------------------------------------------------------------------------
    def send_json(self, obj):
        time.sleep(0.3)        # => 응답이 조금 늦게 오는 상황을 흉내
        self.send(json.dumps(obj, ensure_ascii=False), "application/json; charset=utf-8")

    ## ------------------------------------------------------------------------------------
    ## 함수기능 : GET 요청의 주소에 따라 화면 또는 JSON 을 응답
    ## 함수이름 : do_GET
    ## 매개변수 : 없음 ( 요청 주소는 self.path )
    ## 함수결과 : 없음 ( 응답 전송 )
    ## ------------------------------------------------------------------------------------
    def do_GET(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        num = lambda k, d=1: int(q.get(k, [d])[0]) if str(q.get(k, [d])[0]).isdigit() else d
        # => 화면 주소 : 주소에 맞는 HTML 응답
        if u.path == "/": self.send(page_index())
        elif u.path == "/static": self.send(page_static())
        elif u.path == "/js": self.send(page_js())
        # => 목록 화면 : 본문의 pageIndex 로 응답
        elif u.path == "/list": self.send(page_list(max(1, min(TOTAL_PAGES, num("pageIndex")))))
        elif u.path == "/click": self.send(page_click())
        elif u.path == "/more": self.send(page_more())
        elif u.path == "/scroll": self.send(page_scroll())
        elif u.path == "/tabs": self.send(page_tabs())
        elif u.path == "/search": self.send(page_search())
        # => API 주소 : JSON 응답
        elif u.path == "/api/parts": self.send_json(api_page(num("page")))
        elif u.path == "/api/search":
            word = q.get("q", [""])[0]
            items = [p for p in PARTS if word and word in p["name"]]
            self.send_json({"q": word, "count": len(items), "items": items})
        # => robots.txt 와 그 밖의 주소
        elif u.path == "/robots.txt": self.send("User-agent: *\nAllow: /\n", "text/plain; charset=utf-8")
        else: self.send("<h1>404</h1>", code=404)

    ## ------------------------------------------------------------------------------------
    ## 함수기능 : POST 요청의 본문에서 쪽 번호를 읽어 JSON 또는 화면을 응답
    ## 함수이름 : do_POST
    ## 매개변수 : 없음 ( 요청 본문은 self.rfile )
    ## 함수결과 : 없음 ( 응답 전송 )
    ## ------------------------------------------------------------------------------------
    def do_POST(self):
        u = urlparse(self.path)
        # => 요청 본문 읽기
        raw = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode("utf-8")
        # => 더 보기 API : 본문( JSON 또는 이름=값 )의 page 로 응답
        if u.path == "/api/more":
            try: page = int(json.loads(raw).get("page", 1))
            except Exception: page = int(parse_qs(raw).get("page", ["1"])[0])
            self.send_json(api_page(page))
        elif u.path == "/list":
            v = parse_qs(raw).get("pageIndex", ["1"])[0]
            self.send(page_list(max(1, min(TOTAL_PAGES, int(v) if v.isdigit() else 1))))
        else: self.send("<h1>404</h1>", code=404)

    ## ------------------------------------------------------------------------------------
    ## 함수기능 : 요청 기록을 터미널에 출력하지 않도록 비워 둠
    ## 함수이름 : log_message
    ## 매개변수 : fmt, args ( 기록 형식과 값 )
    ## 함수결과 : 없음
    ## ------------------------------------------------------------------------------------
    def log_message(self, fmt, *args):
        pass                   # => 요청 기록을 터미널에 출력하지 않음


if __name__ == "__main__":
    # => 서버 시작 : Ctrl + C 로 종료
    print("연습용 사이트 실행 중 : http://localhost:%d  (종료 : Ctrl + C)" % PORT)
    ThreadingHTTPServer(("localhost", PORT), Handler).serve_forever()
