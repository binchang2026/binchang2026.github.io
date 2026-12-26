"""每天把七個站最近改過的網址告訴 Bing、Yandex（IndexNow）。Google 不收 IndexNow，靠根目錄 robots.txt 裡的網站地圖。"""
import datetime, re, requests
U = 'https://binchang2026.github.io/'; KEY = '4d1f0c7a9b2e4863a5c7e1f09d3b6a28'
day = (datetime.datetime.utcnow() + datetime.timedelta(hours=8)).date(); new = {str(day), str(day - datetime.timedelta(1))}; urls = []
for sm in re.findall(r'Sitemap: (\S+)', requests.get(U + 'robots.txt', timeout=30).text):
    r = requests.get(sm, timeout=30); print(r.status_code, sm)
    if r.ok: urls += [u for u, d in re.findall(r'<loc>(.*?)</loc>(?:<lastmod>(.*?)</lastmod>)?', r.text) if not d or d[:10] in new]
urls = list(dict.fromkeys(u for u in urls if u.startswith(U)))[:9000]
if urls:
    r = requests.post('https://api.indexnow.org/indexnow', json={'host': U.split('/')[2], 'key': KEY, 'keyLocation': f'{U}{KEY}.txt', 'urlList': urls}, timeout=30); print(r.status_code, r.text[:200], len(urls))
