---
company: "Zscaler"
title: "Staff Software Development Engineer"
department: "PM - Security AI"
role_type: staff_ic
role_facing: internal
domain: security
job_post_id: "5219187007"
url: "https://job-boards.greenhouse.io/zscaler/jobs/5219187007"
source: greenhouse
posted: 2026-09-22
expiry: null
fetched: 2026-11-27
created: 2026-11-27
min_years: 7
education: null
score: 72
status: not_applied
status_updated: 2026-11-27
---
# Zscaler - Staff Software Development Engineer

[← 回到 Zscaler 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `72 / 100`
>
> `結論`: 這是新加坡 hybrid 的 Staff IC, 向 Director of Software Engineering 匯報, 做的是讓企業能安全採用 AI 應用與 agent 的安全產品, 不是客戶駐點. 年資, 跨團隊推進, 分散式後端與 AWS 都對得上, 硬性要求把 `Go`, `Rust`, `Python` 寫成並列. Golang 履歷有列, 完整給分; Python 通用算命中 (不得寫成主力); Rust 履歷未列, 條文是 `strong proficiency` / 精通, 沒有年資門檻也不是特定領域用法, 依 2026-12-07 修訂給 `80%`. 安全產品本身仍是領域缺口, 個人 Agent SDK 不能當成企業級 AI security. 可投, 不是主投.
>
> `符合的部分`:
>
> - `7 plus years` 並擁有複雜生產系統, 能領導技術上模糊的跨職能專案: 12+ 年. ByteDance 2023/01-2026/08 負責 wallet 資料架構與跨團隊落地, Change Healthcare 有共用框架與跨團隊協調.
> - 分散式系統與後端平台, 以及安全, 隱私, 可靠性的設計取捨: wallet 的資料駐留, 跨資料中心通道與交易資料備援; Change Healthcare 做過 JWT 退訂, Jenkins KMS, Fortify 發現項.
> - `concurrency`, API, 可觀測性有相鄰證據: 微服務與 event-driven; TSMC 棧含 EFK, Prometheus, Grafana. 網路與儲存沒有獨立深挖的段落.
> - Hyperscaler: Change Healthcare 的 AWS, 以及 2018/08 AWS Solutions Architect Associate. TSMC 用 Terraform 描述雲與叢集.
> - AI 應用與 agent 的熟悉度只到加分層: 2026/06 起的多供應商 Agent SDK, 兩個語音 agent 原型. 規模是個人, 不是安全產品.
>
> `不符合的部分`:
>
> - `strong proficiency in Go, Rust, and Python` 是同一條最低要求. Golang 履歷有列, 完整給分, 但沒有年資與公開作品, 面試仍會問深度. Python 通用算命中 (履歷只有腳本與簡單功能測試, 不得寫成主力). Rust 履歷未列; `strong` / 精通不算硬性門檻, 依 2026-12-07 修訂給 `80%`, 不可主張寫過 Rust.
> - `security engineering` 與 endpoint 軟體不是履歷主軸. 既有安全工作是應用層修補, 不是 Zscaler 這種 inline cloud security 產品.
> - `leveraging, securing, or positioning AI-driven solutions`: 沒有把 AI 方案放進安全控制面或對客戶定位的經歷. 個人 SDK 會被追問規模.
> - 加分的 Windows, macOS, Linux endpoint, 以及 security policy, detection, software supply-chain: 沒有對應事實.
> - Staff 相對履歷的 Senior Software Engineer (Tech Lead) 高一級, 不是跨兩級, 但職稱本身沒有 Staff 頭銜可直接對上.
>
> `投遞前必問`:
>
> - 實作語言是否三個都要過關, 還是 Go 或 Java 後端深度可以換 Rust.
> - 產品是 AI 流量的政策與偵測, 還是給內部平台用的 agent 安全控制.
> - Hybrid 每週到新加坡辦公室的天數, 以及是否有 on-call.
> - Staff 是否帶人, JD 只寫 mentor 與 design review.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Zscaler |
| 職稱 (Title) | Staff Software Development Engineer |
| 部門 (Department) | PM - Security AI (metadata 另標 Division: AI Security - Product) |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `security` |
| 地點 (Location) | 新加坡, hybrid (`#LI-Hybrid`, 原文 hybrid capacity) |
| 職缺編號 (Job Post ID) | `5219187007` (requisition `260714_I78974`) |
| 原始連結 (Original Link) | <https://job-boards.greenhouse.io/zscaler/jobs/5219187007> |
| 薪酬 (Package) | 未公開 (原文只說遵守 pay transparency, 沒有數字) |
| 最低年資 (Min Experience) | `7 年以上` 軟體工程 |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

原文把公司放在 Zero Trust Exchange: 200+ 公有資料中心與數千個 edge 站點的 inline cloud security. 這個職缺本身寫的是另一層: 做安全產品, 讓組織能大規模, 安全地採用 AI 應用與 agent. 編制在 PM - Security AI, 新加坡 hybrid, 匯報對象是 Director of Software Engineering. `推論`: 這是產品工程的 Staff IC, 不是售前, 也不是維運既有交換平台的 SRE.

## 崗位職責 (Responsibilities)

- 領導主要產品能力的設計與交付, 從問題定義, 實作, rollout 到生產運作都要負責.
- 設計有明確 trust boundary 的安全, 可靠, 可擴充系統, 在安全, 隱私, 效能, 可靠性與可用性之間做技術決定.
- 領導複雜調查, 同時改善工程實務, 測試與 operational readiness.
- 透過設計與 code review 指導其他工程師.
- 與產品和研究團隊合作, 參與技術策略與較長期的架構.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `What We're Looking For (Minimum Qualifications)`:

- 對 AI/ML 有基礎理解, 並有在自己的職能領域裡運用, 保護或定位 AI 驅動方案以改善結果的經驗.
- `7 plus years` 軟體工程, 含複雜生產系統的 ownership, 以及領導技術上模糊的跨職能專案.
- 在 systems engineering, distributed systems, security engineering, backend platforms 或 endpoint software 有深度, 同時精通 `Go`, `Rust`, `Python`.
- 設計過有明確安全, 隱私與可靠性要求的系統, 並理解 concurrency, networking, storage, API 與 operational observability.
- 在 AWS, GCP 或 Azure 之一管理過雲端基礎設施.

`加分要求 (Preferred)` — 原文 `What Will Make You Stand Out (Preferred Qualifications)`:

- 做過 security, cloud 或 enterprise 軟體, 含 Windows, macOS, Linux 的 endpoint 軟體.
- 熟悉 AI 應用, agent, developer platform 或 AI security.
- 有 security policy, detection, analysis 或 software supply-chain 系統經驗.

`其他條件 (Other)`:

- 原文另有 `Who You Are` 行為描述: 能在模糊中前進, ownership, 解決難題, 高信任協作, 學習心態. 這些不是可核對的技術門檻.
- 雇用類型 metadata 為 Fulltime Employee. 地點 Singapore. 標籤 `#LI-LK2`, `#LI-Hybrid`.
- 福利列了健康保險, 休假, 育嬰, 退休, 教育補助與辦公室津貼, 沒有金額.
- EEO, pay transparency, 以及招募流程的合理調整. 申請即表示遵守適用法規與 Zscaler 的安全及隱私政策.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | 標題 Staff 與職責一致: 親手做, 定架構, 帶專案, mentor, 不寫管理一層主管 | `原文` 匯報 Director of Software Engineering, 職責是產品能力 ownership 與 code review |
| 影響範圍 (Scope) | 一條安全產品能力, 不是整家 Zero Trust Exchange | `推論` 原文寫 leading key product capabilities, 公司簡介的 200+ 資料中心是平台規模, 不是這個位子的編制 |
| 組織位置 | 產品工程, 做客戶會買的安全能力, 偏營收產品而非內部成本平台 | `原文` 部門是 PM - Security AI, Division 為 AI Security - Product |
| 業務壓力 | 企業採用 AI 應用與 agent 時的安全控制還沒有產品化 | `原文` building security products that enable organizations to adopt AI applications and agents safely and at scale |
| 成長天花板 | 上一級是匯報線上的 Director of Software Engineering, 路是 Staff 到工程主管或更廣的 Staff 範圍 | `推論` JD 沒有寫 Principal 或 Distinguished 階梯 |
| 風險與紅旗 | 語言條目用 and 把 Go, Rust, Python 綁在一起, 篩選可能直接刷掉沒有 Rust 的人. 公司簡介與職缺本體不是同一件事, 面試要確認做的是產品不是維運交換平台 | `原文` Minimum Qualifications 的語言並列. `推論` 簡介篇幅遠大於職缺本體 |

`角色本質`: 安全產品線上的親手 Staff, 用系統深度換 AI 採用的信任邊界, 不是售前也不是純研究.

## 機會 (Opportunities)

- `能力資產`: 若做成, 履歷會多出企業級 AI security 產品與 trust boundary 的生產證據, 補上現在只有個人 Agent SDK 的規模落差. 其次是 Staff 職稱本身.
- `軌道轉換`: 從雲端平台與資料架構轉到安全產品. 庫內安全職缺多半是 TSMC 資安或 GRC, 這一檔是少數還在寫後端的安全產品 IC. 不是客戶面向新軌道.
- `市場訊號`: 同批職缺裡 Zscaler, OKX agent, Snowflake field, Amazon FDE 都把 AI agent 寫進職責. `推論` 這是這批樣本的現象, 不是市場普查.
- `槓桿與網絡`: Zscaler 是上市的雲端安全公司, 對之後的安全平台職缺有品牌. 接觸面是產品與研究, 不是客戶採購鏈.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 問內推或 recruiter: Rust 是硬篩還是可替代 | 3 天內 | 得到 yes/no, no 就改投別檔 |
| 用一頁把 wallet 的信任邊界 (駐留, 通道, 備援) 寫成與 JD trust boundary 對得上的段落 | 1 週 | 段落能對上安全, 隱私, 可靠性三個詞, 且每句都有履歷出處 |
| 準備 Agent SDK 的規模聲明: 個人, 八家供應商, 沒有企業客戶流量 | 1 週 | 面試自我介紹裡主動講出規模, 不把個人專案說成生產安全平台 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 準備一套分散式系統設計: 資料駐留與跨中心一致 | 面試前 | 能畫出失敗與回滾, 不靠 Rust 語法題 |
| 準備安全故事只講 JWT, KMS, Fortify, 不延伸沒做過的偵測與供應鏈 | 面試前 | 追問時能停在履歷有的範圍 |
| 反問產品邊界, hybrid 天數, on-call, Staff 是否帶人 | 每輪結尾 | 四個問題都有對方的回答 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 寫下一條 AI 採用路徑的 trust boundary 與現有控制差距 | 企業要安全地用 AI 應用與 agent |
| 60 天 | 交出一個可審查的設計, 含失敗模式與可觀測性, 並通過設計評審 | 產品能力要能進生產 |
| 90 天 | 一個範圍明確的控制或調查流程進到 rollout, 附生產指標 | 從問題定義走到生產運作 |

`1-3 年`:

```mermaid
flowchart LR
    A["現在: Tech Lead, 資料架構"] -->|"補上安全產品證據"| B["Zscaler Staff"]
    B -->|"做出一條生產中的 AI 安全能力"| C["安全產品 Staff 或 Principal IC"]
    B -->|"轉去帶產品工程小組"| D["Security 工程經理"]
```

到達下一步所需的證據:

- 一條已上線的 AI 安全能力, 有採用團隊與事故紀錄, 而不是設計文件.
- 若走管理, 要有正式 mentor 名單與招聘貢獻, JD 目前沒有 direct report.

## 我的對位敘事 (Positioning Angle)

順序: 先講 12 年生產系統與 ByteDance 跨中心資料的信任邊界, 再講 AWS 與可觀測性, 最後才講個人 Agent SDK, 並立刻聲明那是個人規模. 必須主動處理的弱點是 Rust 與 Python, 以及沒有安全產品職稱. 不要把 Fortify 或 JWT 說成 detection 平台, 也不要把 Zero Trust Exchange 的公司簡介說成自己的 scope.
