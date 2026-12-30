---
name: blog
description: >
    Use when creating, updating, or indexing original personal blog posts
    under pkg/blog/. Triggers on: "pkg/blog", "pkg-blog", "blog post",
    "write a blog", "new blog post", "個人部落格", "原創文章", "新增部落格",
    "寫一篇 blog". Do NOT use for archived external essays (pkg/articles/),
    notes or tool evaluations (pkg/notes/), text-podcast episodes
    (pkg/conversation/), or social media drafts (.post.md).
---

# Blog (`pkg/blog/`)

> **共用規範**: 所有 `pkg/*/` 頁面的靜態 HTML, CSS tokens, 圖片政策, 索引同步與逐行雙語切換格式, 一律參照 [pkg/SKILL.md](../pkg/SKILL.md).

原創個人部落格文章 (Original personal blog posts written by Shuk). 每篇為獨立靜態 HTML, 強制中英逐行雙語對照, 預設顯示繁體中文.

## 位置與概覽 (Where to Find)

- 根目錄: `/Users/shuk/projects/product/bizshuk.github.io/pkg/blog/`
- 總覽頁: [pkg/blog/index.html](../../../pkg/blog/index.html)
- 結構範本: [references/post-template.html](references/post-template.html)

## 範圍界線 (Scope Guard)

動手前先確認內容歸屬, 避免放錯目錄:

| 目錄 / Skill | 收錄內容 |
| --- | --- |
| `pkg/blog/` (本 skill) | Shuk 撰寫的原創部落格文章, 強制中英逐行雙語 |
| `pkg/articles/` (`pkg-articles`) | 外部經典長文的完整翻譯與收藏, 須附 `PRIMARY` 來源 |
| `pkg/notes/` (`pkg-notes`) | 閱讀摘要, 外部專案與工具評估, 片單 / 清單 |
| `pkg/conversation/` (`pkg-conversation`) | 文字 Podcast 對話主題與討論問題 |
| `.post.md` (`post`) | 從既有頁面改寫出的社群貼文或 Substack / Medium 草稿 |

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/blog/
├── index.html                        # 文章列表, 關鍵字搜尋與雙語切換
└── posts/
    └── YYYY-MM-DD-<slug>.html        # 單篇文章 (日期排序, slug 為英文 kebab-case)
```

- **檔名**: `YYYY-MM-DD-<slug>.html`, 日期為發布/建立日, `<slug>` 採小寫英文 kebab-case. 同一篇文章更新內容時直接修改原檔, 不另建新日期副本.
- **樣式與腳本**: 依序引入 `../../../assets/css/article.css`, `../../../assets/css/lang-switch.css`, `../../../assets/css/blog-post.css`, 並於 `</body>` 前載入 `<script src="../../../assets/js/lang-switch.js" defer></script>`. 頁內不寫 `<style>`, 不重複宣告 `:root` 色票.

## 強制逐行雙語規範 (Mandatory Bilingual Contract)

每篇 `pkg/blog/posts/*.html` **必須同時包含繁體中文與英文**, 無例外:

- `<body>` 預設帶 `class="lang-zh"` (無 JS 時仍顯示繁體中文).
- `.topbar` 內必放 `.lang-switch` 按鈕組 (`zh` / `en` / `both`), 使用共用 `lang-switch.css` 與 `lang-switch.js`.
- 每個標題 (`h1`–`h3`), 段落 (`<p>`), 清單項目 (`<li>`), 表格儲存格 (`<th>`/`<td>`), 引言 (`<blockquote>`) 與 `.lead` 內, **逐行成對**放置 `<span data-lang="zh">...</span>` 與 `<span data-lang="en">...</span>`.
- **語言中立元素** (`<pre><code>`, `<figure>`, 純數字/代碼表格儲存格, 日期) 保留單一共享元素, 不重複撰寫.
- 英文版依語意自然重寫, 不逐字硬翻; 繁中版採繁體中文 + 關鍵 English terminology.
- **禁止**:
  - 禁止產出單語文章, 不得寫「英文待補」或先交中文版占位.
  - 禁止把整篇拆成兩大塊 `<div data-lang="zh">` 與 `<div data-lang="en">`.

## 文章頁結構 (Post Structure)

以 [references/post-template.html](references/post-template.html) 為骨架, 依序包含:

1. `<head>`: `<meta name="viewport">`, `<meta name="referrer" content="no-referrer" />`, `<meta name="description">` (中英簡述), `<title>` (`<中文標題> — Blog`), Google Fonts, 三份共用 CSS.
2. `.topbar`: 返回 `../index.html` 連結, `.lang-switch` (`中文` / `EN` / `雙語`), 發布日期 (`YYYY-MM-DD`).
3. `.post-meta`: 發布日期 (`YYYY-MM-DD`) 與 1–3 個 `.post-tag` 標籤.
4. `<h1>`: 雙語標題.
5. `.lead`: 雙語 1–2 句開場摘要 (核心觀點或寫這篇的理由).
6. 正文區塊: `<h2>`, `<p>`, `<ul>`/`<ol>`, `<blockquote>`, `<pre><code>`, `<figure>` (選填; 有圖時圖片存於本地 `assets/images/`).
7. `.post-footer`: 返回 `../index.html` 與 `Portfolio` (`../../../index.html`), 以及 `created time: YYYY-MM-DD`.

## 內容規則 (Content Rules)

- 只寫使用者提供或有明確依據的內容; 引用外部文章, 數據或觀點時, 附完整 `https://` URL 並加 `target="_blank" rel="noopener noreferrer"`.
- 不虛構數據, 引言, 參考連結或個人經歷; 推論明確標示.
- 頁面公開: 不寫入個資, 聯絡方式, 面談逐字稿或敏感資訊 (見 `AGENTS.md` 的 Interview notes).

## 建立與更新流程 (Create / Update)

1. 確認內容屬於原創文章 (對照 Scope Guard); 先檢查 `pkg/blog/posts/` 是否已有相同主題, 有則更新原檔.
2. 依 [references/post-template.html](references/post-template.html) 建立 `pkg/blog/posts/YYYY-MM-DD-<slug>.html`, 逐行補齊 `zh` 與 `en`.
3. 在 `pkg/blog/index.html` 的 `#posts` **最上方**加入卡片 (新到舊), 日期, 標籤, 雙語標題, `.lead` 與文章頁一致, 並更新空狀態文字顯示邏輯 (若有卡片則自動隱藏 `#empty`):

    ```html
    <article class="post-card" data-search="YYYY-MM-DD <中文關鍵字> <english keywords> <tags>">
      <div class="post-meta">
        <span><YYYY-MM-DD></span>
        <span class="post-tag"><Tag></span>
      </div>
      <h2 class="post-title">
        <a href="posts/YYYY-MM-DD-<slug>.html">
          <span data-lang="zh"><中文標題></span>
          <span data-lang="en"><English Title></span>
        </a>
      </h2>
      <p class="post-desc">
        <span data-lang="zh"><與文章頁 .lead 中文相同></span>
        <span data-lang="en"><Same as article .lead in English></span>
      </p>
    </article>
    ```

4. 執行下方驗證項目.

## 交付前驗證 (Verification)

1. **必要標籤與路徑**:
   - 含 `<meta name="referrer" content="no-referrer" />` 與 `lang-zh` 預設 class.
   - 三份 CSS 與 `lang-switch.js` 相對路徑可解析 (`test -f "$(dirname <file>)/<href>"`).
2. **雙語成對檢查**: 確認 `data-lang="zh"` 與 `data-lang="en"` 數量相等且大於 0, 且不存在包裹整篇內文的 `<div data-lang="zh">` / `<div data-lang="en">`.
3. **索引與瀏覽器確認**: 開啟 `pkg/blog/index.html`, 確認新卡片顯示在最上方, 搜尋關鍵字可過濾, 點入文章後切換 `中文` / `EN` / `雙語` 三模式正常, 並可返回列表.

## 常見錯誤 (Common Mistakes)

| 錯誤 | 修正 |
| --- | --- |
| 只寫中文或留「EN TODO」占位 | 本目錄強制逐行雙語, 交付前兩語都須完整 |
| 把整篇包成兩塊 `<div data-lang>` | 逐行在 `h1`–`h3`, `p`, `li`, `td`, `blockquote` 內成對放 `<span data-lang>` |
| 把外部翻譯長文放進 `pkg/blog/` | 外部長文收藏歸 `pkg/articles/` (`pkg-articles`) |
| 檔名漏掉 `YYYY-MM-DD-` 前綴 | 一律使用 `pkg/blog/posts/YYYY-MM-DD-<slug>.html` |
| 在文章頁內寫 `<style>` 或重宣告 `:root` | 共用樣式由 `article.css` / `lang-switch.css` / `blog-post.css` 提供 |
| 新增文章後忘記更新 `pkg/blog/index.html` | 同步在 `#posts` 最上方新增 `.post-card` |
