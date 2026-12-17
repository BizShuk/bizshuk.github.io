# 注記 `blockquote` / `.callout` — 補充提示

用途：作者自己的補充說明、生活對照、延伸提示、陷阱提醒。`<blockquote>` 為預設；需要 `div` 容器（內含標題、清單）時用 `.callout`。

```css
blockquote,
.callout {
    border-left: 3px solid var(--accent);
    background: #faf8f3;
    border-radius: 0 8px 8px 0;
    color: var(--ink);
}
```

- 範例：`pkg/notes/**`、`pkg/skincare/**`、`pkg/career-roadmap/**`、`pkg/resume/jd/**`、`pkg/articles/human-30-a-map-to-reach-the-top-1.html`（`.callout`）。
- 取代的舊名稱：`.callout-card`、`.example-box`、橘色 `.note-box`。
- 禁止 `--link` 藍色左條（舊 Markdown 轉出頁的 `3px solid var(--link)` + `#f9f8f4` 已全部移除）。
