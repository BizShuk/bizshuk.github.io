---
company: "Airwallex"
title: "Senior Software Engineer, Infrastructure"
department: "Cloud Infrastructure"
role_type: ic
role_facing: internal
domain: cloud_platform
job_post_id: "MCF-2026-2009085"
url: "https://www.mycareersfuture.gov.sg/job/engineering/senior-software-engineer-infrastructure-airwallex-37ba6fb8e1054573eb5c837f610a6891"
source: mycareersfuture
posted: 2026-11-12
expiry: 2026-12-12
fetched: 2026-11-27
created: 2026-11-27
min_years: 4
education: bachelor_cs
score: 70
status: not_applied
status_updated: 2026-11-27
---
# Airwallex - Senior Software Engineer, Infrastructure

[← 回到 Airwallex 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `70 / 100`
>
> `結論`: Cloud Infra 的 Senior IC, 硬性條文把 custom controller / operator 寫進資格, 不是只放在加分. 分散式系統, Terraform, Go, 學歷都對得上, Istio, Argo CD 與 AWS 認證還命中加分. 唯一把分數拉出 80 的是沒有寫過 Kubernetes operator. 職級本身與 Senior Tech Lead 同一帶, 不是跨兩級.
>
> `符合的部分`:
>
> - 分散式系統的實作: wallet 跨機房通道與交易資料冗餘.
> - `IaC`: Terraform 與 Ansible, Git 作為環境狀態. 條文允許 Crossplane, Pulumi, Terraform 或類似工具, 不要求三種都會.
> - `Go` 或 `Python` 至少一種: 履歷列有 Golang. Python 非主語言, 這條不靠 Python 達標.
> - 主動找基礎設施瓶頸: 跨機房通道從一次性連線收成單一 transport.
> - 跨團隊溝通: 新資料中心要先對齊內外部服務才能開始資料工作.
> - 學士以上, CS 或相鄰: M.S. CS.
> - 加分 `Istio`: TSMC 技術棧含 Istio.
> - 加分 GitOps / `Argo CD`: TSMC 用 Argo CD 對帳叢集狀態.
> - 加分雲端認證: AWS Solutions Architect Associate (2018/08). 沒有 CKA / CKAD.
>
> `不符合的部分`:
>
> - 硬性 `hands-on experience in developing custom controllers/operators`: 使用過 Kubernetes, 沒有開發或維護 controller / operator 的紀錄. 加分項又把同一技能列了一次, 代表團隊確實在找這項, 不是文案重複就可以忽略.
> - 加分 `Crossplane` 作為日常工具: 只在 IaC 例子裡, Terraform 已滿足硬性, Crossplane 本身沒有做過.
> - 加分 CNCF 開源貢獻: 履歷沒有.
> - 正文沒有寫年資數字. MCF 欄位是 4 年, 這不構成缺口, 只是篩選欄與正文不一致.
>
> `投遞前必問`:
>
> - Operator 開發是履歷篩選的否決項, 還是到職後由會寫 controller 的人帶.
> - 與 Senior DevOps (`MCF-2026-1527499`) 是否同一隊, 同一輪面試. 薪帶本檔是 SGD 13,000 - 24,000 / 月, DevOps 是 SGD 13,000 - 20,000 / 月. 若職責高度重疊, 只投薪帶上緣較高的這一檔.
> - On-call 的系統範圍是控制平面還是業務叢集.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Airwallex (雇主原文 `AIRWALLEX (SINGAPORE) PTE. LTD.`) |
| 職稱 (Title) | Senior Software Engineer, Infrastructure |
| 部門 (Department) | Cloud Infrastructure |
| 角色類型 (Role Type) | `ic` · `internal` · `cloud_platform` |
| 地點 (Location) | 新加坡 City House, 36 Robinson Road. 全職. 正文: based in Singapore. 職缺數 3 |
| 職缺編號 (Job Post ID) | `MCF-2026-2009085` |
| 原始連結 (Original Link) | [MCF](https://www.mycareersfuture.gov.sg/job/engineering/senior-software-engineer-infrastructure-airwallex-37ba6fb8e1054573eb5c837f610a6891) |
| 薪酬 (Package) | SGD 13,000 - 24,000 / 月 |
| 最低年資 (Min Experience) | MCF 欄位 `4 年`. 正文 Qualifications 未寫年資 |
| 學歷要求 (Min Qualification) | 學士或以上, Computer Science, Software Engineering 或相鄰 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

`原文`: 基礎設施團隊要做跨洲, 可承受災難的 geo-distributed 基礎設施. Cloud Infra 支援跨境支付, 成員技能寫明 Kubernetes, service mesh, cloud platform 與 core services.

公司介紹與同批 MCF 職缺相同: 超過 150,000 家企業, over 1,800 人, 估值寫成 US$6.2 billion. 這是職缺頁原文.

這一則沒有 Citizen Developers 或 Temporal. 工作物是雲基礎設施服務本身.

## 崗位職責 (Responsibilities)

- 用 `Kubernetes`, `Istio`, `Crossplane`, Argo CD / Rollout / Workflow 等建可擴展的 cloud-native 基礎設施服務, 強調全自動與 GitOps.
- 主動看健康與效能, 在影響客戶前處理基礎設施問題與安全弱點.
- 與資深工程師及跨職能利害關係人演進基礎設施與技術棧, 改善可靠性, 擴展性與 developer experience.
- 參加 on-call, 處理基礎設施事件, 維持高可用.
- 追蹤 AI, Kubernetes, service mesh, Crossplane, GitOps 與雲平台, 評估並協助引入工具.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` - 原文 `Qualifications`, 頁面說明 preferred 不是必須:

- 分散式系統的實作, 以及可擴展, 可容錯基礎設施的困難點.
- 熟悉 Kubernetes 核心概念, 並有開發 custom controller / operator 的實作經驗.
- IaC 原則, 以及 `Crossplane`, Pulumi, `Terraform` 或類似工具的使用經驗.
- 至少一種語言能寫可維護的程式, 例如 `Go`, `Python`.
- 能找出基礎設施瓶頸並提出可執行的修法.
- 跨職能協作, 把技術決定與團隊目標對齊.
- 學士或以上, Computer Science, Software Engineering 或相鄰技術科系.

`加分要求 (Preferred)`:

- 建置並維護 custom Kubernetes controller 或 operator.
- `Istio` 或其他 service mesh 的流量, 可觀測性與安全.
- GitOps, 例如 `Argo CD` 或 Flux.
- `CKA`, `CKAD`, 或 GCP / AWS / Azure 認證.
- 參與 CNCF 相關開源.

`其他條件 (Other)`:

- 全職, 新加坡, 職缺數 3.
- 招募防詐: 不會在應徵過程索取銀行資料, 護照類證件或費用. 官方信箱為 `@airwallex.com`. 不接受未經委託的獵頭履歷.
- Equal opportunity 聲明, 原文列出 color, religion, race, national origin, sexual orientation, ancestry, citizenship, sex, marital or family status, disability, gender 等.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | Senior IC. 職責是建服務, on-call, 與資深工程師一起演進架構, 沒有用人權 | `原文` |
| 影響範圍 (Scope) | 跨境支付所依賴的多洲基礎設施, 影響面是平台而非單一業務功能 | `原文` geo-distributed. `推論` 個人職缺仍是團隊內的 IC |
| 組織位置 | 支撐營收產品的基礎設施. 既有支付平台要的是可靠性與災備, 不是從零的新產品 | `原文` disaster-resilient, cross-border payments |
| 業務壓力 | 多洲基礎設施的自動化, 可靠性與安全, 並把 GitOps 做成預設 | `原文` |
| 成長天花板 | 同一頁的 Staff 職缺是另一個團隊 (Citizen Developers), 不是這一則的上一級. 本隊向上應是 Staff Cloud Infra, 頁面沒有寫出 | `推論` |
| 風險與紅旗 | Operator 同時出現在硬性與加分, 篩選可能比 Senior 職稱更窄. 職缺數 3, 與 DevOps 職缺技能重疊, 容易互相壓價 | `原文` |

`角色本質`: 寫 Kubernetes 控制面與 GitOps 的雲基礎設施 IC, 不是業務後端, 也不是只做 Terraform 模組的人.

## 機會 (Opportunities)

- `能力資產`: 若做成, 會多出 controller / operator 與多洲基礎設施的生產證據. 這是履歷現在缺的雲控制面作品.
- `軌道轉換`: 不開新軌道. 它把既有的 Kubernetes 使用者推進到控制面作者.
- `市場訊號`: 同公司同週還有 Staff 內部平台與 Senior DevOps. 雲基礎設施的 operator 要求在這兩則 Senior JD 都出現.
- `槓桿與網絡`: Airwallex 的支付基礎設施品牌. 技術網絡是平台工程, 不是發卡或風險模型.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 確認 operator 是否為否決項. 若是, 這一檔不投, 改投未把 operator 寫進硬性的 Staff Citizen Developers | 1 週 | 有招募或內推的答覆 |
| 履歷分開寫"營運 Kubernetes"與"沒有寫過 operator" | 3 天 | 沒有暗示 controller 經驗 |
| 若仍投, 不與 DevOps 同時送出 | 投遞當下 | 只有一筆 Cloud Infra 申請 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 準備 Istio 與 Argo CD 的實作邊界: TSMC 使用, 不是 Airwallex 規模的控制面 | 面試前 | 能說出自己沒碰過的 CRD 生命週期 |
| 用跨機房通道收斂講可靠性, 不把它說成 operator | 面試 | 故事的產出是 transport, 不是 controller |
| 反問團隊自有的 CRD 與 on-call 是否包含控制平面 | 面試 | 得到系統名單或明確拒絕 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 讀完一個既有 operator 的 reconcile 路徑並寫出失敗模式 | 控制面可靠性 |
| 60 天 | 一個小的 GitOps 或控制器修補, 有測試 | 全自動, 減少手工 |
| 90 天 | 一項在影響客戶前被抓到的基礎設施問題, 有監控證據 | 主動處理弱點 |

`1-3 年`:

```mermaid
flowchart LR
    A["Kubernetes 使用者"] -->|"確認 operator 不是否決項才投"| B["Senior Cloud Infra"]
    B -->|"有合併進生產的 controller"| C["Staff Cloud Infra"]
    B -->|"只做 Terraform 與值班"| D["停留在 Senior 平台營運"]
```

到達下一步所需的證據:

- 一個在生產叢集運行的 controller 或 operator 變更, 含 reconcile 與回滾.
- 沒有這項證據就不要用這一職缺自稱控制面工程師.

## 我的對位敘事 (Positioning Angle)

順序: Terraform 與 Argo CD 把環境收成可審查的 Git, 然後是 Istio 與 Kubernetes 的使用, 然後是跨機房可靠性. 緊接著主動說沒有寫過 custom controller.

必須主動處理的弱點: operator. 不要用"熟悉 Kubernetes"覆蓋"developing custom controllers". Go 只有列出, 沒有年資, 被追問時用 Java 的框架作品證明能寫平台程式, 並說明 Go 不是 4.5 年那種深度.
