# gstack

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/garrytan/gstack |
| Type | `skill` |
| Author / License | Garry Tan (`garrytan`, Y Combinator CEO) / `MIT` (部分檔案衍生自 `Apache-2.0`, 詳見 `NOTICE.md`) |
| Stats | 144,000 stars (`144k`), 21,300 forks (`21.3k`) (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | Garry Tan 打造的工程 Sprint 技能包與安全護欄系統, 結合規劃, 程式碼審查, 瀏覽器 QA, 危險指令攔截 Hook 與具證據的 PR 流程 |

## 摘要 (Summary)

`garrytan/gstack` (`144k` stars) 把 AI 開發流程視為一場完整的工程 Sprint (`think -> plan -> build -> review -> test -> ship -> reflect`), 不只提供 `/office-hours`, `/autoplan`, `/review`, `/qa`, `/ci-audit` 等技能, 更內建**危險指令攔截 Hook (`guard` / `freeze`)** 與專屬無頭瀏覽器來驗證 PR 附帶真實證據. 最大優勢是「強制安全護欄 + 端到端實證 QA」, 讓 Agent 產出可信賴的程式碼; 最大限制是**設定侵入性高**——`./setup` 會修改 `CLAUDE.md`, 安裝本機 Chromium, 預設開啟外部交叉審查 (可能把程式碼送往你的 Codex/Claude 帳號) 與每次啟動檢查 GitHub 更新. 適合`重度使用 Claude Code 且需要嚴格防呆與瀏覽器 QA 的全端團隊` (`有條件採用`; 導入前務必關閉不需要的外傳審查與 Cookie 複製).

## 它是什麼 (What is it)

結合 `SKILL.md` 工作流, 本地安全 Hooks 與自動化瀏覽器 CLI 的完整開發工具組 (可與同作者記憶系統 `gbrain` 串接):

| 核心機制 | 說明 |
| --- | --- |
| 角色化 Sprint 技能 (`Core-10`) | `/office-hours` 挑戰需求並寫出設計文件, 接續 `/autoplan`, `/plan-design-review`, `/review`, `/qa`, `/retro` 與 `/ci-audit` |
| 安全與凍結 Hooks (`guard` / `freeze`) | 在 Claude Code 中透過 Hook 強制攔截高風險/破壞性指令 (於其他 Agent 僅為建議性質) |
| 專屬瀏覽器與 QA (`/browse` / `/qa`) | 內建 Chromium 驅動測試, 亦可透過 `/setup-browser-cookies` 匯入本機瀏覽器登入態, 或 `/pair-agent` 開啟 ngrok 隧道共享 |
| 外部審查與記憶整合 | 預設透過使用者自己的 Codex/Claude 帳號做外部 cross-review, 並附 `sync-gbrain` 同步 `gbrain` 知識庫 |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 安全護欄與程式碼品質 | Hooks 硬性阻擋破壞性指令; PR 強制附帶 QA 證據與 `/ci-audit` | 僅 Claude Code 支援 Hook 硬強制, Codex/Cursor 等其他 Agent 僅為軟性提示 | 解決 AI 亂刪檔案與無證據回報完成痛點 |
| 隱私與系統侵入性 | 附 `gstack-egress list` 列出外傳收據, 遙測預設關閉 | 預設開外部審查 (程式碼離機) 與版本更新檢查; 改寫 `CLAUDE.md` 且可讀瀏覽器 Cookie | 高度侵入, 需用 `gstack-config` 關閉敏感項 |
| 平台支援與相依套件 | macOS 與 Linux 完整支援, `Bun v1.4.2+` 驅動快速 Hook | Windows 支援有限; 需下載編譯 Chromium, 初次安裝較重 | 適合 macOS / Linux 主力開發機 |
| 維護活躍度 | `144k` stars, 近兩日仍有大量 commit (`#5232`, `#5218`), 週期性發布 | 功能龐雜 (含 `/ubicloud`, `/make-pdf`, `benchmark-models` 等), 學習曲線較陡 | 生態極度活躍但偏重型 |

### 安全護欄與程式碼品質

- 證據: GitHub repo 首頁與 `antigravityskills.com` 實測拆解 (2026-12-12) 顯示 `guard` / `freeze` hooks 在 Claude Code 端強制攔截危險指令, 並於近期導入 `Core-10` 精簡預設安裝包 (`GST-4885`).
- 優勢: 把「先想清楚再寫扣」「測試過才算完成」固化成技術護欄, 而非只靠祈禱 LLM 遵守提示詞.
- 劣勢: `未 clone 原始碼逐行檢視` `guard` hook 規則清單; 過於嚴格的 Hook 有時可能中斷合法自動化腳本 (`推論`).
- 結論: `重視防呆與自動 QA 的團隊首選`.

### 隱私與系統侵入性

- 證據: `gstack` 文件揭露 (2026-12-12): `./setup` 會指示 Claude 改用 `/browse` 而非 Claude in Chrome, 預設開啟 `codex_reviews` 與 `update_check`, `/setup-browser-cookies` 會複製本機瀏覽器 Cookie, `/pair-agent` 會開 ngrok 隧道.
- 優勢: 提供 `gstack-config set codex_reviews disabled`、`gstack-config set update_check false` 與 `gstack-egress list` 供審計.
- 劣勢: 若未先讀注意事項就盲跑 `./setup`, 容易在不知情下把程式碼送到外部審查帳號或暴露登入 Cookie.
- 結論: **強烈建議安裝後第一時間關閉不需要的外傳與 Cookie 權限**.

## 細節 (Details)

- **安裝與安全初始化建議**:
  ```sh
  git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/gstack
  cd ~/gstack && ./setup
  # 建議視需求關閉外部審查與自動檢查
  gstack-config set codex_reviews disabled
  gstack-config set update_check false
  ```
- **環境需求**: `Git`, `Bun v1.4.2+` (Windows 另需 `Node.js`).
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [gbrain](../memory/gbrain.md) — 同作者 Garry Tan 的 Agent 記憶大腦 (`sync-gbrain` 整合對象)
- [superpowers](superpowers.md) — 輕量化、純 Skill 驅動 (免裝專屬瀏覽器與重型腳本) 的 TDD 工程工作流
- [GitHub Repository: garrytan/gstack](https://github.com/garrytan/gstack)
