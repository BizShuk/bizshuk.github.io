# pkg/articles — 跨視角深度文章庫

此目錄收錄來自不同領域與視角（心理學、系統思維、工程架構、商業與決策等）的重要長文。

## 預設呈現規範 (Conventions)

寫入或維護此目錄下的文章時，遵循 [.agents/skills/pkg-articles/SKILL.md](../../.agents/skills/pkg-articles/SKILL.md)（僅限 `pkg/articles/` 使用）：

- **預設格式**：以靜態 `.html` 頁面呈現（範本見 [.agents/skills/pkg-articles/references/article-template.html](../../.agents/skills/pkg-articles/references/article-template.html)），直接開啟即可閱讀，不依賴 build step 或後端。
- **預設語系**：標題（`title`）、摘要（`summary`）、內文（`content`）預設皆以**繁體中文**顯示（`<body class="lang-zh">`），並可附帶原文與雙語對照切換。
- **必要結構**：
  1. `Title` — **文章類型標籤**、視角標籤、中文標題與原文標題、作者、發布日期
  2. `Summary` — 核心摘要與關鍵洞察（預設繁體中文）
  3. `Content` — 完整文章內容（預設繁體中文）
  4. `References` — 參考資料，**必須包含原始來源（Original Source）連結**及文內引用資源
- **列表索引**：所有文章皆登錄於 [index.html](index.html)，支援依文章類型、視角標籤篩選與關鍵字搜尋。

## 目錄內容

- [index.html](index.html) — 文章總覽與類型 / 視角篩選列表頁
- [how-to-get-dangerously-good-with-ai-agents.html](how-to-get-dangerously-good-with-ai-agents.html) — GREG ISENBERG (`@gregisenberg`)《How to get dangerously good with AI agents (Claude, Grok Bot, Gemini etc)》
- [how-to-fix-your-entire-life-in-1-day.html](how-to-fix-your-entire-life-in-1-day.html) — DAN KOE (`@thedankoe`)《How to fix your entire life in 1 day》
