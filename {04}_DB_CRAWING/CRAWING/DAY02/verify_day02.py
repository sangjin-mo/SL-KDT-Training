from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout
import io, json, platform, sys
import bs4, requests
from bs4 import BeautifulSoup

DAY=Path(__file__).resolve().parent
records=[]
spaces={}
for file in sorted(DAY.glob('*.ipynb')):
    nb=json.loads(file.read_text(encoding='utf-8'))
    ns={}
    snapshot=None
    if file.name=='ex_06_css_selector.ipynb':
        output=''.join(''.join(o.get('text',[])) for c in nb['cells'] for o in c.get('outputs',[]))
        start=output.index('<body')
        end=output.index('</body>',start)+len('</body>')
        snapshot=output[start:end]
    def offline_get(url,*args,**kwargs):
        assert url=='https://books.toscrape.com/catalogue/page-1.html'
        assert snapshot is not None
        response=requests.Response()
        response.status_code=200
        response._content=snapshot.encode('utf-8')
        response.encoding='utf-8'
        return response
    for index, cell in enumerate(nb['cells']):
        if cell['cell_type']!='code' or not ''.join(cell['source']).strip(): continue
        source=''.join(cell['source'])
        buffer=io.StringIO()
        with patch.object(requests,'get',side_effect=offline_get), redirect_stdout(buffer):
            exec(compile(source,f'{file.name}:cell{index}','exec'), ns)
        records.append({'file':file.name,'cell':index,'status':'passed','stdout':buffer.getvalue()})
    spaces[file.name]=ns

checks=[]
def check(label,actual,expected):
    assert actual==expected, (label,actual,expected)
    checks.append({'check':label,'actual':actual,'expected':expected,'status':'passed'})

s=spaces['ex_05_attrs.ipynb']['htmlOBJ']
check('attrs.href',s.find('a')['href'],'detail/P1001.html')
check('attrs.title',s.find('a')['title'],'LED 헤드램프 모듈')
check('nested.string',s.select_one('.info').string,None)
check('nested.get_text',s.select_one('.info').get_text(),'헤드램프 재고 12개')
check('plain.string',str(s.select_one('.price').string),'251,000원')
check('image.src',s.find('img')['src'],'img/p1001.jpg')
s=spaces['ex_06_css_selector.ipynb']['htmlOBJ']
for selector,expected in [('.price_color',20),('.instock',20),('.instock.availability',20),('.availability',20),('#default',1),('a',94),('a[title]',20),('a[title="Soumission"]',1),('[class="instock"]',0)]:
    check('saved_books '+selector,len(s.select(selector)),expected)
check('saved_books first price',s.select_one('.price_color').get_text(),'£51.77')
s=spaces['ex_06_css_selector.ipynb']['soup4']
for selector,expected in [('a[title]',1),('li[data-id="P1002"]',1),('li[data-id^="P"]',2),('a[href$=".html"]',2)]:
    check('parts '+selector,len(s.select(selector)),expected)
check('parts contains',s.select_one('a[href*="example"]').get_text(),'사이드미러')
s=spaces['ex_07_css_selector.ipynb']['htmlOBJ']
for selector,expected in [('#catalog li',6),('#catalog p',4),('#catalog > li',0),('#catalog > p',3),('#catalog > ul > li',4),('#catalog > div li',2),('#catalog > p:nth-child(1)',0),('#catalog > ul',1),('#catalog ul',2)]:
    check('catalog '+selector,len(s.select(selector)),expected)
for selector,expected in [('ul.part_list > li:nth-child(2)','리어램프'),('ul.part_list > li:first-child','헤드램프'),('ul.part_list > li:last-child','포그램프'),('#catalog > h2:nth-child(1)','부품 목록'),('#catalog > p:nth-of-type(1)','문의 : 자재팀')]:
    check('catalog text '+selector,s.select_one(selector).get_text(strip=True),expected)
check('catalog first-child multiple',[t.get_text(strip=True) for t in s.select('li:first-child')],['헤드램프','12월 재고 조사'])
report={'date':'2026-12-24','python':platform.python_version(),'executable':sys.executable,'beautifulsoup4':bs4.__version__,'requests':requests.__version__,'method':'Offline replay. ex_06 requests.get replaced with Response constructed from its saved body output. No live requests. Original notebooks unchanged.','code_cells_passed':len(records),'checks_passed':len(checks),'cells':records,'checks':checks}
(DAY/'EXECUTION_2026-12-24.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'{len(records)} code cells and {len(checks)} result checks passed; no live requests.')
