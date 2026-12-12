# Text Anti-Slop Writing Assistant（MCP Market / emraher）

## Brief and link

- **完整連結**: <https://mcpmarket.com/tools/skills/text-anti-slop-writing-assistant>
- **內容簡介**: MCP Market 上架的 agent skill, 作者 `emraher`, 標示 MIT, 定位為技術文件與專業寫作 (README, 技術部落格, guide, docstring) 的品質協調者: 移除 AI filler, 套用 Strunk `The Elements of Style` 原則, 再加入人類語氣. 頁面列出的來源 repo `emraher/eerskills` 在 2026-12-03 以 `gh api` 與 `git clone` 查詢皆回 404 (已刪除或轉私有), 因此本筆記只依 MCP Market 頁面文字整理, 無法驗證 `SKILL.md` 與 script 內容.
- **判斷**: `不採用` (無法取得原始碼, 不能審查也不能安裝); 同類需求改看 [no-ai-slop](no-ai-slop.md) 或 [anti-slop (elithrar)](anti-slop.md).

## Keypoints

- **頁面 metadata** (2026-12-03 via `web-fetch`):
  - 分類: Developer Tools, Learning & Documentation, Content Management
  - License: MIT; GitHub stars 欄位顯示 0; 下載數與最後更新日未顯示
  - 安裝指令: `npx skillfish add emraher/eerskills anti-slop` (來源 repo 404, 指令推定無法執行, `推論`)
- **三層品質機制** (頁面 About 段落):
  - Pattern Removal: 移除 AI 常用詞與片語, 例如 "delve", "leverage", "landscape", "in today's fast-paced landscape", 以及過多的 meta-commentary
  - Strunk's Principles: 主動語態, 具體語言
  - Human Voice: 以 personality injection 變化句子節奏, 加入專業觀點
- **量化評分**: 頁面稱附有 slop-detection scripts 做量化評分; script 內容 `未知`.
- **適用範圍**: FAQ 說明針對技術與專業寫作最佳化, 不適用創意寫作.
- **作者脈絡**: `emraher` 的公開 repo 以 R 套件與學術工作流為主 (例如 `claude-code-my-workflow`: LaTeX/Beamer + R 的學術 Claude Code 範本); `emraher/claude-skills` 公開 repo 只有 `writing-tidyverse-r` skill, 未見 anti-slop (2026-12-03 via GitHub API).
- **與同類差異**: 以 Strunk 規則為核心是本條目獨有的主張; 其他 writing skill 多以 Wikipedia `Signs of AI writing` ([humanizer](humanizer.md)) 或 Orwell 六規則 ([slopkit](slopkit.md) 的 `slopbeth`) 為基礎.

## References

- [MCP Market: Text Anti-Slop Writing Assistant](https://mcpmarket.com/tools/skills/text-anti-slop-writing-assistant)
- [emraher/eerskills](https://github.com/emraher/eerskills) — 頁面列出的來源 repo, 2026-12-03 回 404
- [emraher GitHub profile](https://github.com/emraher)
- 同目錄筆記: [humanizer](humanizer.md), [no-ai-slop](no-ai-slop.md), [slopkit](slopkit.md), [soundshuman](soundshuman.md), [humanizer-skill (Aboudjem)](humanizer-skill.md), [stop-slop](stop-slop.md), [skill-deslop](skill-deslop.md), [anti-ai-slop-writing](anti-ai-slop-writing.md), [anti-slop (elithrar)](anti-slop.md), [unslop (mshumer)](unslop.md)
