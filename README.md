# 小光頭華語教室｜完整網站包

包含首頁、兩課教學 index、兩課右側直式注音 reading、CSS、JavaScript、逐字 JSON 和同步腳本。

## 開啟

直接開啟根目錄 `index.html`，或在根目錄執行 `python3 -m http.server 8000`。所有資源使用相對路徑，適合 GitHub Pages。

## 編輯注音課文

修改 `content/lesson-7.json` 或 `content/lesson-8.json` 後執行 `python3 sync_content.py`，更新閱讀頁內嵌資料。

## 注意

這是整站覆蓋包，使用前先備份你的 Repository，避免覆蓋你在本機做過但未提供給我的新修改。

## 第七課語音與抽牌遊戲

第七課 `reading.html` 新增整篇朗讀、逐句朗讀、語速選擇和停止按鈕；第七課教學 `index.html` 新增五個核心句型抽卡活動。使用瀏覽器 Web Speech API，無需後端或音檔，但中文語音品質與可用性取決於瀏覽器及裝置。
