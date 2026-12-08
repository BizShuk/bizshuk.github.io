---
company: "Binance"
title: "Senior Software Engineer – Developer Experience & Supply Chain Security"
department: "Infra Service"
role_type: ic
role_facing: internal
domain: security
job_post_id: "5048967101"
url: "https://job-boards.eu.greenhouse.io/binance/jobs/5048967101"
source: greenhouse
posted: 2026-11-27
expiry: null
fetched: 2026-11-27
created: 2026-11-27
min_years: 5
education: null
score: 70
status: not_applied
status_updated: 2026-11-27
---
# Binance - Senior Software Engineer, Developer Experience & Supply Chain Security

[← 回到 Binance 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `70 / 100`
>
> `結論`: 值得當作供應鏈安全的入口, 先補一個小作品再投更好. 團隊是 System Security, 工作是讓本機到 CI/CD 的路徑又快又難被繞過. Java 被明文接受, 雲, Kubernetes 與內部平台有據. 簽章, SBOM, OIDC 工作負載身分與依賴防火牆沒有. 分數是覆蓋率, 不是錄取機率.
>
> `符合的部分`:
>
> - `5+ 年`, 能獨立建設並運行生產服務: 12+ 年.
> - `Go 或 Python, Rust 或 Java 也可`: Java 4.5 年, Spring, 有生產服務. Go 有列, 年資未標, 不把 Go 算成強項.
> - `開發者工具, 內部平台, 或位於交付關鍵路徑的基礎設施`: Droi 的 CI/CD 與給使用者的版控 CLI, TSMC 的 GitOps, Change Healthcare 的共用框架.
> - `機密管理` 是 `至少一項` 裡的一項: Spring Secret Manager plugin, Jenkins 裡的 KMS. 這不是 OIDC 工作負載身分, 也不是簽章.
> - `公有雲, Kubernetes, 容器`: AWS, Kubernetes, Docker.
> - `以工具而不是命令推動採用` 的一部分: ByteDance 的遷移流程被錢包以外的業務線用. 沒有採用率或摩擦數據.
> - `Jenkins`: Change Healthcare 與 Droi 有 Jenkins. `GitHub Actions` 沒有.
>
> `不符合的部分`:
>
> - `Git, GitHub 與 CI/CD 的內部運作, trust boundary 與攻擊路徑`: 會用 Git 與 Jenkins, 沒有把 pipeline injection, 不受信任的 action, runner 被攻陷當成做過的工作.
> - 簽章, provenance, `SBOM`: 沒有.
> - `OIDC` workload identity 與短生命憑證: 沒有. KMS 與 Secret Manager 不能換成這項.
> - 依賴安全: proxy, pinning, allow 與 deny, 擋 typosquat. 沒有.
> - 本機開發硬化: credential helper, dev container, IDE 擴充與 AI coding assistant 的控制. 沒有這類產品.
> - 正文出現未填的佔位符 `[X,000+]` pipelines 與 `[N00+]` engineers. 規模數字不可引用.
> - 職缺在加密貨幣交易所的基礎設施, 但正文沒有要求區塊鏈或交易引擎經驗. 不要自己加這條.
>
> `投遞前必問`:
>
> - 佔位符裡的 pipeline 數與工程師數實際是多少, 團隊是否已有人.
> - `至少一項` 裡, 他們最在意簽章, SBOM, OIDC 還是機密. 機密是履歷唯一沾到的一項.
> - Remote-first 在新加坡這一職是否成立. 正文說可依角色與團隊而變.
> - 這一職的職級是 Senior IC, 有沒有帶人. 正文沒有 direct report.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Binance |
| 職稱 (Title) | Senior Software Engineer – Developer Experience & Supply Chain Security |
| 部門 (Department) | Infra Service |
| 角色類型 (Role Type) | `ic` · `internal` · `security` |
| 地點 (Location) | 新加坡. 公司介紹寫 remote-first, 並說依角色與團隊可能不同 |
| 職缺編號 (Job Post ID) | `5048967101` (requisition `JR100602`) |
| 原始連結 (Original Link) | <https://job-boards.eu.greenhouse.io/binance/jobs/5048967101> |
| 薪酬 (Package) | 未公開. 正文只寫 competitive salary, 沒有數字 |
| 最低年資 (Min Experience) | `5 年` 軟體工程 |
| 學歷要求 (Min Qualification) | 正文未寫學位 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

System Security 團隊. 要做的工具與平台, 是讓安全的軟體交付變成預設, 並從開發者的機器開始. 範圍涵蓋本機, 原始碼, 依賴, CI/CD, 到生產產物. 只有受信任的程式, 經由受信任的 pipeline, 才能到生產.

本機側包含 CLI, Git 流程, 套件管理, 開發環境, IDE 整合與 AI coding assistant. 後面是 pipeline 範本, 短生命憑證, 依賴信任, 以及從建置到部署的產物完整性. 正文說交付平台跑在 GitHub Actions, Jenkins 與自建 CI 上, 但數量是未填佔位符.

metadata 的 Job Family 是 `Engineering - Backend Software`, Employee Type 是 `Regular`. `first_published` 與 `updated_at` 都是 2026-11-27. 部門 `Infra Service`.

## 崗位職責 (Responsibilities)

- 建設並擁有開發者 CLI 與本機工具鏈, 例如 Git credential helper 與 hooks, 讓安全存取成為預設且最快的路.
- 硬化本機環境: 經過審查的套件安裝, 套件管理的安全預設, dev container 或可重現環境, 以及 IDE 擴充與 AI coding assistant 的控制.
- 把安全回饋推到最左邊: 快速, 準, 好修的 pre-commit 機密與依賴檢查.
- 做預設安全的 pipeline 範本, 以及讓團隊幾分鐘內採用的 CLI.
- 做位於交付關鍵路徑的平台服務, 要快, 可靠, 且難被繞過.
- 把 OIDC 工作負載身分與短生命憑證放進 CI/CD.
- 為每次建置加上簽章, provenance 與 SBOM, 並在部署時驗證與套用政策.
- 設計依賴控制, 例如 proxy, pinning, allow 與 deny, 擋住惡意與 typosquat 套件且不弄壞建置.
- 硬化 CI/CD, 對抗 pipeline injection, 不受信任的第三方 action 與 plugin, 以及 runner 被攻陷.
- 把安全訊號放進 PR 檢查, CLI 回饋與修法說明.
- 量測採用與開發者摩擦, 用數據改進這條路.
- 與平台, 基礎設施, 產品團隊合作, 並參與事故回應.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `What We’re Looking For`:

- `5+ 年` 軟體工程, `Go` 或 `Python` 要強, `Rust` 或 `Java` 也可以, 並且能獨立建設並運行生產服務.
- 做過開發者工具, 內部平台, 或位於軟體交付關鍵路徑的基礎設施.
- 扎實理解 `Git`, `GitHub` 與 CI/CD (`GitHub Actions`, `Jenkins`) 的內部運作, 包含 trust boundary 與常見攻擊路徑.
- 至少實作過一項: 產物或映像簽章, provenance / `SBOM`, `OIDC` workload identity, 機密管理, 或依賴安全.
- 熟悉一個主要公有雲, Kubernetes 與容器.
- 產品思維: 為開發者設計, 用好工具而不是命令來推動採用.

`加分要求 (Preferred)`:

- 正文沒有獨立加分清單. 有一句: 不是每個人第一天就符合全部資格, 若對這份工作有興趣仍鼓勵申請.

`其他條件 (Other)`:

- Remote-first, 在家工作, 可能依角色與團隊改變.
- 正文提到薪資有競爭力與公司福利, 沒有數字.
- 招募可能使用 AI 工具協助審閱, 最終由人決定.
- 候選人隱私說明見正文連結.
- 公司介紹包含交易, 金融, 教育, 研究, 支付與機構服務. 這些不是這一職的技術要求.

## 缺口分析 (Gap Analysis)

這一檔是庫內還沒有的軟體供應鏈安全軌道, 所以保留缺口判斷. 分數本身在 `65-79`, 領域缺口是供應鏈, 不是職級跨兩級.

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 產物簽章, provenance, SBOM | 技能 | 在自己的建置加上一種簽章與 SBOM, 留下 repo | 短期 |
| OIDC 工作負載身分 | 技能 | 讓一條 pipeline 用短生命憑證, 不放長效 key | 短期 |
| 依賴審查與 typosquat 控制 | 技能 | 做一個 allowlist 或 pinning 的小實驗 | 短期 |
| CI 攻擊面 | 技能 | 寫信任邊界筆記, 標成自學, 不寫成任職經歷 | 短期 |
| 採用與摩擦數據 | 舉證 | 用跨團隊採用當相鄰故事, 不編指標 | - |

`缺了會怎樣`: 只拿 Java 與 Secret Manager 去投, 會被看成一般平台工程師. 這一職的篩選題會落在簽章, SBOM, 短生命憑證與依賴, 這些目前答不出實作.

`怎麼補`: 最高槓桿的單一動作是在一個公開 repo 的 CI 裡同時產出 SBOM 並簽名, 憑證用短生命方式取得. 一個作品覆蓋簽章, SBOM 與憑證三格. 不要先去學交易或鏈上系統, 正文沒有要這個.

`值不值得轉向`: 值得把供應鏈安全當成平台工程的下一層, 因為它沿用 CI/CD, Kubernetes 與開發者工具, 不是換一種職涯. 不值得為了雇主品牌忽略佔位符與遠端條件還沒寫清. 作品補上再投, 比現在裸投更站得住.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | Senior IC, 動手做平台, 正文沒有帶人 | `原文` Senior Software Engineer, build and own |
| 影響範圍 (Scope) | 全公司開發者的本機與 CI 路徑. 規模數字在原文是佔位符 | `原文` `[X,000+]` pipelines, `[N00+]` engineers |
| 組織位置 | 基礎設施裡的安全平台, 服務內部工程師 | `原文` System Security, Infra Service, developer experience |
| 業務壓力 | AI 輔助開發增加變更量, 要在不拖慢工程師的前提下守住交付 | `原文` AI-assisted development and coding agents |
| 成長天花板 | 正文沒有 Staff 或安全經理路徑. 做完這條 paved path, 自然的下一階是開發者平台或供應鏈平台 | `推論` |
| 風險與紅旗 | JD 規模是未填佔位符. Remote-first 被但書限縮. 加密貨幣雇主的合規與聲譽需另查, 本文不引用沒有連結的新聞 | `原文` 佔位符與 remote-first 但書 |

`角色本質`: `把安全做進開發者最快的那條路的 Senior 平台工程師, 供應鏈控制是本體, 不是一般 DevOps.`

## 機會 (Opportunities)

- `能力資產`: 簽章, SBOM, 短生命 CI 身分與被工程師採用的 CLI. 這些是履歷現在沒有, 而且可被檢查的東西.
- `軌道轉換`: 打開軟體供應鏈安全. 庫內資安職缺沒有這一支, 內部平台職缺則很多, 所以它是平台軌道上的新專長.
- `市場訊號`: 這一檔把 AI coding assistant 與 CI 攻擊面寫在一起. 庫內目前只見這一筆, 不足以說市場已經變多, 只能說這類要求開始出現在職缺正文.
- `槓桿與網絡`: 若平台真的服務大量內部工程師, 採用數據會成為下一份平台職的證據. 佔位符還沒被填上之前, 這個槓桿仍是 `推論`.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 在一個公開 repo 的 CI 產出 SBOM 並簽名 | 2 週 | repo 連結, 含驗證步驟 |
| 履歷把 Secret Manager 與 Jenkins KMS 寫成機密, 不寫成 SBOM 或 OIDC | 3 天 | 用詞分開 |
| 問佔位符的真實規模與新加坡是否遠端 | 1 週 | 有答案再送出 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 用自己的 CI 作品講簽章與憑證生命週期 | 第 3 週 | 能示範驗證 |
| 用 GitOps 講交付路徑, 並承認沒有做過 pipeline injection 的實戰 | 第 3 週 | 邊界清楚 |
| 反問現有 CI 有哪幾套, 以及第一個要補的控制 | 第 4 週 | 問題清單 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 畫出一條從本機到生產的信任邊界, 標出可被繞過的點 | 只有受信任的程式能到生產 |
| 60 天 | 讓一條 pipeline 使用短生命憑證, 並量到工程師多了幾步 | 安全而且仍然快 |
| 90 天 | 給一個團隊預設安全的 pipeline 範本, 並記下採用或拒絕原因 | 用工具而不是命令 |

`1-3 年`:

```mermaid
flowchart LR
    A["現在: 平台與 CI 工程"] -->|"補上簽章作品後投遞"| B["Binance 供應鏈安全 Senior"]
    B -->|"累積採用中的控制"| C["開發者安全平台 Staff"]
    B -->|"若遠端或範圍不合"| D["別家的內部平台安全職"]
```

到達下一步所需的證據:

- 一個工程師真的在用的控制, 附採用或摩擦數字.
- 簽章或 SBOM 在部署時被驗證, 不是只在建置日誌裡出現.
- 事故回應若參與過, 要有自己負責的動作, 沒有就不寫.

## 我的對位敘事 (Positioning Angle)

先講 CI/CD, GitOps 與開發者會用的工具, 再講機密管理的兩個具體作品. 下一句說明簽章, SBOM, OIDC 與依賴防火牆還沒有生產經驗, 若已做好公開 CI 作品, 就只展示那個 repo. 不要討論交易引擎, 正文沒有要求. 不要引用 JD 裡的佔位符數字.
