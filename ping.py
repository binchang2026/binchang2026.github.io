"""每天把七個站最近改過的網址告訴 Bing、Yandex（IndexNow）。Google 不收 IndexNow，改用 WebSub：把每站的 pages.xml（全部頁面的 Atom 檔）通知 Google 的 hub。"""
import datetime, re, requests
U = 'https://binchang2026.github.io/'; KEY = '4d1f0c7a9b2e4863a5c7e1f09d3b6a28'
day = (datetime.datetime.utcnow() + datetime.timedelta(hours=8)).date(); new = {str(day), str(day - datetime.timedelta(1))}; urls = []
HUB = 'https://pubsubhubbub.appspot.com/'
for sm in re.findall(r'Sitemap: (\S+)', requests.get(U + 'robots.txt', timeout=30).text):
    if sm.endswith('pages.xml'):
        try:
            f = requests.get(sm, timeout=30); print(f.status_code, sm)
            if f.ok: h = requests.post(HUB, data={'hub.mode': 'publish', 'hub.url': sm}, timeout=30); print('hub', h.status_code, h.text[:120])   # 204 是收到了
        except requests.RequestException as e: print('hub 沒通', sm, str(e)[:120])
        continue
    r = requests.get(sm, timeout=30); print(r.status_code, sm)
    if r.ok: urls += [u for u, d in re.findall(r'<loc>(.*?)</loc>(?:<lastmod>(.*?)</lastmod>)?', r.text) if not d or d[:10] in new]
urls = list(dict.fromkeys(u for u in urls if u.startswith(U)))[:9000]
if urls:
    r = requests.post('https://api.indexnow.org/indexnow', json={'host': U.split('/')[2], 'key': KEY, 'keyLocation': f'{U}{KEY}.txt', 'urlList': urls}, timeout=30); print(r.status_code, r.text[:200], len(urls))
