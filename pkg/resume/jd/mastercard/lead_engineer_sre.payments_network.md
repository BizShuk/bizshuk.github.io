---
company: "Mastercard"
title: "Lead Engineer, Site Reliability Engineering"
department: "Payments Network SRE Team"
role_type: lead
role_facing: internal
domain: cloud_platform
job_post_id: "8680597"
url: "https://builtin.com/job/lead-network-engineer-site-reliability-engineering/8680597"
source: builtin
posted: 2026-09-15
expiry: 2026-10-15
fetched: 2026-11-24
created: 2026-09-22
min_years: 5
education: bachelor_cs
score: 78
status: not_applied
status_updated: 2026-09-22
---
# Mastercard - Lead Engineer, Site Reliability Engineering (Payments Network)

[← 回到 Mastercard 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-09-22, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `78 / 100`
>
> `結論`: `穩定度要求極高的核心支付網路 SRE / 網路穩定性職缺`. Mastercard 支付網路 SRE 團隊負責支撐國家級關鍵基礎設施的 24/7/365 不間斷運行。履歷在 Droi (Terraform, Ansible, K8s)、TSMC (Prometheus, Grafana, EFK) 與 ByteDance (跨 DC 通道治理、高可用系統 SLA) 累積了雄厚的維運卓越與系統容錯經驗。扣分點在於此職缺帶有偏重「實體/資料中心網路設備 (Cisco/Arista/Check Point) 與封包級分析 (Wireshark)」的傳統網路工程屬性。
>
> `符合的部分`:
>
> - `大規模高可用平台經驗`: 3 年以上電商/金融服務/大型 SaaS 平台經驗，ByteDance 錢包支付交易與高可用架構經歷完全達標。
> - `可觀測性與監控生態`: TSMC 期間實作 Prometheus、Grafana、EFK；深入理解 SLI/SLO 定義、Alerting、容量規劃與 Root-Cause Analysis (RCA)。
> - `基礎設施即代碼 (IaC) 與自動化`: 精通 Terraform 與 Ansible，Droi 與 TSMC 全面落地自動化維運與 GitOps。
> - `TCP/IP 網路底層原理`: 深刻理解分散式架構下的網路通訊、路由轉發與負載均衡機制。
> - `災難復原與演練`: 具備災害復原 (DR) 演練、維護後就緒認證 (Readiness Certification) 的工程經驗。
> - `彈性工作文化`: Mastercard DUO Tower (Bugis) 辦公環境，提供 Work-from-Elsewhere 與 Meeting-Free Days 等彈性福利。
>
> `不符合的部分`:
>
> - `實體網路交換設備專精`: JD 明列 Cisco, Arista, Check Point 等硬體交換機與防火牆之進階操作，履歷以軟體定義網路、K8s/Istio 與雲端 VPC 為主。
> - `封包級分析工具`: JD 要求常態使用 Wireshark 與 tcpdump 進行深層封包除錯，履歷日常工具以應用層與系統層可觀測性遙測為主。
> - `關鍵支付網路 On-Call`: 需輪值 24/7 核心支付網路待命。
>
> `投遞前必問`:
>
> - 團隊職責中「軟體工程/自動化 SRE」與「傳統網路硬體/資料中心運維」的具體工作比例。
> - 現有自動化自愈 (Self-healing) 機制與 AI 異常檢測工具的成熟度。
> - 新加坡 SRE 團隊與聖路易斯 (St. Louis) 全球維運中心 (GOC) 的協同模式。

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Mastercard (全球支付科技巨頭，覆蓋 200+ 國家) |
| 職稱 (Title) | Lead Engineer, Site Reliability Engineering |
| 部門 (Department) | Payments Network SRE Team |
| 角色類型 (Role Type) | `lead` · `internal` · `cloud_platform` |
| 地點 (Location) | 新加坡 (3 Fraser Street DUO Tower Level 17, Singapore 189352) |
| 職缺編號 (Job Post ID) | `8680597` |
| 原始連結 (Original Link) | <https://builtin.com/job/lead-network-engineer-site-reliability-engineering/8680597> |
| 薪酬 (Package) | 未公開（新加坡 Mastercard 同級行情約 SGD 140k - 195k 底薪 + 獎金 + RSU） |
| 最低年資 (Min Experience) | 5-10 年 SRE 或網路維運經驗，3 年以上金融/大型平台經驗 |
| 學歷要求 (Min Qualification) | Bachelor's in CS / Engineering 或同等實務經驗 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-09-22) |
| 抓取日期 (Fetched) | 2026-09-22 |

## 團隊背景 (Team Context)

Payments Network SRE 團隊全權負責 Mastercard 全球核心支付網路的執行期可用性 (Runtime Availability)。該平台作為多個國家的核心金融基礎設施，全年 24/7 不間斷運作，團隊透過高度工程化、自動化與可觀測性守護極限可用性。

## 崗位職責 (Responsibilities)

- 主導關鍵支付應用底層基礎設施的持續健康評估、效能調優、監控告警與容量規劃。
- 作為可觀測性倡導者，推動監控差距縮減，將系統遙測數據整合成單一全景視圖 (Single-pane-of-glass)。
- 主導重大事件審查 (RCA)，識別重複性故障模式並制定長期消除策略。
- 引入自動化與 AI 技術加速異常檢測，啟用自愈能力，縮短 MTTD 與 MTTM。
- 為新環境建設、災難復原演練 (DR) 與維護後狀態制定嚴謹的驗證計畫。
- 評估硬體、韌體與軟體升級路線圖，執行 PoC 驗證，參與關鍵系統輪值。

## 任職要求 (Requirements)

- 5-10 年 SRE 或相關運維經驗，至少 3 年支援電商、金融或大規模 SaaS 平台經驗。
- 具備深厚的 TCP/IP 網路知識，熟悉 Cisco, Arista 或 Check Point 等網路設備。
- 精通 Terraform, Ansible, Chef 等 IaC 與自動化工具。
- 熟練掌握 Dynatrace, Splunk, Datadog 等 APM 與可觀測性工具。
- 具備封包級除錯能力 (tcpdump, Wireshark)。
- 熟悉 Prometheus, Grafana, OpenTelemetry 監控生態，具備跨部門問題排查與架構優化能力。
