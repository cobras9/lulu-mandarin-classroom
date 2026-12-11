# 小光頭華語教室｜右側直式注音更新包

保留原本的 `assets/`、`content/`、`lessons/lesson-7/`、`lessons/lesson-8/` 架構，**不建立 readers 資料夾，也不覆蓋原有 index.html**。

## 檔案

- `lessons/lesson-7/reading.html`
- `lessons/lesson-8/reading.html`
- `assets/css/vertical.css`
- `assets/js/vertical.js`
- `content/lesson-7.json`
- `content/lesson-8.json`
- `sync_content.py`

## 加入原本課程頁面

在 `lessons/lesson-7/index.html` 與 `lessons/lesson-8/index.html` 各加入：

```html
<a href="./reading.html">📖 右側直式注音課文</a>
```

也可從網站根目錄的 `index.html` 連結：

```html
<a href="./lessons/lesson-7/reading.html">第七課課文</a>
<a href="./lessons/lesson-8/reading.html">第八課課文</a>
```

## 修改課文

編輯 `content/lesson-7.json` 或 `content/lesson-8.json` 的逐字 `characters` 資料後，在專案根目錄執行：

```bash
python3 sync_content.py
```

它會把 JSON 同步到 HTML，讓直接雙擊 `reading.html` 也能離線閱讀。

注意：這是**增量更新包**，請合併進現有 Repository，保留原本首頁和課程互動遊戲。上課前請核對多音字、輕聲和教材讀音。
