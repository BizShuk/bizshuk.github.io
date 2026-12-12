# caveman

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/JuliusBrussee/caveman |
| Type | `skill` |
| Author / License | Julius Brussee (`JuliusBrussee`) / `Apache-2.0` (`Caveman 3.0.0` 起由 MIT 重新授權為 Apache-2.0) |
| Stats | 126,000 stars (`126k`), 7,400 forks (`7.4k`), `v5.1.0` (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 透過精簡「穴居人語氣」輸出與本機 Proxy (`trim-2` / `Blocks` / `Auto`) 雙軌削減 Coding Agent Token 與費用的 Skill + 代理工具 |

## 摘要 (Summary)

`JuliusBrussee/caveman` (`126k` stars, Apache-2.0) 從早期「叫 AI 用穴居人極簡語氣省輸出 Token」的迷因 Skill, 演進到 v5 的「**Skill + 本機 Proxy (`Node.js 22.13+`)**」雙層架構: 除了不損及程式碼品質的精簡回覆外, 更透過本機代理壓縮舊的工具輸出 (`trim-2`, 自測省 `42.9%` 會話成本與 `57.2%` cache writes), 重複利用執行腳本 (`Blocks`) 與自動依難度路由模型 (`Auto`). 最大優勢是**實證導向且可逆** (原始輸出全保留本機可隨時取回, 且依 Adobe/JetBrains 研究絕不壓縮使用者輸入 prompt); 最大限制是若付費方案採「按請求計次」(如 GitHub Copilot) 則省輸出無感, 且 `/caveman` 規則本身會佔用約 `1,160` input tokens. 適合`按 Token / 用量計費的 Claude Code / Codex / Gemini CLI 重度使用者` (`建議採用`; 可先裝純 Skill 版試用, 進階再掛本機 Proxy).

## 它是什麼 (What is it)

分為「純 Skill 規則層」與「本機 Proxy 省費引擎」兩部分, 共 6 大可獨立開關的模組:

| 模組 / 模式 | 運作方式 | 實測 / 官方宣稱效果 |
| --- | --- | --- |
| `/caveman` & `/ultracave` (Skill) | 強制自然語言回覆去掉客套與冗詞, 程式碼與工具呼叫保持完整 | 8 個模型實測成本降 `1.4x–2.4x`, Elasticsearch MCP 場景少 `63.6%` 回覆 token |
| `trim-2` (Local Proxy) | 依問題保留必要行數, 摺疊舊的工具輸出並保留本機原檔供隨時取回 | 32 任務實測 (`Sonnet 5.5`, 32/32 通過): 會話便宜 `42.9%`, 少 `16.3%` input tokens |
| `Blocks` (Code Mode) | 讓 Agent 保留並重跑自己寫過的腳本, 減少重複生成 | 單次測試從 `397 -> 76` tokens |
| `Auto` (Model Router) | 依任務難度自動切換大小模型與 reasoning effort (需免費帳號) | 85 任務暫測成本為 Opus xhigh 的 `0.46x` (官方註明品質差距尚未完全驗證) |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| Token 節省實效與品質守恆 | 不碰使用者 prompt, 不壓縮程式碼; 原文全留本機可還原 | 規則自身消耗 ~`1,160` input tokens; 按次計費工具省不到錢 | 長工作流搭配 Proxy 省費極有感 |
| 安全與隱私邊界 | 本機 Proxy 跑在自己的機器, 用自己的 Key / Pro/Max 登入 | `Auto` 模式需註冊免費帳號; `未 clone 原始碼逐行檢視` Proxy 網路實作 | 純 Skill 零外連; Proxy 除 Auto 外皆本機 |
| 跨 Agent 相容性 | 支援 Claude Code, Codex, Gemini CLI, OpenCode 等 30+ Agent | Proxy 需 `Node.js 22.13+` 版本較新 | 純 Skill 零門檻, Proxy 門檻中等 |
| 實證透明度 | 官方坦承「Be concise」已能解決大部分冗贅, 並標註 `Auto` 品質未定 | 部分 3.1.0 基準尚未於 5.x 重跑; 個別場景可能降低可讀性 | 在效能吹捧風氣中難得誠實 |

### Token 節省實效與品質守恆

- 證據: GitHub README (2026-12-12) 引用 Adobe 與 JetBrains 研究說明「壓縮使用者 prompt 會降低回答品質, 且 Agent 會話多數 Token 花在讀檔與工具輸出」, 因此 v5 重點轉向 Proxy `trim-2` 壓縮工具輸出.
- 優勢: 在維持 32/32 任務通過率下實質削減 cache write 與輸入膨脹, 且不犧牲程式碼準確度.
- 劣勢: 極短的單次問答載入 `1,160` token 規則反而可能不划算 (`推論`).
- 結論: `重度長對話開發必備的省錢外掛`.

### 實證透明度

- 證據: README (2026-12-12) 直接寫出「"Be concise" is the real baseline; new models already know it」「quality gap unresolved」並連結「Every case where caveman loses」.
- 優勢: 幫助使用者清楚判斷何時該開 `/caveman`、何時該 `stop caveman` 切回正常詳細說明 (例如教學或架構深度討論).
- 劣勢: 穴居人語氣在需要向非技術人員複製貼上解釋時不適用 (`推論`).
- 結論: 工具定位極為清醒且實用.

## 細節 (Details)

- **純 Skill 安裝 (免本機 Proxy)**:
  ```sh
  npx skills add JuliusBrussee/caveman -g
  # 或 Claude Code Plugin (自動套用互動 session 與 subagents)
  claude plugin marketplace add JuliusBrussee/caveman
  claude plugin install caveman@caveman
  ```
- **Gemini CLI**: `gemini extensions install https://github.com/JuliusBrussee/caveman`
- **常用控制**: 輸入 `/caveman` 啟用, 說 `stop caveman` 恢復正常; Proxy 模式用 `caveman status` / `caveman off browse` 開關模組.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [tokscale](../usage/tokscale.md) / [ccusage](../usage/ccusage.md) — 監控 Token 用量與花費的工具, 可搭配驗證省費效果
- [GitHub Repository: JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)
