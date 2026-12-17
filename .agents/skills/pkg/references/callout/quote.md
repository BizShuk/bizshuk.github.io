# 引用 `.article-content blockquote` — 他人原文

用途：引用原作者或第三方原句，搭配 `<cite>` 標出處。一律使用 `<blockquote>` 元素，不用 `div`。

```css
.article-content blockquote {
    background: #faf8f3;
    border-left: 3px solid var(--ink);
    border-radius: 0 8px 8px 0;
}
.article-content blockquote cite {
    color: var(--muted);
    font-weight: 600;
}
```

- 深色 `--ink` 左條用來區分「他人原文」與「作者注記」（橘色 `--accent`）。
- 範例：`pkg/articles/8-rules-of-life.html`、`pkg/projects/bytedance/global-process-engine.html`。
- 取代的舊名稱：`.quote-box`、`.highlight-quote`。
