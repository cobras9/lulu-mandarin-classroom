# 小光頭華語教室：可編輯注音課文更新包

## 這個版本解決什麼問題？

不必再進入長篇 JavaScript 修改課文。**只要編輯 `content/lesson-7.json` 或 `content/lesson-8.json`**，就可以修改說話者、課文和注音。這些檔案是唯一的課文來源。

## 如何安裝

把 ZIP 中的 `content/`、`assets/css/reader.css`、`assets/js/reader.js`、`lessons/lesson-7/reading.html`、`lessons/lesson-8/reading.html` 複製到你現有的 Repository，保留原本目錄結構。**不要刪除原本的 index.html、CSS 或 JS。**

在原本第七課 `lessons/lesson-7/index.html` 加入：

```html
<a href="./reading.html">📖 有注音的完整課文</a>
```

在原本第八課 `lessons/lesson-8/index.html` 加入相同連結：

```html
<a href="./reading.html">📖 有注音的完整課文</a>
```

如需在首頁增加入口，可使用：

```html
<a href="./lessons/lesson-7/reading.html">第七課課文</a>
<a href="./lessons/lesson-8/reading.html">第八課課文</a>
```

## 如何修改內容

例如 `content/lesson-8.json` 中：

```json
{
  "speaker": "心美",
  "text": "下課了，我們去教室外面玩吧！",
  "zhuyin": "ㄒㄧㄚˋ ㄎㄜˋ ㄌㄜ˙，ㄨㄛˇ ㄇㄣ˙ ㄑㄩˋ ㄐㄧㄠˋ ㄕˋ ㄨㄞˋ ㄇㄧㄢˋ ㄨㄢˊ ㄅㄚ˙！"
}
```

注意保留雙引號、逗號和 JSON 結構。可以用 VS Code 編輯。

## 本機預覽

由 Repository 根目錄執行：

```bash
python3 -m http.server 8000
```

打開：
- `http://localhost:8000/lessons/lesson-7/reading.html`
- `http://localhost:8000/lessons/lesson-8/reading.html`

**注意：** 因為瀏覽器對 `file://` 讀取 JSON 有安全限制，請用本機伺服器或 GitHub Pages，不要直接雙擊 reading.html。

## 設計說明

- 繁體中文＋橫式注音，支援顯示／隱藏、逐句聚焦與列印。
- 使用相對路徑，不需要 npm、React、CDN 或後端。
- 第七課原文末句的「妳媽媽」已改為「你媽媽」。
- 注音採句子／詞組對照，不是每個漢字上方的直式注音。上課前建議教師檢查多音字與當地教材的讀音慣例。
