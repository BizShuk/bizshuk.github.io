# Headings

```css
h1, h2, h3, h4 {
    font-family: "Noto Serif TC", "Noto Sans TC", serif;
    color: var(--ink);
}
h2 {
    font-size: 1.32rem;
    line-height: 1.4;
    border-bottom: 1px solid var(--line);
    padding-bottom: 0.3rem;
}
h3 {
    font-size: 1.1rem;
    font-weight: 600;
}
.summary-box h2 {
    border: 0;
}
```

- 標題一律襯線體 Noto Serif TC；不得沿用本文 Montserrat。
- `h2` 底線固定 `1px solid var(--line)`；位於 `.summary-box` 內時取消。
- 雙語模式的次要語系標題縮小為 `0.78em`、`font-weight: 500`（見 `SKILL.md` §3）。
