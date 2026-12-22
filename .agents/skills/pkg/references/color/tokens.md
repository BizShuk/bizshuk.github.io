# Color Tokens

由 `assets/css/` 共用樣式表於 `:root` 宣告，頁面不重複宣告；新增樣式表時值固定如下：

```css
:root {
    --bg: #f7f6f2;      /* 頁面底色 */
    --card: #ffffff;    /* 主卡片 */
    --ink: #1f2933;     /* 內容文字 */
    --muted: #5c6b76;   /* 後設資訊文字 */
    --line: #e6e2d8;    /* 框線 / 分隔線 */
    --header: #f3f1eb;  /* 表頭 */
    --code-bg: #f3f1eb; /* pre 區塊 / 表頭底色 */
    --term-bg: #fef6dc; /* keyword / term 底色 (inline code, mark) */
    --term-ink: #000000; /* keyword / term 文字 */
    --link: #1a5f8a;
    --link-hover: #0f3f5c;
    --accent: #c45c26;  /* 區塊強調 */
    --ok: #256d4f;      /* .action-box */
    --ok-bg: #eaf4ec;
}
```

- 區塊框底色固定 `#faf8f3`（暖紙淺底）。
- 使用任一 [callout](../callout/) 樣式的頁面必須宣告 `--accent`。
- `--link` 只給連結文字與按鈕 hover，不作區塊左條色。
- 禁止黃底 `--warn-bg` 區塊框與寫死色碼取代 token；淺黃底只用於行內關鍵字 / 術語 (`--term-bg`)。
