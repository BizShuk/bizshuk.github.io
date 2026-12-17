# Text Color

基準頁：`pkg/articles/how-to-fix-your-entire-life-in-1-day.html`

| 文字類型 | 顏色 |
| --- | --- |
| 內容：段落、清單、表格、`h1`–`h4`、`.subtitle` / `.lead` / 卡片描述 / 摘要、所有 callout 內文、`blockquote`、inline `code` | `var(--ink)` |
| 後設資訊：`footer`、`.topbar` / breadcrumb、`.meta-bar`、`figcaption`、`cite`、按鈕、表格內 badge、雙語模式的次要語系 | `var(--muted)` |
| 連結 | `var(--link)`，hover `var(--link-hover)` |
| 標題上方多色 tag | 見 [breadcrumb-tags.md](../header/breadcrumb-tags.md) |
| callout 標題 / kicker | `var(--accent)`（`.action-box` 用 `var(--ok)`） |

- 判斷原則：讀者要「讀」的是內容 → `--ink`；只用來定位或標註的 → `--muted`。
- 禁止用 `var(--muted)` 或灰階色碼（如 `#3a4650`、`#6b7280`）寫內容文字。
- `.summary-box` 內的重點句（如口訣）：`color: var(--ink); font-weight: 600;`。
