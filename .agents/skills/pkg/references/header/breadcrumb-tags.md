# Breadcrumb & Header Tags

基準頁：`pkg/articles/decision-dimensions-air-defense-optimization.html`

## Breadcrumb

### 結構

```html
<header class="topbar">
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="../../index.html">Portfolio</a>
    <span class="sep">/</span>
    <a href="../index.html">skincare</a>
    <span class="sep">/</span>
    <strong>current-page</strong>
  </nav>
  <div class="nav-links">…</div> <!-- 選用 -->
</header>
```

- 第一層一律 `Portfolio` (站台根 `index.html`), 之後每層祖先目錄各一個連結, 最後一層是目前頁面的 `<strong>`。
- 中間層只列有 `index.html` 的目錄頁; 不列 query 篩選連結 (如 `index.html?cat=serum`), 也不列沒有頁面的目錄。
- 右側 `.nav-links` 只放 breadcrumb 沒有的目的地 (例如 `Routine`、外部來源 ↗); 禁止重複 breadcrumb 已有的連結, 禁止連到不存在的檔案。

### 樣式

```css
.topbar { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem 1.25rem; padding-bottom: 1rem; border-bottom: 1px solid var(--line); margin-bottom: 1.5rem; color: var(--muted); }
.breadcrumb { display: flex; flex-wrap: wrap; align-items: center; gap: 0.4rem; font-size: 0.88rem; font-weight: 500; }
.breadcrumb .sep { color: #b0b8c0; }
.breadcrumb strong { color: var(--ink); font-weight: 600; }
```

- 字級與字重對齊基準頁 `.nav-links` (`0.88rem` / 500); 連結沿用 `var(--link)`, 中間層純文字繼承 `var(--muted)`。
- `.pill-link` 等右側按鈕維持自身字級 (`0.8rem`), 不受 breadcrumb 規則影響。
- 產生器 (`pkg/coding/scripts/*.py`) 與 skill template 內的 CSS 必須同步, 避免重新產出時被蓋回。

## 標題上方多色 Tag

`h1` 正上方的分類 / 狀態標籤一律用實心多色 pill，無邊框：

```css
.tag { display: inline-block; font-size: 0.75rem; font-weight: 600; padding: 0.18rem 0.6rem; border-radius: 999px; }
```

| 角色 | 底色 / 字色 | articles class | skincare class |
| --- | --- | --- | --- |
| 類型 / 分類 (第一個) | `var(--ink)` / `#ffffff` | `.tag.type-tag` | `.badge` |
| 主題重點 / 願望清單 | `var(--accent-bg)` / `var(--accent)` | `.tag.accent` | `.badge-wishlist` |
| 一般主題 / 使用中 | `var(--ok-bg)` / `var(--ok)` | `.tag` | `.badge-active` |
| 備用 | `var(--info-bg)` / `var(--info)` | - | `.badge-standby` |
| 計劃 | `var(--warn-bg)` / `var(--warn)` | - | `.badge-plan` |

- 容器 (`.perspectives` / `.doc-meta`)：`gap: 0.45rem; margin-bottom: 0.85rem;`。
