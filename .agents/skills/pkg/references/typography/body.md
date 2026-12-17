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
code {
    font-size: 0.88em;
    background: var(--code-bg);
    padding: 0.15em 0.4em;
    border-radius: 4px;
}
```

- 字族順序固定：`Noto Sans TC` 排在 `PingFang TC` / `Segoe UI` 之前，確保中文走 Noto Sans TC。
- `line-height` 一律 `1.8`；表格、側欄等密集區塊可在該區塊內另設，不改 `body`。
- 本文字級沿用瀏覽器預設 `16px`。
- 強調：`strong` 只用 `font-weight: 700`，不加底色；需要螢光筆效果時才用 `<mark>`（`background: var(--warn-bg)`）。
- inline `code` 不加黃底，也不另設灰階文字色（舊 coding 頁的 `#f1efe9` / `#20303c` / `0.84em` 已移除）。
- 數學式（KaTeX）保留 KaTeX 自帶字型與預設字級，不強制與本文等高。
