---
company: "GovTech"
title: "Platform Infrastructure Engineer - Networking"
department: null
role_type: ic
role_facing: internal
domain: cloud_platform
job_post_id: "4007446201"
url: "https://jobs.careers.gov.sg/jobs/greenhouse/4007446201"
source: greenhouse
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: bachelor_cs
score: 56
status: not_applied
status_updated: 2026-12-07
---

# GovTech - Platform Infrastructure Engineer - Networking

[← 回到 GovTech 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `56 / 100`
>
> `結論`: 資深 IC, 分軌 `infra`. 有一項結構性缺口, 屬拉伸型, 面試有情報價值. 依 2026-12-07 規則評分: 履歷已列語言完整給分, 其他非硬性語言給 80%, Kubernetes 與 Terraform 只算部署使用. 命中: `Python`, `K8s / Terraform (部署層)`, `CI/CD`, `可觀測性`, `on-call / SLO`, `分散式系統`. 主要缺口: 企業基礎設施工具; LLM / RAG / 代理系統的生產舉證只有個人專案; `Kubernetes` / `Terraform` 在基礎設施職缺是核心, 履歷只到部署使用, 沒有叢集擁有權或 IaC 模組設計.
>
> `符合的部分`:
>
> - `OpenShift, Kubernetes, OVN-Kubernetes, CNI, Ceph storage networking, VXLAN, and EVPN experience is an advantage.`: Kubernetes (Istio) 與 Terraform 只到部署使用 (Droi, TSMC), 不主張叢集擁有權.
>
> - `Experience with network observability, monitoring, SLIs, SLOs, alerting, and capacity planning.`: DataDog, Prometheus, Grafana, EFK, Jaeger 追蹤皆在履歷.
>
> - `Experience with AI/ML workload networking including RDMA, InfiniBand, RoCE, GPU-direct communication, and network tuning for distributed training workloads.`: ByteDance 錢包資料層, 全球約 5M QPS / 單資料中心約 2M QPS, 跨資料中心備援與資料遷移.
>
> - `Education & Experience: Degree in Computer Science, Information Systems, Computer Engineering, or equivalent hands-on experience in a related field.`: 中央大學資工碩士, 東華大學資工學士.
>
> `不符合的部分`:
>
> - 企業基礎設施工具 (OpenShift, VMware, Windows, Cisco, BGP, SQL Server, Oracle 擇要) 履歷沒有 (`工具`).
>
> - LLM / RAG / 代理系統的生產舉證只有個人專案 (`舉證`).
>
> - `Kubernetes` / `Terraform` 在基礎設施職缺是核心, 履歷只到部署使用, 沒有叢集擁有權或 IaC 模組設計 (`工具`).
>
> - 公共部門領域與合規流程 (政府採購, 公共服務, 機構相關系統) 沒有直接經驗 (`舉證`).
>
> - 網路 (BGP, OpenShift 網路) 與 GPU 平台維運, 履歷沒有 (`技能`).
>
> `投遞前必問`:
>
> - 日常是平台建置還是維運值班; Kubernetes 與 Terraform 是否要求叢集擁有權.
>
> - 合約型態 (永久或定期合約) 與所屬機構的實際團隊.


## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | GovTech |
| 職稱 (Title) | Platform Infrastructure Engineer - Networking |
| 部門 (Department) | 未載明 |
| 角色類型 (Role Type) | `ic` · `internal` · `cloud_platform` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 地點 (Location) | Singapore |
| 職缺編號 (Job Post ID) | `4007446201` |
| 原始連結 (Original Link) | <https://jobs.careers.gov.sg/jobs/greenhouse/4007446201> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未載明 |
| 學歷要求 (Min Qualification) | 資訊相關學位 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

- GovTech is the lead agency driving Singapore’s Smart Nation initiatives and public sector digital transformation. As the Centre of Excellence for Infocomm Technology and Smart Systems (ICT & SS), GovTech develops the Singapore Government’s capabilities in Data Science & Artificial Intelligence, Application Development, Smart City Technology, Digital Infrastructure, and Cybersecurity.
- At GovTech, we offer you a purposeful career to make lives better where we empower our people to master their craft through robust learning and development opportunities all year round.
- Play a part in Singapore’s vision to build a Smart Nation and embark on your meaningful journey to build tech for public good. Join us to advance our mission and shape your future with us today!
- Learn more about GovTech at tech.gov.sg.

## 崗位職責 (Responsibilities)

- We are looking for a network engineer to design, implement, and operate the network infrastructure for our on-premises private cloud platform spanning multiple government data centres. This role involves hands-on delivery of production network services and active participation in establishing and evangelizing SRE practices including observability, incident response, and reliability engineering.
- Design, implement, and operate spine-leaf network topology with eBGP, ECMP, MLAG, multi-plane VRF architecture, routers, switches, firewalls, DNS, NTP, OpenShift networking (OVN-Kubernetes, ingress, load balancers), DWDM equipment, L3 and L2 EVPN, and telco circuits for inter-site connectivity.
- Implement network security zones, firewall policies, ACLs, traffic segmentation, design CI/CD processes and out-of-band zones to ensure traceability, accountability, and speed of rollback, and automate network configuration using Ansible, Python, and/or infrastructure-as-code, and integrate with platforms/dashboards.
- Establish network observability, SLIs, SLOs, monitoring, alerting, capacity planning, develop runbooks, and participate in SRE on-call rotation, incident response, and blameless postmortems.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求段:

- Education & Experience: Degree in Computer Science, Information Systems, Computer Engineering, or equivalent hands-on experience in a related field.
- Understanding of spine-leaf topology, eBGP, iBGP, ECMP, MLAG, VRF isolation, routing, switching, VLANs, TCP/IP, DNS architecture, NTP architecture, DHCP, TLS, load balancing, Ansible, Python, Prometheus, syslog, and OpenTelemetry.
- Experience in designing, implementing, operating, and automating data centre networks using infrastructure-as-code workflows.
- Understanding design of eBGP configuration including AS-path, route filtering, and multi-path load balancing.
- Ability to troubleshoot complex network issues using packet capture, protocol analysis, and BGP debugging tools.
- CCIE or equivalent industry certification preferred.
- Understanding of DNS and NTP architecture design.
- Multi-site or multi-data-centre network design with DNS, WAN routing, and failover.
- Network performance tuning including MTU optimisation, jumbo frames, and QoS policies.
- Experience with network observability, monitoring, SLIs, SLOs, alerting, and capacity planning.
- Experience developing runbooks, participating in SRE on-call rotation, and driving reliability improvements from incident analysis.
- Experience with AI/ML workload networking including RDMA, InfiniBand, RoCE, GPU-direct communication, and network tuning for distributed training workloads.
- Knowledge/Hands-on with DWDM equipment is an advantage.
- OpenShift, Kubernetes, OVN-Kubernetes, CNI, Ceph storage networking, VXLAN, and EVPN experience is an advantage.
- Appreciation of data centre cabling and equipment design standards such as ANSI/TIA-568-D and EIA-310-E / IEC 60297-3-100 is an advantage.
- Familiarity with modern software engineering practices — clean code, code review, testing strategies, and version control discipline — and experience with AI-assisted coding workflows including Spec-Driven Development (SDD), prompt engineering for code generation, and the use of AI coding tools (e.g. GitHub Copilot, Claude Code) in an engineering context.

`加分要求 (Preferred)` — 原文加分段:

- 原文沒有獨立的加分項.

`其他條件 (Other)`:

- 地點: Singapore. 新加坡 PR 不需簽證或擔保.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 企業基礎設施工具 (OpenShift, VMware, Windows, Cisco, BGP, SQL Server, Oracle 擇要) 履歷沒有 | `工具` | 面試時以等價概念 (Kubernetes 部署, Linux, PostgreSQL) 對照 | 1-3 個月 |
| LLM / RAG / 代理系統的生產舉證只有個人專案 | `舉證` | 把個人 Agent SDK 專案整理成可展示的 repo 與數據 | 2-6 週 |
| `Kubernetes` / `Terraform` 在基礎設施職缺是核心, 履歷只到部署使用, 沒有叢集擁有權或 IaC 模組設計 | `工具` | 整理 Argo CD + Terraform 的部署案例, 面試時主動界定範圍 | 1-3 個月 |
| 公共部門領域與合規流程 (政府採購, 公共服務, 機構相關系統) 沒有直接經驗 | `舉證` | 以支付資料層的合規與資料駐留經驗說明相鄰 | 2-6 週 |
| 網路 (BGP, OpenShift 網路) 與 GPU 平台維運, 履歷沒有 | `技能` | 無短期補法 | 6 個月以上 |

`缺了會怎樣`: 面試很可能在職級與技能缺口上被深追, 分數 `56` 屬拉伸型.

`怎麼補`: 最高槓桿的單一動作是先確認該缺口是否為硬性要求, 再決定是否投.

`值不值得轉向`: 可作為打聽團隊與薪帶的拉伸投遞, 不建議當主投.

## 我的對位敘事 (Positioning Angle)

先講與 JD 最貼近的事實: Kubernetes (Istio) 與 Terraform 只到部署使用 (Droi, TSMC), 不主張叢集擁有權. 再講規模與可靠性: ByteDance 錢包資料層約 5M QPS, 99.99% SLO. 弱點要主動處理: 企業基礎設施工具 (OpenShift, VMware, Windows, Cisco, BGP, SQL Server, Oracle 擇要) 履歷沒有. 不宣稱履歷沒有的經驗.
