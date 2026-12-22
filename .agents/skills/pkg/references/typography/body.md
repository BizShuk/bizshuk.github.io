# Body Text

```css
body {
    font-family: "Montserrat", "Noto Sans TC", "PingFang TC", "Segoe UI", sans-serif;
    color: var(--ink);
    line-height: 1.8;
}
code, pre {
    font-family: "JetBrains Mono", monospace;
}
code, mark {
    background: var(--term-bg);
    color: var(--term-ink);
    padding: 0.15em 0.4em;
    border-radius: 4px;
}
code {
    font-size: 0.88em;
}
pre code {
    background: none;
    padding: 0;
    color: inherit;
}
.code-body pre {
    line-height: 1;
    padding: 0.65rem 0.85rem;
}
```

- 字族順序固定：`Noto Sans TC` 排在 `PingFang TC` / `Segoe UI` 之前，確保中文走 Noto Sans TC。
- `line-height` 一律 `1.8`；表格、側欄等密集區塊可在該區塊內另設，不改 `body`。
- 解答 / 實作程式碼區塊（`.code-body pre`）採高密度排版：`line-height: 1`、`padding: 0.65rem 0.85rem`。
- 靜態手寫頁面的 Go 程式碼高亮：執行 `python3 pkg/coding/scripts/highlight_go.py <html_file>` 自動注入 `.go-hl` 色票 CSS（對齊 `tokens.md`）並以 Pygments 著色，可重複執行。
- 本文字級沿用瀏覽器預設 `16px`。
- 字級階層 (type scale), 各樣式表一律對齊, 不另創中間值:

    | 層級 | 字級 | 適用 |
    | --- | --- | --- |
    | 本文 | `1rem` | `p`, `li`, `.subtitle`, 頁內說明框 (`.def-meta`, `blockquote`) |
    | 次要 | `0.88rem` | 表格, breadcrumb, topbar, footer, `.muted-note` 等附註 |
    | 控制項 | `0.82rem` / `500` | `.pill-link`, `.code-tab`, 篩選按鈕, `select`, `input` |
    | 標籤 | `0.75rem` | `.badge`, `.tag-pill`, 大寫表頭 `th`, `.code-toolbar`, `.copy-btn`, `.field-label`, 編號 |
    | inline `code` | `0.88em` | 隨所在文字縮放, `padding: 0.15em 0.4em` |
    | `pre` | `0.84rem` / `1.55` | 程式碼區塊, `.code-body pre`, 程式碼輸入 `textarea`, 字族 `JetBrains Mono`; `pre code` 設 `font-size: inherit` |
    | 標題 | `h1 1.65rem` (文章頁 `1.85rem`), `h2 1.32rem`, `h3 1.1rem`, `h4 1rem` | 卡片內與框內標題也取 `h3` 級 |
- 強調：`strong` 只用 `font-weight: 700`，不加底色；需要螢光筆效果時才用 `<mark>`。
- 關鍵字 / 術語 (keyword / term)：inline `code`、`mark`、coding 定義頁的 `.def-section strong` 與複雜度 `.cx-item code` 一律淺黃底 `var(--term-bg)` + 黑字 `var(--term-ink)`；不再使用 `--code-bg` 米色、`#f1efe9` 灰底或 `--ink` 文字色。
- `pre code` 必須重設 `background: none; color: inherit;`，程式碼區塊不套黃底，深色 `pre` 也維持原文字色。
- 數學式（KaTeX）保留 KaTeX 自帶字型與預設字級，不強制與本文等高。
