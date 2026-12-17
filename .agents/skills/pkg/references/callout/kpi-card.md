# `.kpi-card` — 量化指標卡

用途：數字成果、效能指標（延遲、吞吐量、成本）。

```css
.kpi-card {
    background: #faf8f3;
    border: 1px solid var(--line);
    border-top: 3px solid var(--accent);
    border-radius: 10px;
}
```

- 唯一使用「上條」的樣式；其餘 callout 都是左條。
- `.kpi-label` / `.kpi-sub` 屬後設資訊，可用 `var(--muted)`；數值用 `var(--ink)`。
- 範例：`pkg/projects/bytedance/logv2-optimisation.html`。
