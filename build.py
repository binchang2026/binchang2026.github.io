#!/usr/bin/env python3
"""主網址根目錄的入口站：python3 build.py 產生 index.html、zh.html、tools.html、zh-tools.html、robots.txt、sitemap.xml、llms.txt。
robots.txt 只有放在主網址根目錄才有效，所以七個站的網站地圖都在這裡報給搜尋引擎。頁面清單在 pages.py。"""
import datetime, hashlib, html, json, os, re
import agents, pages
cards = __import__('cards') if os.path.exists('cards.py') else None   # 刷卡頁：cards.py 和 src/card.* 放進來才會產生
U = pages.U; N = json.load(open('src/names.json', encoding='utf-8')); E = lambda s: html.escape(str(s), quote=True)
DAY = os.environ.get('DAY') or (datetime.datetime.utcnow() + datetime.timedelta(hours=8)).strftime('%Y-%m-%d')
CSS = open('src/style.css', encoding='utf-8').read(); JS = open('src/app.js', encoding='utf-8').read(); AUTHOR = 'https://opsprooflab.github.io/author.html'
KEY = '4d1f0c7a9b2e4863a5c7e1f09d3b6a28'; SUB = ['taiwan-factory-check', 'export-per-kilo', 'factory-abacus', 'new-factory-radar', 'sheet-vs-floor', 'open-old-files', 'work-samples']
SN = {'e': dict(check='Check', kilo='Prices', abacus='Calc', radar='New', floor='Floor', old='Files', pay='Payout'), 'z': dict(check='查廠', kilo='行情', abacus='計算', radar='新廠', floor='現場', old='舊檔', pay='對帳')}
LISTS = {l: pages.lists(l, **N) for l in 'ez'}
# 形跡板上的工具：外形（影子和工具共用）、工具上的細節
ICON = {
    'check': ('M50 8a40 40 0 1 0 22 73l25 27a9 9 0 0 0 13-12L84 70A40 40 0 0 0 50 8z', '<circle class="d" cx="50" cy="48" r="27"/><path d="M37 48l10 10 17-20" fill="none" stroke="#F6B800" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'),
    'kilo': ('M60 6a19 19 0 0 0-15 31H31a7 7 0 0 0-7 5L10 104a8 8 0 0 0 8 10h84a8 8 0 0 0 8-10L96 42a7 7 0 0 0-7-5H75A19 19 0 0 0 60 6z', '<circle class="d" cx="60" cy="25" r="8.500"/><text class="d" x="60" y="92" text-anchor="middle" font-size="40" font-weight="900" font-family="Inter,Arial,sans-serif">kg</text>'),
    'abacus': ('M12 14h96a7 7 0 0 1 7 7v78a7 7 0 0 1-7 7H12a7 7 0 0 1-7-7V21a7 7 0 0 1 7-7z', '<path class="d" d="M14 23h92v17H14zM14 47h92v50H14z"/>' + ''.join(f'<path d="M{x} 23v74" stroke="#fff" stroke-width="2.500"/>' for x in (28, 49, 71, 92)) + ''.join(f'<path d="M{x-9} {y}l4-5h10l4 5-4 5h-10z" fill="#F6B800"/>' for x, ys in ((28, (30, 91, 80, 69)), (49, (34, 91, 80, 53)), (71, (30, 91, 53, 64)), (92, (34, 91, 80, 69))) for y in ys)),
    'radar': ('M8 112V58l28-20v20l28-20v20l14-10V10h22v38l12-1v65z', '<path class="d" d="M20 74h15v13H20zM45 74h15v13H45zM70 74h15v13H70zM45 96h15v16H45zM84 18h10v7H84z"/>'),
    'floor': ('M50 4h20v12a49 49 0 0 1 22 10l7-7 9 9-7 7A49 49 0 1 1 50 16z', '<circle class="d" cx="60" cy="65" r="37"/><path d="M60 65V37A28 28 0 0 1 86 75z" fill="#F6B800"/><circle cx="60" cy="65" r="6" fill="#fff"/>'),
    'old': ('M14 8h76l22 22v76a7 7 0 0 1-7 7H15a7 7 0 0 1-7-7V15a7 7 0 0 1 6-7z', '<path class="d" d="M32 8h46v32H32zM24 62h72v51H24z"/><path d="M62 14h10v20H62z" fill="#fff"/><path d="M34 76h52M34 90h52M34 104h30" stroke="#F6B800" stroke-width="6"/>'),
    'pay': ('M20 6h80v106l-13-9-13 9-14-9-14 9-13-9-13 9z', '<path class="l" d="M34 26h52M34 42h34"/><circle class="d" cx="60" cy="73" r="19"/><path d="M50 73l8 8 13-15" fill="none" stroke="#F6B800" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'),
    'ask': ('M16 10h88a9 9 0 0 1 9 9v58a9 9 0 0 1-9 9H62l-26 26V86H16a9 9 0 0 1-9-9V19a9 9 0 0 1 9-9z', '<circle class="d" cx="36" cy="48" r="8"/><circle class="d" cx="60" cy="48" r="8"/><circle class="d" cx="84" cy="48" r="8"/>')}
svg = lambda k: f'<svg viewBox="-4 -4 128 128" aria-hidden="true"><path class="sh" d="{ICON[k][0]}"/><g class="tp"><path d="{ICON[k][0]}"/>{ICON[k][1]}</g></svg>'
T = {
    'e': {'lang': 'en', 'home': '', 'tools': 'tools.html', 'title': 'Free Factory Tools and Taiwan Supplier Data | Bin Chang', 'desc': 'Check a Taiwan supplier, see export prices per kilo, calculate takt time, OEE and line balance, open old DBF files. Free, no account.', 'h1': 'Hang on. There’s a tool for that.',
          'own': 'Owners ask', 'find': 'What do you need?', 'ph': 'Try: screws, OEE, DBF, Taichung', 'all': 'See every page', 'who': 'Bin Chang', 'other': '中文', 'back': '← Board', 'th': 'Every tool, every page', 'ttitle': 'All Free Factory Tools and Data Pages | Bin Chang', 'tdesc': 'Every page on one board: Taiwan supplier checks, export prices, factory calculators, new factories, old database files, payout matching.',
          'n': [('100,000+', 'factories'), ('44', 'products priced'), ('30+', 'calculators')], 'open': 'Open', 'ask': ('Ask Bin', 'Can’t find it? Send one line'), 'askq': 'Not on the board?', 'askb': 'Ask Bin', 'asku': ['Free to use, no account', 'No ads, nothing to install', 'Made by a factory engineer'],
          'k': {'check': ('Factory Check', 'Is it a real factory?', 'Type a Taiwan tax ID or a company name and see if it is a registered factory, and what it makes.'), 'kilo': ('Export per Kilo', 'What Taiwan goods sell for', 'Euros per kilo in the EU, Taiwan next to China, month by month.'), 'abacus': ('Factory Abacus', 'Takt, OEE, line balance', 'Slide in your numbers. The answer moves as you go.'),
                'radar': ('New Factory Radar', 'Who just opened (in Chinese)', 'Factories newly registered in Taiwan last month, by city and by trade. Pages are in Chinese.'), 'floor': ('Sheet vs Floor', 'Why the plan and the floor differ', 'Simulates the line, so you see what the spreadsheet leaves out.'), 'old': ('Open Old Files', 'DBF, Access, Paradox', 'Opens in your browser. The file is never uploaded.'), 'pay': ('Payout Match', 'Orders you were never paid for', 'Drop in orders and payouts. It lists what is missing.')},
          'tx': {'l': 'en', 't': 'Ask Bin', 'n': 'What are you trying to find or work out?', 'tp': 'e.g. a Taiwan factory that makes M8 stainless bolts', 'c': 'How do I reply?', 'cp': 'Email, WhatsApp or LINE', 'b': 'Send', 'k': 'Free to ask. Only used to reply to you.', 'ok': 'Sent. Bin reads every message himself.', 'er': 'It didn’t send. Check your connection and try again.', 'x': 'Close', 'no': 'Ask Bin about “{q}”', 'pre': 'I was looking for: {q}', 'pg': 'Page'}},
    'z': {'lang': 'zh-Hant-TW', 'home': 'zh.html', 'tools': 'zh-tools.html', 'title': '工廠免費工具：查台灣工廠、出口行情、工時計算、舊檔打開｜Bin Chang', 'desc': '查一家台灣公司是不是工廠、看出口一公斤賣多少、算節拍和 OEE、打開舊的 DBF 檔。免費，不用註冊。', 'h1': '缺哪一支工具？這裡拿',
          'own': '老闆在算', 'find': '你要找什麼、算什麼？', 'ph': '螺絲、OEE、DBF、台中', 'all': '看全部頁面', 'who': 'Bin Chang', 'other': 'English', 'back': '← 工具板', 'th': '全部工具，一頁一頁列好', 'ttitle': '全部免費工廠工具與資料頁｜Bin Chang', 'tdesc': '全部頁面一次看：查台灣工廠、出口行情、工廠計算、新登記工廠、舊資料庫檔、撥款對帳。',
          'n': [('10 萬+', '家工廠'), ('44', '種產品行情'), ('30+', '個計算')], 'open': '打開', 'ask': ('問 Bin', '找不到？留一句話'), 'askq': '板子上沒有？', 'askb': '問 Bin', 'asku': ['免費，不用註冊', '沒有廣告，不用安裝', '做過工廠的人做的'],
          'k': {'check': ('查工廠', '是工廠還是貿易商（英文）', '打統編或公司名，看它是不是登記工廠、做什麼。頁面是英文，可以直接傳給國外客人。'), 'kilo': ('出口一公斤', '台灣貨在歐洲賣多少', '一公斤幾歐元，台灣和中國放在一起比，每個月更新。'), 'abacus': ('工廠算盤', '節拍、稼動率、平衡率', '把數字撥進去，答案馬上跟著動。'),
                'radar': ('新工廠雷達', '上個月誰剛開工廠', '上個月全台新登記的工廠，依縣市和行業查。'), 'floor': ('表單對現場', '為什麼算的和做的不一樣', '把產線跑一遍給你看，表格漏掉的都在這。'), 'old': ('打開舊檔', 'DBF、Access、Paradox', '在你的瀏覽器裡打開，檔案不會上傳。'), 'pay': ('撥款對帳', '哪幾張訂單沒收到錢', '把訂單和撥款檔放進來，少的那幾筆會列出來。')},
          'tx': {'l': 'zh', 't': '問 Bin', 'n': '想找什麼、算什麼？', 'tp': '例：想找做 M8 白鐵螺絲的工廠', 'c': '怎麼回你？', 'cp': '信箱、LINE 或電話', 'b': '送出', 'k': '留話免費。只用來回覆你，不寄廣告。', 'ok': '收到了，Bin 會自己看。', 'er': '沒送出去，請檢查網路再按一次。', 'x': '關閉', 'no': '問 Bin：「{q}」', 'pre': '我在找：{q}', 'pg': '第'}}}
VC = "<script>(()=>{try{const L=localStorage,q=location;if(/[?&]nt=1/.test(q.search))L.setItem('vc-nt','1');if(/[?&]embed=1/.test(q.search)||L.getItem('vc-nt')||navigator.webdriver||!/\\.github\\.io$/.test(q.hostname)||/bot|crawl|spider|headless|lighthouse|preview/i.test(navigator.userAgent))return;const S='hub',hit=n=>{try{const k='vc-'+n+'-'+new Date().toLocaleDateString('sv-SE',{timeZone:'Asia/Taipei'});if(L.getItem(k))return;L.setItem(k,'1');fetch('https://script.google.com/macros/s/AKfycbwaaGDeiywcLvpfQLHhl3dVi9zabM7cCq-796dW2G9WqoSPL6oQMo26179zSe8xPeps/exec',{method:'POST',mode:'no-cors',keepalive:true,body:JSON.stringify({s:n})}).catch(()=>{})}catch(e){}};const F=document.referrer.split('/').slice(0,3).join('/'),W=[['li',/linkedin\\.|lnkd\\.in/],['ai',/chatgpt\\.com|openai\\.com|perplexity\\.ai|claude\\.ai|gemini\\.google|copilot\\.|(^https?:\\/\\/|\\.)(grok\\.com|x\\.ai)$|deepseek\\.com/],['gg',/^https?:\\/\\/(www\\.)?google\\.[a-z.]+$|googlequicksearchbox/],['bing',/(^https?:\\/\\/|\\.)(bing|duckduckgo|yahoo|ecosia)\\./],['gh',/(^https?:\\/\\/|\\.)github\\.com$/],['web',/./]].find(w=>w[1].test(F));hit(S);if(/[?&]utm_source=(chatgpt|openai|perplexity|copilot)/i.test(q.search))hit(S+'-ai');else if(F&&F!==q.origin&&W)hit(S+'-'+W[0]);const T=e=>e.target&&e.target.closest?e.target:0,M=t=>t.closest('#talk'),use=e=>{const t=T(e);if(e.isTrusted&&t&&!M(t)&&/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))hit(S+'-use')};addEventListener('change',use,true);addEventListener('paste',use,true);addEventListener('drop',e=>{if(e.isTrusted&&e.dataTransfer&&e.dataTransfer.files.length)hit(S+'-use')},true);addEventListener('focusin',e=>{const t=T(e);if(t&&M(t))hit(S+'-ask')},true)}catch(e){}})();</script>"
ME = {'@type': 'Person', 'name': 'Bin Chang', 'url': AUTHOR}


def head(l, title, desc, path, other, ld, cls=''):
    t = T[l]; en, zh = (path, other) if l == 'e' else (other, path)
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}"{cls}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{U}{path}"><link rel="alternate" hreflang="en" href="{U}{en}"><link rel="alternate" hreflang="zh-Hant" href="{U}{zh}"><link rel="alternate" hreflang="x-default" href="{U}{en}"><link rel="icon" href="icon.svg" type="image/svg+xml"><meta name="theme-color" content="#F6B800">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{U}{path}"><meta property="og:image" content="{U}og.png"><meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<' + chr(92) + '/')}</script></head>'''


def tail(l, ix=None):
    x = dict(T[l]['tx']);
    if ix is not None: x['ix'] = ix
    return f'<script>window.TX={json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<" + chr(92) + "/")};</script><script>{JS}</script>{VC}</body></html>\n'


# 搜尋用的別名：使用者會打、但頁名沒有的字
ALIAS = {'lunar-new-year-notice-2027': '過年 春節 農曆年 放假公告 放假通知 英文信 範本 收單 截單 休假 開工 客戶通知', 'subsidy-plan-benefit-check': '補助款 政府補助 計畫書 預期效益 KPI 範例 SIIR CITD SBIR', 'year-end-bonus-2027-split-calculator': '年終 獎金 尾牙 紅包 考績 考核 抽獎 摸彩 中獎 春酒 補充保費 薪水 分配 扣稅 扣繳 到職 離職', 'citd-2027-subsidy-calculator': '補助款 政府補助 工廠補助 計畫書 研發補助 開發補助 產品開發 經費 自籌款 資本額 傳統產業', 'siir-2027-subsidy-calculator': '補助款 政府補助 服務業補助 計畫書 開店 餐廳 店家 創新 自籌款 資本額 地方型 SBIR 縣市補助 台南 高雄 台中 桃園 彰化 新竹 苗栗 雲林 嘉義 南投 宜蘭 基隆 台北 屏東 花蓮 台東', 'ai-class-subsidy-calculator': '補助款 政府補助 AI職能提升班 企業專班 企業包班 員工訓練 教育訓練 上課 講師 餐廳 店長 大人提 小人提 小型企業人力提升 50人以下', 'safety-stock-periodic-review-calculator': 'shopify shopee stocky reorder point replenish restock order export 補貨點 訂貨點 補貨 蝦皮 網店 缺貨 盤點 stocktake', 'rfq-email-template-chinese': 'request for quotation quote inquiry letter sourcing find factory manufacturer 詢價 詢價單 報價 英文信 採購', 'rush-order-fee': 'expedite fee surcharge urgent job shop price 插單 急件 趕貨 加價 加急 趕工 插單費', 'card-fees-vs-profit': 'swipe fee merchant discount interchange stripe square processing rate restaurant', 'quoted-vs-actual-time': 'underquoted losing money job shop margin 賠錢 沒賺錢 工時 估錯 毛利 接單', 'zh-card-fees-vs-profit': '刷卡機 費率 收單 綠界 藍新 信用卡 手續費 淨利 餐廳 店家', 'quote-price': 'CNC 車床 銑床 加工費 打樣 machining shop rate job shop', 'zh-einvoice-match': '漏開發票 營業稅 401 報稅 蝦皮 網拍 折讓 作廢', 'zh-receivable-match': '應收帳款 沖帳 銀行 對帳 匯款 會計', 'new-exporters': '進出口 報關 貨代 廠商名單 出口廠商 開發客戶', 'safety-stock': 'excel 範本 template 下單點 reorder point', 'fasteners': 'bolt nut fastener 扣件 螺帽 螺栓', 'screws-metal-goods': 'bolt nut fastener 扣件 螺帽 螺栓', 'machine-utilization': '可動率 uptime 嫁動率', 'line-balance': '線平衡 bottleneck 瓶頸', 'takt-time': 'tt cycle time 週期時間', 'oee': '稼動率 excel 範本 template', 'standard-time': '工時表 寬放 allowance excel 範本 template time study', 'upph': 'uph 人均產值', 'hourly-board': '生產日報表 看板 daily report excel 範本 template 日報表 休息 day by the hour', 'kanban': '看板', 'layout': '動線 搬運 配置圖', 'factory-registration': '工廠登記證 代辦 規費 工廠登記證', 'special-factory': '特登 雙金 營運管理金 納管輔導金 農地工廠 未登記工廠 期限 雙金 納管 特登 農地工廠', 'taiwan-vat-number': 'vat ubn tax id 統編 統一編號', 'how-to-check': 'scam fake supplier 詐騙 真假', 'factory-audit-checklist': '稽核 audit', 'aql-calculator': '驗貨 inspection sampling', 'factory-inspection-cost': 'price quote audit fee deposit 驗廠 費用 訂金 third party pre-shipment man-day 驗廠 驗貨', 'us-tariff': '301 232 關稅 duty 豁免 附錄 exempt', 'eu-cbam': '碳費 carbon', 'stagger-startup': 'oven furnace heat treatment plating paint sequence demand peak kw electricity 電費 爐子 烤爐 電爐 烤漆 熱處理 電鍍 同時開 錯開 分批 尖峰 超約', 'demand-charge': 'electricity power bill peak demand ratchet kw contract capacity taipower 電費 契約容量 最高需量 超約 尖峰 台電', 'cbam-default-values': 'cbam default value 7318 7307 7326 7616 pipe fitting aluminium steel 管件 鋁 鋼 bolt nut washer china india vietnam 預設值 碳關稅 碳費 螺栓 螺帽 墊圈', 'taiwan-dollar-price': 'exchange rate currency fx usd twd price increase discount supplier 台幣貶值 台幣升值 匯損 匯差 客戶要降價 客戶砍價 漲價通知 英文信 報價 美元', 'dbf': 'foxpro dbase clipper', 'zh-dbf': 'foxpro dbase clipper 舊檔', 'mdb': 'access', 'zh-mdb': 'access', 'payout-match': 'stripe shopify paypal reconcile', 'zh-payout-match': 'stripe shopify 金流 對帳 綠界', 'changeover': 'smed setup 換模 換線 excel 範本 template', 'scrap-allowance': '報廢 不良率 投料', 'machine-hour-rate': '加工費 報價 quote CNC 車床 銑床 射出機 加工費 shop rate', 'inventory-carrying-cost': '持有成本 存貨 利息 倉租 holding cost storage', 'downtime-cost': '停機 故障 損失 breakdown stoppage machine down', 'capacity': '產能', 'capacity-load': '負荷率 排程 加班 外包 overtime outsource capacity planning excel 範本 template', 'skills-matrix': 'cross training iluo absent cover 多能工 請假 技能矩陣', 'bar-cutting-calculator': 'cut list rebar tube profile stock length 鋼筋 鋁擠型 下料', 'inventory-days': 'inventory turnover 存貨 庫存天數 週轉率', 'production-lead-time-calculator-shop-load': 'lunar new year holiday 過年 放假 工作天 排單', 'buy-another-machine': 'tax credit payback 抵稅 投資抵減 回本', 'overtime-or-hire': 'minimum wage 最低工資 勞健保', 'nest': 'nesting dxf fabric pattern marker'}


# 出口一公斤 44 種產品的前四碼：搜尋框打 7318、HS code、稅則號別都找得到
HSC = dict(x.split(':') for x in 'fasteners:7318 wrenches:8204 hand-tools:8205 tool-sets:8206 cutting-tools:8207 locks:8301 hardware-fittings:8302 power-tools:8467 pipe-fittings:7307 steel-articles:7326 aluminium-articles:7616 valves-taps:8481 bearings:8482 transmission-gears:8483 machining-centres:8457 lathes:8458 grinding-machines:8460 presses:8462 machine-tool-parts:8466 plastics-machinery:8477 pumps:8413 fans-compressors:8414 construction-machinery-parts:8431 bicycles:8712 bicycle-motorcycle-parts:8714 auto-parts:8708 vehicle-lighting:8512 ignition-parts:8511 tyres:4011 sports-equipment:9506 adhesive-tape:3919 plastic-film:3920 plastic-articles:3926 rubber-articles:4016 synthetic-fabric:5407 seats:9401 furniture:9403 lamps:9405 motors:8501 motor-parts:8503 power-supplies:8504 switches-connectors:8536 wires-cables:8544 medical-devices:9018'.split())
def also(u):
    k = u.split('/')[-1][:-5]; a = ALIAS.get(k, '')
    return (a + f' HS code {HSC[k]} 稅則號別 稅號').strip() if u.startswith('export-per-kilo/') and k in HSC else a
def index(l):
    out = []; seen = set()
    for k, (h, L) in LISTS[l].items():
        nm = T[l]['k'][k][0]; out.append([nm, h, T[l]['k'][k][1], ''])
        for u, n, g in L:
            if u in seen: continue
            seen.add(u); out.append([n, u, nm, also(u)])
    return out


# 首頁的「說明」：每個工具回答什麼，用字寫清楚。Google 目前只收首頁，圖示和名字它看不懂
ABT = {'e': ('About', 'Free tools for buying from Taiwan and running a factory', 'Close', {
    'check': 'Is my Taiwan supplier a factory or a trading company? Type the 8-digit tax ID or the company name and see if a factory is registered, where, and for which products.',
    'kilo': 'What do Taiwan goods cost per kilo, and what does China charge? EU import prices for 44 products, updated monthly.',
    'abacus': 'Takt time, OEE, line balance, headcount, quote price, rush order fee. Slide in your numbers and see the formula.',
    'radar': 'Which factories registered in Taiwan last month? By city and by trade, for people who sell machines, moving services and buildings. In Chinese.',
    'floor': 'Paste orders, stopwatch readings or a cut list from Excel. Get the job order, the slowest station or the fewest bars to buy. Paste shop orders, get a reorder point per product.',
    'old': 'Open .dbf, .mdb, .accdb and Paradox .db files in the browser and save them to Excel. The file is not uploaded.',
    'pay': 'Which orders were never paid out? Drop in the orders and the payout file, and it lists what is missing.'},
    'Made by Bin Chang in Taiwan, about ten years in industrial engineering, quality and production. Free, no account. Ask Bin opens a message box: asking is free, and he replies himself.'),
  'z': ('說明', '免費工具：查工廠、看行情、算工時、開舊檔', '關閉', {
    'check': '這家台灣公司是工廠還是貿易商？打統編或公司名，看有沒有登記工廠、在哪、做什麼。頁面是英文，可以直接傳給國外客人。',
    'kilo': '台灣貨賣到歐洲一公斤多少，中國賣多少？44 種產品，每個月更新。',
    'abacus': '節拍、稼動率、平衡率、人力、加工報價、急單加價怎麼算？拉一拉就有答案，附公式。',
    'radar': '上個月全台哪裡新開工廠？依縣市和行業查名單，給賣設備、跑物流、蓋廠房的人。',
    'floor': '從 Excel 貼上工單、碼表讀數或切料單，排出先做哪張、找出最慢的一站、算最少買幾支料。貼網店訂單，每個商品算剩幾個要補。',
    'old': '.dbf、.mdb、.accdb、Paradox .db 打不開？在瀏覽器裡打開，存成 Excel，檔案不會上傳。',
    'pay': '哪幾張訂單沒收到錢？把訂單和撥款檔放進來，少的那幾筆會列出來。'},
    'Bin Chang 做的，在台灣、中國和東南亞的工廠做了約十年工業工程、品質和生產管理。免費，不用註冊。按「問 Bin」留一句話，免費，他自己回。')}
# 說明的下半：老闆會打的那句話＋一句答案。Google 和 AI 搜尋目前只讀得到首頁（12/29 搜過），內頁的答案要在這裡先講一次。數字改了要跟著改：碳費看 cbam.json、dv.json，關稅看 tariff.json，年費看 fee.json
ABQ = {'e': ('What owners ask', [
    ('sheet-vs-floor/taiwan-lunar-new-year-2027-factory-closing.html', 'Will a Taiwan factory finish before Chinese New Year?', 'Factories close 4 to 10 February 2027 and reopen on the 11th, before China. Put in your order date: see if it is done in time, or how much can ship by 3 February.', '2027-02-04T00:00+08:00', 'Factories are back on 11 February 2027. Put in your order date and the days it takes: see when a new order will be done.'),
    ('open-old-files/odoo-import.html', 'Odoo import made one sales order per line?', 'Drop in the CSV or Excel file. Each order comes back in one piece with all its products, ready for Odoo’s own import.'),
    ('taiwan-factory-check/supplier-bank-details-check.html', 'Supplier sent new bank details. Is it a scam?', 'Compare the account name, the bank’s country and the sender’s email letter by letter. Then call a number you had before that email.'),
    ('export-per-kilo/en/cbam-default-values.html', 'What does CBAM cost for bolts from Taiwan?', 'With EU default values: about €136 a tonne imported in 2026, €161 in 2027. The same bolts from China in 2026: about €468. Price of Q3 2026.'),
    ('export-per-kilo/en/us-tariff.html', 'What is the US tariff on goods from Taiwan?', 'At least 10% in total under Section 301. Up to 15% is proposed, not in force (checked 1 January 2027). Steel, aluminium and chips follow other rules.'),
    ('work-samples/invoice-check.html', 'Did we pay a supplier invoice twice?', 'Drop in purchase orders, receipts and invoices. It lists higher prices, extra pieces and duplicate invoices.'),
    ('sheet-vs-floor/bar-cutting-calculator.html', 'How many bars do I have to buy?', 'Paste the cut list in mm, or in feet, inches and fractions. It finds the fewest bars and shows each cut.'),
    ('sheet-vs-floor/production-lead-time-calculator-shop-load.html', 'What delivery date can I promise?', 'Paste the orders already waiting. It gives the first day a new order can be done, days off left out.'),
    ('factory-abacus/en/demand-charge.html', 'What does one power peak cost?', 'Paste 12 monthly peaks. It shows what demand costs a year and what one spike costs.')]),
  'z': ('老闆會問的', [
    ('sheet-vs-floor/zh/lunar-new-year-notice-2027.html', '過年放假通知怎麼寫？最後哪天收單？', '春節休假公告：填放假日期、做一張單要幾天，英文信和 LINE 就寫好。2027 年 2/4 到 2/10 放假，一張單做 10 個工作天，最晚 1/20 收單，過了那天信會自己改成「年前排滿」。', '2027-02-04T00:00+08:00', '過年後 2/11 開工。填做一張單要幾天，開工通知的英文信和 LINE 就寫好，今天新下的單哪天出貨也算好。'),
    ('sheet-vs-floor/zh/year-end-bonus-2027-split-calculator.html', '年終獎金怎麼分才公平？公司多付多少？', '貼上名字、月薪、到職日、考核，每個人多少馬上分好。公司另外付補充保費，大約獎金的 2.11%。一次滿 90,501 元，要先扣 5%。'),
    ('sheet-vs-floor/zh/citd-2027-subsidy-calculator.html', '工廠開發新產品，CITD 補助出多少？', '一案最多 200 萬，不超過總經費一半，自己出的不能超過實收資本額。2027/1/22 下午 6 點截止。填資本額就算出來。', '2027-01-22T18:00+08:00', '一案最多 200 萬，不超過總經費一半。這一梯 1/22 截止了，下一梯等官方公告，可以先填資本額試算。'),
    ('sheet-vs-floor/zh/siir-2027-subsidy-calculator.html', '開店的 SIIR 補助，政府最多出多少？', '一般服務業最多 150 萬，運動服務 200 萬，要看實收資本額。2027/1/27 截止，第二梯還沒公告，錢用完可能不開。也看台北、台南、高雄等 18 縣市去年幾月收。', '2027-01-27T17:30+08:00', '第一梯 1/27 截止了，第二梯等官方公告。台北、台南、高雄等 18 縣市自己的補助，去年幾月收件都列出來。'),
    ('sheet-vs-floor/zh/ai-class-subsidy-calculator.html', '公司自己開 AI 課，政府出多少？', '一班最多 75 萬，可以請外面的老師。餐飲、零售、批發、物流，正職 30 人以上，7/31 截止。50 人以下、工廠也行的另一個，政府全出，10/31 截止。'),
    ('new-factory-radar/special-factory.html', '特定工廠年費今年要繳嗎？', '115 年度新北市、臺中市、彰化縣、嘉義市免繳。高雄等五個縣市宣布或提報免繳，核定了沒要先打去問。期限 2027-03-19，其他縣市查得到電話。'),
    ('work-samples/zh-einvoice-match.html', '電子發票有沒有漏開？', '報營業稅前，把網店訂單和發票清單放進來，漏開、開兩張、退貨沒作廢的會列出來。'),
    ('work-samples/zh-invoice-check.html', '採購單、進貨單、發票怎麼比對？', '三份 Excel 放進來，單價偷漲、多請數量、同一筆請兩次，一行一行列出來。'),
    ('factory-abacus/demand-charge.html', '契約容量訂多少最省？', '貼上 12 個月的最高需量，看訂多少最省、現在一年多付多少。'),
    ('sheet-vs-floor/zh/bar-cutting-calculator.html', '鋼筋、鋁擠型怎麼切最省料？', '從 Excel 貼上切料單，算出最少買幾支、每一支怎麼切。'),
    ('sheet-vs-floor/zh/production-lead-time-calculator-shop-load.html', '這張單過年前交得出來嗎？', '貼上手上的單，算出新單最快哪天能交。國定假日已經扣掉。'),
    ('open-old-files/zh-odoo-import.html', '匯入 Odoo，一張訂單變好幾張？', '把 CSV 或 Excel 放進來，同一張單的明細會收在一起，存成 Odoo 讀得懂的檔。'),
    ('export-per-kilo/us-tariff.html', '台灣貨輸美關稅多少？', '照 301 條款，總稅率最低 10%。最高 15% 還在擬議，沒生效（2027/1/1 查）。鋼鐵、鋁、半導體另外算。')])}
# 有截止日的那幾句：時間一過，畫面自己換成後面那一句
ends = lambda z: f' data-e="{z[0]}" data-n="{E(z[1])}"' if z else ''
ENDJS = '<script>document.querySelectorAll("[data-e]").forEach(e=>{if(Date.now()>=Date.parse(e.dataset.e))e.textContent=e.dataset.n})</script>'
def about(l):
    b, h, x, D, w = ABT[l]; t = T[l]
    return f'<dialog id="ab" onclick="if(event.target===this)this.close()"><h2>{E(h)}</h2><ul>' + ''.join(f'<li><a href="{LISTS[l][k][0]}">{E(t["k"][k][0])}</a><p>{E(D[k])}</p></li>' for k in LISTS[l]) + f'</ul><h2>{E(ABQ[l][0])}</h2><ul>' + ''.join(f'<li><a href="{u}">{E(q)}</a><p{ends(z)}>{E(a)}</p></li>' for u, q, a, *z in ABQ[l][1]) + f'</ul><p>{E(w)}</p><button type="button" onclick="this.parentNode.close()">{E(x)}</button></dialog>' + ENDJS
def home(l):
    t = T[l]; o = T['z' if l == 'e' else 'e']; ld = {'@context': 'https://schema.org', '@graph': [{'@type': 'WebSite', 'name': 'Bin Chang factory tools', 'url': U, 'author': ME}, {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t['k'][k][0], 'url': U + LISTS[l][k][0]} for i, k in enumerate(LISTS[l])]}]}
    tiles = ''.join(f'<a class="t" href="{LISTS[l][k][0]}">{svg(k)}<div><b>{E(t["k"][k][0])}</b><span>{E(t["k"][k][1])}</span></div></a>' for k in LISTS[l]) + f'<button type="button" class="t" data-talk>{svg("ask")}<div><b>{E(t["ask"][0])}</b><span>{E(t["ask"][1])}</span></div></button>'
    return head(l, t['title'], t['desc'], t['home'], o['home'], ld) + f'''
<body><div class="pg home"><header class="hd"><h1>{E(t['h1'])}</h1><div class="fi"><label for="q">{E(t['find'])}</label><input id="q" type="search" autocomplete="off" placeholder="{E(t['ph'])}" aria-label="{E(t['find'])}"><div class="hit" id="hit" hidden></div></div></header>
<nav class="own" aria-label="{E(t['own'])}"><b>{E(t['own'])}</b>{''.join(f'<a href="{u}">{E(n)}</a>' for u, n in pages.top(l))}</nav>
<main class="bd">{tiles}</main>
<footer class="ft"><div class="n">{''.join(f'<span><b>{a}</b>{b}</span>' for a, b in t['n'])}</div><a class="all" href="{t['tools']}">{E(t['all'])}</a><button type="button" class="ai" onclick="document.getElementById('ab').showModal()">{ABT[l][0]}</button><a class="ab" href="{AUTHOR}" rel="author noopener">{t['who']}</a><a href="{o['home'] or './'}" hreflang="{o['lang'][:7]}">{o['who'] and t['other']}</a></footer></div>
{about(l)}''' + tail(l, index(l))


def tools(l):
    t = T[l]; o = T['z' if l == 'e' else 'e']; ks = list(LISTS[l]); ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': t['ttitle'], 'url': U + t['tools'], 'author': ME, 'isPartOf': {'@type': 'WebSite', 'url': U, 'name': 'Bin Chang factory tools'}}
    return head(l, t['ttitle'], t['tdesc'], t['tools'], o['tools'], ld, ' class="no"') + f'''
<body><div class="pg list"><header class="z1"><a class="bk" href="{t['home'] or './'}">{E(t['back'])}</a><h1>{E(t['th'])}</h1></header>
<nav class="z2">{''.join(f'<a href="#{k}" data-k="{k}">{svg(k)}<span class="ln">{E(t["k"][k][0])}</span><span class="sn">{SN[l][k]}</span></a>' for k in ks)}</nav>
<section class="z3">{''.join(f'<h2 data-p="{k}">{E(t["k"][k][1])}</h2><p data-p="{k}">{E(t["k"][k][2])}</p><div class="ic" data-p="{k}">{svg(k)}</div><a class="go" data-p="{k}" href="{LISTS[l][k][0]}"><span>{E(t["open"])}</span><span>→</span></a>' for k in ks)}</section>
<main class="z4">{''.join(f'<div class="ls" data-k="{k}">' + ''.join(f'<a class="g{g}" href="{u}">{E(n)}</a>' for u, n, g in LISTS[l][k][1]) + '</div>' for k in ks)}<div class="pn" hidden></div></main>
<aside class="z5"><h2>{E(t['askq'])}</h2><ul>{''.join(f'<li>{E(x)}</li>' for x in t['asku'])}</ul><div class="ic">{svg("ask")}</div><button type="button" class="go" data-talk><span>{E(t['askb'])}</span><span>→</span></button></aside>
<footer class="ft"><button type="button" data-talk>{E(t['askb'])}</button><a href="{AUTHOR}" rel="author noopener">{t['who']}</a><a href="{o['tools']}" hreflang="{o['lang'][:7]}">{t['other']}</a></footer></div>
''' + tail(l)


# Bing 和 AI 助理讀網頁不看樣式：<b>Taiwan</b><b>€3.36</b> 會讀成 Taiwan€3.36。相鄰的標籤中間補一個空格；flex、grid 版面不會動（1/1 加）
def unglue(s):
    h = s.find('<body')
    if h < 0: return s
    I = '(?:span|b|i|small|a|button|em|strong|label|u|s|abbr|time|option|output)'; P = re.compile(rf'((?:</{I}>)+)(?=<{I}\b)'); SK = re.compile(r'(?s)<(script|style|noscript|svg|pre|textarea)\b.*?</\1>|<!--.*?-->'); b = s[h:]
    T = lambda x: html.unescape(re.sub(r'<[^>]*>', '', SK.sub('', x)))
    def seg(p, q): return P.sub(lambda m: m[0] if re.match(r'<[^>]*>[元家件分秒人天個台張坪年月日站次倍]{1,2}<', b[p + m.end():p + m.end() + 300]) else m[0] + ' ' if re.search(r'[0-9A-Za-z%）)\u3400-\u9fff.?？!]$', T(b[max(0, p + m.start() - 400):p + m.start()])) and re.match(r'[0-9A-Za-z€$×（(\u3400-\u9fff–]', T(b[p + m.end():p + m.end() + 900])) else m[0], b[p:q])
    o = []; p = 0
    for k in SK.finditer(b): o += [seg(p, k.start()), k[0]]; p = k.end()
    return s[:h] + (''.join(o) + seg(p, len(b))).replace('</text><text', '</text> <text')      # 圖裡的字也一樣，畫面不變
W = lambda f, s: open(f, 'w', encoding='utf-8').write(unglue(s) if f.endswith('.html') else s)
if __name__ == '__main__':
    own = ['', 'zh.html', 'tools.html', 'zh-tools.html'] + ([cards.EN, cards.ZH] if cards else [])
    W('index.html', home('e')); W('zh.html', home('z')); W('tools.html', tools('e')); W('zh-tools.html', tools('z'))
    if cards: import sys; B = sys.modules[__name__]; W(cards.EN, cards.page('e', B)); W(cards.ZH, cards.page('z', B))
    W('robots.txt', 'User-agent: *\nAllow: /\n\n' + ''.join(f'Sitemap: {U}{s}sitemap.xml\n' for s in [''] + [x + '/' for x in SUB]) + ''.join(f'Sitemap: {U}{s}pages.xml\n' for s in ('', 'taiwan-factory-check/', 'export-per-kilo/', 'factory-abacus/', 'new-factory-radar/')))
    W('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{U}{p}</loc><lastmod>{DAY}</lastmod></url>' for p in own) + '</urlset>\n')
    import pagesfeed; print('pages.xml', pagesfeed.make('.', U, 'Bin Chang factory tools: main pages'))
    W(KEY + '.txt', KEY); W('.nojekyll', '')
    W('icon.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-14 -14 148 148"><rect x="-14" y="-14" width="148" height="148" rx="26" fill="#F6B800"/><path d="{ICON["check"][0]}" fill="#14110A"/><circle cx="50" cy="48" r="25" fill="#fff"/></svg>')
    W('llms.txt', '# Free factory tools by Bin Chang\n\n> Free web tools and open-data pages about factories: Taiwan supplier checks, export prices per kilo, shop-floor calculators, newly registered factories, old database files, payout matching. English and Traditional Chinese.\n\n' + (agents.make(DAY) and agents.llms()) + '\n'.join(f'- [{T["e"]["k"][k][0]}]({U}{LISTS["e"][k][0]}): {T["e"]["k"][k][2]}' for k in LISTS['e']) + (f'\n- [Card fees as a share of profit]({U}{cards.EN}): how much card fees take for every $100 of net profit, and what a lower rate is worth a year. Chinese: {U}{cards.ZH}' if cards else '') + f'\n\nEvery page: {U}tools.html (English), {U}zh-tools.html (Chinese)\n')
    print('pages', {l: sum(len(v[1]) for v in LISTS[l].values()) for l in 'ez'}, [os.path.getsize(f) for f in ('index.html', 'zh.html', 'tools.html', 'zh-tools.html')])
