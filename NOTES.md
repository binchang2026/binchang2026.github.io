# 維護筆記：入口站（主網址根目錄）
https://binchang2026.github.io/ ・ 中文 https://binchang2026.github.io/zh.html

七個免費工具站的總入口：一塊形跡板，點工具就過去，也可以打字找。`robots.txt` 只有放在主網址根目錄才有效，七個站的網站地圖在這裡一次報給搜尋引擎。

- 加新頁：`pages.py` 加一行，跑 `python3 build.py`，把產生的檔一起上傳。
- 上線方式：Settings → Pages → Deploy from a branch → main / (root)。

Bin Chang

首頁的「老闆在算」一排在 `pages.py` 的 `top()`：老闆會為它付錢的題目放前面，放不下的由 `src/app.js` 藏起來，連結還在網頁裡。加了跟錢有關的新頁就換進去，跑總帳 hub/tools/ov.py 看有沒有重疊。`SPEC = True` 之後，雷達要比這裡先上傳。
