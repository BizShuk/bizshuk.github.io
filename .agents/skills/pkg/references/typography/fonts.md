# Fonts

基準頁：`pkg/articles/how-to-make-your-posts-go-further-on-threads.html`

所有頁面載入同一組 Google Fonts（放在 `viewport` meta 之後）：

```html
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet" />
```

| 字型 | 用途 |
| --- | --- |
| Montserrat | 拉丁文本文 |
| Noto Sans TC | 中文本文 |
| Noto Serif TC | 標題 `h1`–`h4` |
| JetBrains Mono | `code` / `pre` |

- 不少載、不另加其他字族（豁免頁除外，見 `SKILL.md`）。
- 頁面產生器（如 `pkg/coding/scripts/*.py`、`pkg/resume/scripts/build_jd_index.py`）與 skill 模板必須輸出同一行連結。
