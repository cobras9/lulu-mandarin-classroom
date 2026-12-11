# 🌈 Lulu Mandarin Classroom｜小光頭華語教室

為在紐西蘭成長的 **8–12 歲華裔兒童**設計的互動華語教學網站。

## 教學理念

**情境 → 說 → 玩 → 任務 → 回到課文 → 讀與寫**

每週一堂、每堂約 120 分鐘（包含 10–15 分鐘休息）。以故事、遊戲和生活情境鼓勵孩子開口，兼顧不同中文程度的學生。

## 課程

| 課程 | 主題 | 狀態 |
| --- | --- | --- |
| 第七課 | 東明生病了 | 課程入口已建立；需加入課程頁面 |
| 第八課 | 我們來玩吧 | 規劃中 |

## 專案結構

```text
lulu-mandarin-classroom/
├── index.html                 # 課程首頁（GitHub Pages 入口）
├── README.md                  # 專案說明
└── lessons/
    └── lesson-7/
        └── index.html         # 第七課互動教學頁（待加入）
```

> **注意：** 首頁的「進入第七課」按鈕預期指向 `lessons/lesson-7/index.html`。部署前請確認此檔案已存在，否則連結會出現 404。

## 本機預覽

可以直接以瀏覽器開啟根目錄的 `index.html`。若要以本機伺服器測試路徑：

```bash
python3 -m http.server 8000
```

接著開啟 `http://localhost:8000/`。

## GitHub Pages 部署

1. 將網站檔案提交並推送到 `feature/setting-up-index-for-all`。
2. 建立 Pull Request，合併到 `main`。
3. 在 GitHub Repository 的 **Settings → Pages** 選擇 **Deploy from a branch**。
4. 選擇 `main`、`/ (root)`，按 **Save**。
5. 確認 `index.html` 位於 `main` 根目錄。

網站網址通常是 `https://<username>.github.io/lulu-mandarin-classroom/`。

## 設計原則

- 繁體中文，逐步支援注音顯示／隱藏
- 手機、平板、電腦皆可瀏覽
- 無框架、無建置步驟，優先保持簡單
- 逐課新增內容，不影響首頁
- 避免在公開網站放置學生個人資料

## 下一步

- [ ] 將第七課互動教學網頁放到 `lessons/lesson-7/index.html`
- [ ] 加入第七課可列印教具卡下載
- [ ] 製作第八課三堂課的互動頁面
- [ ] 增加教師／學生模式
