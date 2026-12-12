# security-audit-skill

| 欄位 | 值 |
| --- | --- |
| Source | https://github.com/cloudflare/security-audit-skill |
| Type | `skill` |
| Author / License | Cloudflare (`cloudflare`) / `未知` (未於檢索片段確認根目錄 LICENSE 類型, `未 clone 原始碼逐行檢視`) |
| Stats | 85,700 stars (`85.7k`), 5,900 forks (`5.9k`) (2026-12-12 via GitHub web) |
| Noted | 2026-12-12 |
| Brief | Cloudflare 開源的多階段程式碼安全稽核 Agent Skill, 透過孤立獵人, 覆蓋率帳本與對抗式獨立驗證產出機讀漏洞報告 |

## 摘要 (Summary)

`cloudflare/security-audit-skill` (`85.7k` stars) 是 Cloudflare 從內部大規模漏洞挖掘系統提煉出的單一專案安全稽核 Skill (「假裝成 skill 的完整安全審查 harness」), 不需要專用資安模型, 直接驅動現有前沿模型進行 6 階段稽核與「單元/Diff 基準線」追蹤. 最大優勢是**對抗式獨立驗證與覆蓋率帳本**——找漏洞的 Hunter 與驗證漏洞的 Verifier 嚴格隔離, 避免 AI 瞎編低品質警告; 最大限制是**Token 費用與耗時高** (中型專案約 `1–2.5` 小時, `$17–51`), 且預設只讀不執行程式碼, 單次執行約只能抓出多次合計的一半漏洞. 適合`自有程式碼庫的上線前深度安全審查與 PR 差異稽核` (`強烈建議採用`).

## 它是什麼 (What is it)

把安全稽核拆分為可計量、可增量重跑的結構化多代理管線 (支援 Guidance, Threat Model 與三大稽核工作流):

| 階段 / 模式 | 核心機制與產出 |
| --- | --- |
| 6-Phase Audit | 1. 偵察建圖 (`architecture.md`, `coverage-ledger.json`) -> 2. 依帳本分派孤立 Hunter + 覆蓋率 Critic -> 3. 交由全新 Verifier 嘗試推翻候選漏洞 -> 4. 輸出結構化 `findings.json` (`confirmed` / `needs_validation` / `rejected`) -> 5. 獨立驗證最終引用 -> 6. 產出 `REPORT.md` 與 `FINDINGS-DETAIL.md` |
| Unit Review & Diff Review | `plan-units.cjs` 將專案切為獨立單元並行只讀審查並寫入基準線 (content ID + findings); 後續 Diff Review 只查變更處且不重複回報已知缺陷 |
| 跨Repo 邊界提示 | 無法在單一 repo 驗證的條件式假設 (如「是否只收內網流量」) 列為 `Facts for the owners` / `needs_validation` |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 準確度與低誤報設計 | Hunter 與 Verifier 隔離對抗; 只確認真實邊界失效, 非照本宣科 | 預設不實際執行 PoC, 結果屬「強線索」仍需人工確認; 單次僅抓 ~50% | 工程化嚴謹度遠高於一般安全提示詞 |
| 覆蓋率與增量稽核 | `coverage-ledger.json` + JSON schema 驗證 + Unit/Diff baseline 避免重複報錯 | 多次重跑才能逼近完整覆蓋, 進一步推高 API 成本 | 增量 Diff 模式適合納入大型專案週期 |
| 隱私與時間/金錢成本 | 程式碼只送到你自己的模型供應商, 無外部 Cloudflare 上傳 | 小型專案 20–40 分鐘; 中型專案 1–2.5 小時且花費 `$17–51` (典型服務 `$15–100`) | 不適合免費用量配額, 適合關鍵專案 |
| 安裝與維護提醒 | 無需特殊資安模型; Cloudflare 官方部落格持續分享演進經驗 | 明確警告**不可用 symlink** 安裝 (稽核途中更新 skill 會混雜版本) | 務必按官方規範以實體複製安裝 |

### 準確度與低誤報設計

- 證據: GitHub README `Design principles` 與 Cloudflare Blog (2026-12-10 / 2026-12-12): 定義 `confirmed`, `needs_validation` (無嚴重度評級, 附待確認外部事實) 與 `rejected` (附駁回理由供複查).
- 優勢: 把「Defense-in-depth 缺口」與「可利用漏洞」分開, 大幅減少安全報告常見的雜訊.
- 劣勢: `未 clone 原始碼逐行檢視` `validate-coverage-ledger.cjs` 與各階段 prompt; 靜態閱讀仍有盲區 (`推論`).
- 結論: `目前開源界最嚴謹的防禦型程式碼安全稽核 skill`.

### 隱私與時間/金錢成本

- 證據: README `What to expect` (2026-12-12) 寫明中型專案 `$17–51` (medium effort), 部落格估典型服務 `$15–100`.
- 優勢: 相比外部商業人工滲透測試仍便宜幾個數量級, 且完全掌握在自己的模型帳號下.
- 劣勢: 對個人小工具而言費用偏高, 建議先用 `--scope ./src` 鎖定核心目錄.
- 結論: 高價值商業或關鍵基礎設施專案非常值得投資.

## 細節 (Details)

- **安裝方式 (注意: 官方明確要求複製而非 symlink)**:
  ```sh
  git clone https://github.com/cloudflare/security-audit-skill.git ~/src/security-audit-skill
  # 將 skill 目錄實體複製 (resolved links) 到 harness 的 skills 資料夾
  ```
- **觸發方式**: 在目標專案下要求 Agent: `security audit this codebase` 或 `find security vulnerabilities in ./src`.
- **本機現況**: 尚未安裝於本機 (`未 clone 原始碼逐行檢視`).

## 相關參考 (References)

- [Claude-BugHunter](Claude-BugHunter.md) — 偏重外部攻擊面, 漏洞賞金 (Bug Bounty) 與紅隊實戰的 85 個技能套件 (與本專案的內部白箱防禦互補)
- [GitHub Repository: cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill)
- [Cloudflare Blog: Open-sourcing the new security-audit skill](https://blog.cloudflare.com/new-security-audit-skill/)
