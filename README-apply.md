# 小光頭華語教室｜右上角課文閱讀連結

這個更新包**不覆蓋原本的課程 index.html**，而是提供 `add_reading_links.py`，在既有的第七、八課教學頁右上角加入「📖 課文閱讀」。

## 使用

1. 解壓縮到現有 `lulu-mandarin-classroom` Repository 根目錄，保留資料夾結構。
2. 在根目錄執行：

```bash
python3 add_reading_links.py
```

3. 開啟 `lessons/lesson-7/index.html` 與 `lessons/lesson-8/index.html` 檢查右上角按鈕。

腳本會備份原有頁面為 `index.html.bak`，重複執行不會重複加入按鈕。

新增連結使用 `./reading.html`，指向各課的右側直式注音閱讀頁。CSS/JS 均為相對路徑。

如要更新課文，修改 `content/lesson-7.json` 或 `content/lesson-8.json`，再執行 `python3 sync_content.py`。
