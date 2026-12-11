# 小光頭華語教室：第八課網站更新包

## 更新內容
- `lessons/lesson-8/index.html`：第八課三堂互動課程
- `assets/css/lesson-8.css`：相對路徑樣式
- `assets/js/lesson-8.js`：相對路徑互動功能
- `index.html`：示範首頁，已加入第八課連結

如果你原本首頁已經客製化，**不要直接覆蓋根目錄 `index.html`**，只要將第八課原本「準備中」按鈕改為：

```html
<a href="./lessons/lesson-8/">進入第八課 →</a>
```

其他三個檔案依照目錄結構複製即可。沒有外部 CDN、絕對路徑或建置需求。

在 GitHub Pages 上，確保這些檔案已經合併到 Pages 使用的分支（例如 `main`）。
