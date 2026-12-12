# Claude-BugHunter

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/elementalsouls/Claude-BugHunter |
| Type | `skill` |
| Author / License | `elementalsouls` / `未知` (未於檢索片段確認 LICENSE 類型, `未 clone 原始碼逐行檢視`) |
| Stats | 37,700 stars (`37.7k`), 3,500 forks (`3.5k`) (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | 專為合法授權漏洞賞金 (Bug Bounty) 與外部紅隊測試設計的 Claude Code 技能包, 內含 85 個 skills, 16 個指令與 681 個已公開漏洞報告模式 |

## 摘要 (Summary)

`elementalsouls/Claude-BugHunter` (`37.7k` stars) 是一套聚焦於「外部攻擊面 (External Attack Surface)」的自動化漏洞獵捕與報告套件, 整合了 `85` 個依主題自動載入的 skills, `16` 個斜線指令 (`/hunt` 等), 以及跨 `24` 種核心漏洞類型的 `681` 個公開揭露報告模式 (其中 `633` 筆具獨立引用可稽核), 並可選配 Burp MCP 與 HackerOne MCP. 最大優勢是內建程式化的授權範圍檢查 (Scope enforcement) 與「7-Question Gate」提交前過濾, 避免誤打目標外資產或交出垃圾報告; 最大限制是明確**排除內網 AD 橫向移動, C2 免殺與二進位漏洞**, 且實戰時需注意模型安全分類器對攻擊性語境的誤判 (官方建議明確宣告合法授權框架或加入 CVP). 適合`從事授權 Bug Bounty 或外部滲透測試的資安人員` (`有條件採用`; 自有專案白箱程式碼審查建議改用 `security-audit-skill`).

## 它是什麼 (What is it)

將外部賞金獵人經驗固化成 6 階段非線性工作流 (`recon -> map & rank -> hunt -> validate -> report`), 透過 `SKILL.md` 自動觸發與 `cbh` CLI 管理專案狀態:

| 組成部分 | 數量 / 內容 | 說明 |
| --- | --- | --- |
| Hunt 漏洞分類 Skills | 58 個 | 涵蓋 XSS, SQLi, SSRF, IDOR, LFI, SSTI, XXE, CSRF, CORS, SharePoint, ASP.NET/NTLM 等 24 大類 |
| Recon, 報告與方法論 Skills | 27 個 | 包含 `web2-recon`, `offensive-osint`, `triage-validation`, `evidence-hygiene`, `report-writing`, `bugcrowd-reporting` |
| 歷史報告模式庫 | 681 筆 (633 筆可溯源) | 從公開揭露漏洞報告提煉實戰檢測模式, 搭配企業身分與基礎設施攻擊矩陣 |
| 整合介面 | `cbh` CLI + HackerOne MCP + Burp MCP | 支援公開範圍/重複單查詢 (免帳密) 或私有專案讀取 (需 HackerOne API) |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 實戰深度與報告品質 | 681 筆真實報告模式 + 7-Question Gate 嚴控重複與無效回報 | `未 clone 原始碼逐行檢視` 模式庫與 `cbh` 範圍鎖定腳本細節 | 比泛用型資安 prompt 更貼近賞金實戰 |
| 合規邊界與模型分類器風險 | 程式碼強制檢查 Scope; 明確排除 C2/免殺/內網橫移降低濫用風險 | 高機率觸發 LLM 內容安全攔截, 需清楚宣告合法授權或申請 CVP | 僅限明確取得授權的目標使用 |
| 跨 Agent 與安裝彈性 | 採標準 `SKILL.md`, 支援 Claude Code Plugin 與 Codex/OpenCode/Hermes/Antigravity | 全套 85 skills 自動載入可能增加複雜度 (建議透過 Plugin 命名空間管理) | 建議使用 `/plugin` 命名空間安裝 |
| 適用場景區分 | 專精外部黑箱/灰箱測試與 HackerOne/Bugcrowd 報告撰寫 | 不適用於自家原始碼白箱靜態稽核, 亦不涵蓋 iOS/硬體/二進位 | 定位清楚: 外部測試找 BugHunter, 內部查碼找 Cloudflare |

### 實戰深度與報告品質

- 證據: GitHub README (2026-12-12) 列出 58 個 Web 漏洞 hunt skills + 7 個 reporting/validation skills + 681 disclosed-report patterns, 並設 7-Question Gate 驗證影響力.
- 優勢: 強制要求證據衛生 (`evidence-hygiene`) 與可驗證 PoC, 符合賞金平台審核標準.
- 劣勢: `未 clone 原始碼逐行檢視` 633 筆引用的實際品質與更新年份.
- 結論: 外部紅隊與賞金獵人的高效率輔助武器.

### 合規邊界與模型分類器風險

- 證據: README `Out of scope` 與 `How it works` (2026-12-12) 明確指出系統已排除 AD/C2/Evasion, 且提醒勿刻意偽裝成防禦語境繞過分類器, `/hunt` 首輪即顯式宣告授權邊界.
- 優勢: 鼓勵負責任與授權範圍內的測試作業.
- 劣勢: 若未申請對應權限或未設好測試環境, 仍可能因安全護欄中斷任務 (`推論`).
- 結論: 必須搭配正式授權測試範圍 (`In-Scope`) 使用.

## 細節 (Details)

- **Claude Code Plugin 安裝 (推薦, 具 `claude-bughunter:` 命名空間)**:
  ```sh
  /plugin marketplace add elementalsouls/Claude-BugHunter
  /plugin install claude-bughunter@elementalsouls
  ```
- **跨 Agent 安裝 (含 Burp MCP 選配)**:
  ```sh
  bash scripts/install.sh --all --burp-mcp
  ```
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [security-audit-skill](security-audit-skill.md) — Cloudflare 開源的內部程式碼庫白箱多階段安全稽核 skill (與本專案外部測試互補)
- [GitHub Repository: elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter)
