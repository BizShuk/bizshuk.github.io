---
company: "GovTech"
title: "Senior/Staff Software Engineer, Platform Engineering, Singpass"
department: "Platform Engineering, Singpass"
role_type: staff_ic
role_facing: internal
domain: cloud_platform
job_post_id: "4007355201"
url: "https://jobs.careers.gov.sg/jobs/greenhouse/4007355201?gh_jid=4007355201"
source: greenhouse
posted: 2026-09-30
expiry: null
fetched: 2026-11-27
created: 2026-11-27
min_years: 6
education: null
score: 63
status: not_applied
status_updated: 2026-11-27
---
# GovTech - Senior/Staff Software Engineer, Platform Engineering, Singpass

[← 回到 GovTech 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-11-27, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `63 / 100`
>
> `結論`: 同一則 JD 同時掛 Senior 與 Staff, 內文自稱為 Singpass 多叢集容器平台的 principal architect. 6 年以上軟體年資命中, Terraform, Argo CD, Istio, AWS 只有相鄰證據. 硬性的 `3+ years` mission-critical `OpenShift` 或 Kubernetes 沒有達到: Kubernetes 主要是 TSMC 的五個月加上更早的 Droi, 而且沒有 OpenShift. `Istio Ambient`, `SPIFFE/SPIRE`, AWS landing zone 與 `SIEM` 都沒有. 這是平台年資與國家族安全棧的結構性覆蓋不足, 不是換一個產業名稱就能補. 可作拉伸, 不是主投. 若投, 對準 Staff 的範圍, 因為內文沒有另一份較低的要求.
>
> `符合的部分`:
>
> - `6+ years` 軟體或平台工程: 12+ 年.
> - `Terraform` 或 `OpenTofu`: Droi 與 TSMC 用 Terraform 描述環境, 並用 Git 當環境狀態. 沒有被多個組織採用的模組庫.
> - `GitOps` 與 `Argo CD`: TSMC 五個月, Argo CD 對齊叢集狀態. 沒有 ApplicationSet 或多叢集同步的事實.
> - `Istio`: TSMC 棧寫了 Istio. 沒有 Ambient 與 workload identity.
> - AWS 有實作與 2018/08 SAA, 但不是 enterprise landing zone.
> - 跨團隊技術標準的一部分: ByteDance 框架被 wallet 以外業務採用; TSMC 訂過程式標準. 沒有 RFC 或 ADR 的書面制度.
> - 輔導: 帶 5 人. 沒有團隊外工程師的職涯晉升紀錄.
> - 加分的高管制環境只到部分: ByteDance 的資料駐留與合規一致性是資料側, 不是政府或國防. 加分的 AI 輔助開發工具有個人使用, 不是平台 guardrail.
> - 新加坡 PR.
>
> `不符合的部分`:
>
> - `3+ years` 為多個工程團隊架構並營運 mission-critical 的 `Kubernetes` 或 `OpenShift` (`OCP 4.x`): OpenShift 沒有. Kubernetes 生產年資遠短於三年.
> - `Istio` Ambient 或 sidecar 的生產經驗加上 `SPIFFE/SPIRE` 或同等信任域聯邦: mesh 只有五個月的 Istio 名稱, identity 系統沒有.
> - AWS 企業環境: multi-account landing zone, VPC, Transit Gateway, PrivateLink, egress filtering, managed databases. 履歷沒有這些網路與帳號結構.
> - `SIEM`, privileged access management, 滲透測試修補, 平台安全評估: 沒有. 安全事實停在 JWT, KMS, Fortify.
> - 多叢集 hub-and-spoke, 跨區容錯, 零停機: 沒有.
> - 加分的 OpenBao 或 Vault, 分散式 SQL, CNCF 或開源基礎設施貢獻, SLO 與事故領導: 沒有.
>
> `投遞前必問`:
>
> - 這個名額實際核敘 Senior 還是 Staff. 內文職責是 Staff 以上的平台架構.
> - OpenShift 4.x 是否可被純 Kubernetes 替代, 以及叢集規模.
> - 新加坡 PR 是否可做 Singpass 平台, JD 未寫公民條件.
> - 是否含 on-call 與滲透測試週期的負責人角色.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | GovTech |
| 職稱 (Title) | Senior/Staff Software Engineer, Platform Engineering, Singpass |
| 部門 (Department) | Platform Engineering, Singpass |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `cloud_platform` |
| 地點 (Location) | Singapore |
| 職缺編號 (Job Post ID) | `4007355201` (requisition `JR-10000056031`) |
| 原始連結 (Original Link) | <https://jobs.careers.gov.sg/jobs/greenhouse/4007355201?gh_jid=4007355201> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `6 年以上` 軟體或平台工程, 其中 `3 年以上` 架構並營運 Kubernetes 或 OpenShift |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-11-27) |
| 抓取日期 (Fetched) | 2026-11-27 |
| 建立日期 (Created) | 2026-11-27 |

## 團隊背景 (Team Context)

原文把這個角色放在 Singpass 的 Platform Engineering: 多叢集容器基礎設施的架構負責人, 產品團隊在這層上面建 Singpass. 重點是韌性, 安全合規, 可觀測性, 以及全國尺度的開發者速度. 技術名詞包含 OpenShift 或 Kubernetes on AWS, Istio Ambient, SPIFFE/SPIRE, Terraform 或 OpenTofu, Argo CD. `推論`: 使用者是 Singpass 產品團隊, 不是社會大眾本身, 但平台故障會影響全國身份服務, 所以管制等級高於一般內部平台.

## 崗位職責 (Responsibilities)

- 設計並演進有韌性的 hub-and-spoke 多叢集 OpenShift 或 Kubernetes on AWS, 目標含零停機, 跨區容錯, 成本與效能.
- 推進零信任基礎設施: Istio Ambient, SPIFFE/SPIRE workload identity 聯邦, mTLS, 細粒度授權.
- 把租戶上線與基礎設施管理做成自助流程, 背後是可重用的 Terraform 或 OpenTofu 與參考架構.
- 用 Argo CD ApplicationSets 與多叢集同步, 把宣告式交付標準化.
- 領導平台安全評估與滲透測試修補, 整合 SIEM, PAM 與出口控管.
- 撰寫 ADR 與技術 RFC, 主持跨職能架構評審.
- 輔導資深與中級工程師, 範圍跨團隊.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `Technical Capabilities` 與 `Leadership & Influence`:

- `6+ years` 軟體或平台工程, 其中 `3+ years` 架構並營運被多個工程團隊使用的 mission-critical 生產 `Kubernetes` 或 `OpenShift` (`OCP 4.x`).
- `Istio` (Ambient 或 sidecar) 的生產經驗, 以及 workload identity (`SPIFFE/SPIRE` 或同等信任域聯邦).
- `Terraform` 或 `OpenTofu` 的專家級能力, 並有被跨組織採用的可重用模組庫.
- AWS 企業環境的深度: multi-account landing zone, VPC, Transit Gateway, PrivateLink, egress filtering, managed databases.
- `GitOps` (`Argo CD`), 安全修補, `SIEM` 整合, 以及高安全環境的架構合規.
- 能用 RFC, 架構論壇與取捨分析建立跨團隊標準.
- 習慣產出 runbook, 系統設計與開發者指南.
- 輔導直屬團隊以外的工程師, 並幫助他們有可衡量的職涯進展.

`加分要求 (Preferred)` — 原文 `Preferred Qualifications`:

- OpenBao 或 HashiCorp Vault.
- 分散式 SQL: YugabyteDB, CockroachDB 或 Google Cloud Spanner.
- 高可用且高度管制的環境: 政府, 國防或 fintech.
- SLO 與 SLI, 以及事故管理領導.
- AI 輔助軟體開發的 guardrail 與工具.
- 對 CNCF 或開源基礎設施的主動貢獻.

`其他條件 (Other)`:

- 平等就業, 休假與視職務而定的彈性工作. 沒有薪資數字.
- Greenhouse 職族是 Software Engineer, 雇用類型 Full-time.
- 標題同時有 Senior 與 Staff, 內文沒有兩套要求. 這不是兩則獨立 JD.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 3 年以上 mission-critical OpenShift 或同等 Kubernetes 平台年資 | 規模 / 職級 | 不能把五個月寫成三年. 下一份工作若是平台職, 才開始累積 | 一年以上 |
| OpenShift 4.x, Istio Ambient, SPIFFE/SPIRE | 工具 | 可做實驗環境, 但補不上生產年資. 投遞前不要把實驗寫成生產 | 工具可短學, 生產證據不可 |
| AWS landing zone, Transit Gateway, PrivateLink, 出口過濾 | 技能 | 若沒有生產帳號就不要聲稱. 只能在面試分開已用與未用服務 | 需有帳號所有權的職位 |
| SIEM, PAM, 滲透測試修補, 跨組織 Terraform 模組庫 | 舉證 | 無既有材料. KMS 與 Fortify 不能改名成 SIEM | 不可在投遞前補上 |
| Staff 對多團隊平台的架構所有權 | 規模 / 職級 | Senior 也許只差工具, Staff 還差影響半徑. 內文沒有給 Senior 較低的門檻 | 中期 |

`缺了會怎樣`: 履歷篩選會停在 OpenShift 年資與 AWS 網路深度. 即使進到系統設計, identity 與多叢集容錯也沒有生產故事. 把 TSMC 五個月講太滿會在追問時失分.

`怎麼補`: 最高槓桿是問清 OpenShift 是否可替代. 若不可替代, 停止準備這一檔, 把時間放在已有 Kubernetes 與 GitOps 敘事, 但年資要求較短的平台職. 沒有捷徑把 SPIFFE 或 SIEM 補成硬性覆蓋.

`值不值得轉向`: 值得繼續走平台工程, 不值得為了 Singpass 的安全合規棧在投遞前轉去專職資安. 這一檔標出的是平台年資與全國服務的管制深度, 補法是在職累積, 不是改軌道.

## 角色評估 (Role Assessment)

`評估日期`: 2026-11-27

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | 標題寫 Senior/Staff, 職責是多叢集平台的架構負責人, 較靠近 Staff | `原文` principal architect for our multi-cluster container infrastructure, 以及跨團隊 RFC |
| 影響範圍 (Scope) | Singpass 全部產品團隊依賴的基礎, 全國身份服務的平台層 | `原文` every Singpass product team, national scale |
| 組織位置 | 內部平台, 但是國家關鍵服務的地基, 不是實驗產品 | `原文` resiliency, security compliance, zero downtime, multi-region failover |
| 業務壓力 | 多叢集, 零信任與開發者自助要同時成立, JD 沒有寫這是補離職還是新建 | `原文` 職責清單. `推論` 開缺原因未寫 |
| 成長天花板 | Staff 之上才是真正的 Principal 或平台主管. 標題已含 Senior, 內部等級需要問 | `推論` 同組織另有 Principal Platform Infrastructure Engineer, 但是 OEP 不是 Singpass |
| 風險與紅旗 | Senior 與 Staff 共用一份超高的工具清單, 可能用 Staff 的條件招 Senior 的人. 安全, 網格, 交付, 輔導寫在同一人身上 | `原文` 一份 Technical Capabilities 同時覆蓋 OCP, SPIFFE, TGW, SIEM, Argo CD |

`角色本質`: Singpass 容器平台的親手架構 IC, 用多叢集與工作負載身份換全國服務的不停機, 職稱帶卻同時賣 Senior 與 Staff.

## 機會 (Opportunities)

- `能力資產`: OpenShift 多叢集, workload identity, 以及被產品團隊使用的 Terraform 模組. 這三樣履歷都沒有.
- `軌道轉換`: 仍是雲平台, 但加上國家身份服務的管制環境. 不是客戶面向.
- `市場訊號`: 庫內 Kubernetes Staff 已有 OKX 一檔, 要求比這一檔少了 OpenShift 與 SPIFFE. `推論` GovTech 這則把平台 IC 的工具門檻寫得更死.
- `槓桿與網絡`: Singpass 在新加坡公共服務的辨識度高. 只有實際負責平台才轉得成履歷資產.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 確認 OpenShift 硬性與公民資格 | 1 週 | 兩者都不可談就改投其他平台職 |
| 寫一份 Kubernetes 年資表: Droi 約 10 個月, TSMC 5 個月, 中間沒有連續的平台職 | 3 天 | 數字與履歷月份一致 |
| 把 AWS 服務分成做過與沒做過 | 3 天 | landing zone, TGW, PrivateLink 在沒做過那邊 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 準備 GitOps 與 Istio 的真實範圍, 含只有五個月 | 面試前 | 能回答沒做過 Ambient 與 SPIFFE |
| 準備一個自助平台或共用框架被別隊使用的故事, 材料用 ByteDance 與 Change Healthcare 框架 | 面試前 | 不把框架說成 Terraform 模組庫 |
| 反問叢集數, 等級與 on-call | 第一輪 | 知道是 Senior 還是 Staff 的評量 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 畫出多叢集, 身份, 交付與出口控管的現況圖 | 全國尺度的韌性與合規 |
| 60 天 | 對一個租戶路徑提出可審查的改動, 不承諾零停機改造完成 | 自助與 GitOps |
| 90 天 | 該路徑有文件, 有監控, 並經過一次架構評審 | 標準能被其他團隊沿用 |

`1-3 年`:

```mermaid
flowchart LR
    A["現在: 短年資的 K8s 與 GitOps"] -->|"補上多年平台所有權"| B["Singpass Senior 或 Staff"]
    B -->|"多叢集與身份成為產品團隊預設"| C["身份平台 Principal"]
    B -->|"轉去雲端計畫的一線管理"| D["平台 Engineering Manager"]
```

到達下一步所需的證據:

- 一組被多個 Singpass 產品團隊使用的叢集與模組, 附事故與變更紀錄.
- 身份聯邦若沒有做成, 不應把這段寫成零信任專家.

## 我的對位敘事 (Positioning Angle)

順序: 12 年平台與雲, Terraform 與 Argo CD 的真實月份, Istio 只作為 TSMC 棧的一項, 然後停止. 主動處理 OpenShift 與 AWS 網路的空白. 不要為了對上 Staff 而把 Tech Lead 講成已經在做全國平台. 安全故事停在應用層, 不接 SIEM.
