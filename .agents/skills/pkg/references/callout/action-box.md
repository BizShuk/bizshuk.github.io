# `.action-box` — 行動建議 / 結論 / 練習

用途：讀者可以直接執行的建議、文章結論、實踐練習。

```css
.action-box {
    background: var(--ok-bg);
    border-left: 3px solid var(--ok);
    border-radius: 0 8px 8px 0;
}
.action-box strong {
    color: var(--ok);
}
```

- `.note-box`（綠色）為同義保留名稱，新頁面一律用 `.action-box`。
- 範例：`pkg/projects/bytedance/network-asyncrpc.html`、`pkg/articles/30-day-life-reset-11-steps.html`。
- 取代的舊名稱：綠色 `.callout`、`.conclusion-box`、`.practice-box`。
