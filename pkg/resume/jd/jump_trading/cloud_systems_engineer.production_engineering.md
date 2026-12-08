---
company: "Jump Trading Group"
title: "Cloud Systems Engineer | Production Engineering"
department: "Core Development (Production Engineering)"
role_type: ic
role_facing: internal
domain: cloud_platform
job_post_id: "8370626"
url: "https://www.jumptrading.com/hr/job?gh_jid=8370626"
source: greenhouse
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: bachelor_cs
score: 72
status: not_applied
status_updated: 2026-12-07
---
# Jump Trading - Cloud Systems Engineer | Production Engineering

[← 回到 Jump Trading Group 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `72 / 100`
>
> `結論`: Jump Trading 新加坡 / 香港 Production Engineering 的 Cloud Systems Engineer: 小而高影響的新團隊, 設計並營運獨立於 Jump 主要 on-prem 環境之外的雲端 / 生產 / HPC 風格工作負載基礎設施, 涵蓋網路, 身分, 運算, 儲存與監控, 並負責事故根因. 要求基礎設施通才 (Linux, DevOps, SRE), AWS / GCP / Azure 擇一, IaC (Terraform / Ansible / Salt), 監控 (Prometheus / Grafana), Bash 與 Python 腳本即可 (JD 明說不要求深入軟體工程), 沒有年資門檻. 履歷的 AWS, Terraform, Ansible, Prometheus / Grafana, Linux 與根因追查幾乎逐項對得上, 缺口是 HPC, 安全深度 (IAM, 加固, 稽核) 與 bare-metal. 分軌: `infra`.
>
> `符合的部分`:
>
> - `Broad, hands-on infrastructure generalist (Linux administration, DevOps, systems engineering, SRE)`: Droi 的 Linux / Docker / Jenkins / Terraform / Ansible 到 ByteDance 的資料層 SRE 與 on-call.
> - `Strong experience with at least one major cloud provider (AWS)`: AWS 長期使用 (EC2, S3, RDS, SQS, SNS), AWS Solutions Architect Associate.
> - `Infrastructure-as-code and configuration management (Terraform, Ansible)`: Terraform + Argo CD GitOps (TSMC), Terraform + Ansible (Droi). 屬部署使用層級.
> - `Monitoring and alerting (Prometheus, Grafana)`: 履歷明列 Prometheus, Grafana, DataDog, EFK, Jaeger.
> - `Proven track record of troubleshooting complex systems, root cause analysis across layers`: 資料庫鎖競爭事故以指標追到重試任務, 跨資料中心遷移與備援.
> - `Proficiency in Bash and Python scripting`: 通用 Python 與 Bash 腳本算命中; 敘事只寫腳本. `Deep software engineering experience is not required`.
> - `Experience designing and architecting systems`: 資料層架構, 跨資料中心備援框架設計.
> - Bonus 的 `Kubernetes`: 只算部署使用, 不可主張擁有權.
>
> `不符合的部分`:
>
> - `Deep understanding of Linux internals and networking fundamentals (TCP/IP, DNS, TLS, routing, load balancing)`: 應用層與服務網格 (Istio) 熟, 核心與路由層偏弱, 算部分覆蓋.
> - `Infrastructure security fundamentals (IAM, secrets, system hardening, audit logging)`: 有 KMS, secret 管理, Fortify 修補, 但沒有完整的加固與稽核負責經驗, 算部分覆蓋.
> - Bonus 的 HPC 與大型運算叢集, bare-metal / hybrid: 沒有.
> - 無交易或金融高可用環境 (Bonus).
>
> `投遞前必問`:
>
> - 此獨立雲端環境的用途 (研究, 風控, 備援) 與合規要求.
> - 是否需要 on-call 與交易時段責任.
> - 新加坡與香港職缺的實際工作地點.
> - 新加坡薪幅與獎金 (JD 未揭露).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Jump Trading Group (全球量化自營交易與做市商) |
| 職稱 (Title) | Cloud Systems Engineer | Production Engineering |
| 部門 (Department) | Core Development (Production Engineering) |
| 角色類型 (Role Type) | `ic` · `internal` · `cloud_platform` |
| 分軌 (Track) | `infra` (獨立於 on-prem 的雲端與 HPC 風格運算基礎設施) |
| 地點 (Location) | 新加坡 (Singapore) 或香港 |
| 職缺編號 (Job Post ID) | Greenhouse `8370626` |
| 原始連結 (Original Link) | [Jump Trading careers](https://www.jumptrading.com/hr/job?gh_jid=8370626) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未載明 |
| 學歷要求 (Min Qualification) | Bachelor’s degree in Computer Science or related (JD 或同類職缺一般條件) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

Greenhouse 首次發佈 2026-11-10, updated_at 2026-11-20, 屬 Core Development 的 Production Engineering. 團隊是新建的小團隊, 要求通才, 少監督下設計並營運系統.

## 崗位職責 (Responsibilities)

- Design, build, and maintain cloud infrastructure that operates independently of Jump's on-premises environment
- Architect resilient, reliable systems, with security considered as part of good design from the start
- Build independent infrastructure and controls that strengthen Jump's overall resilience
- Support production and HPC-style compute workloads in the cloud, including provisioning, scaling, performance, and cost
- Own a wide range of systems end to end, from networking and identity to compute, storage, and monitoring
- Lead root cause analysis on incidents until the true cause is found and fixed
- Improve monitoring, logging, and alerting so problems are detected and resolved quickly
- Apply infrastructure security best practices, including access management, secrets management, server hardening, and audit logging
- Pivot quickly to whatever needs fixing across the infrastructure, balancing competing priorities with minimal oversight
- Work with a globally distributed team to maintain high availability
- Other duties as assigned or needed

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Broad, hands-on experience as an infrastructure generalist, such as Linux administration, DevOps, systems engineering, or SRE
- Deep understanding of Linux internals and networking fundamentals, including TCP/IP, DNS, TLS, HTTP, routing, and load balancing
- Strong experience with at least one major cloud provider (AWS, GCP, or Azure), including networking, IAM, and compute services
- Working knowledge of infrastructure security fundamentals, such as IAM, secrets management, system hardening, and logging/audit
- A proven track record of troubleshooting complex systems and driving root cause analysis across multiple layers of the stack
- Experience designing and architecting systems, not just operating them
- Experience with infrastructure-as-code and configuration management tools such as Terraform, Ansible, or Salt
- Experience with monitoring and alerting tools such as Prometheus, Alertmanager, or Grafana
- Proficiency in Bash and Python scripting. Deep software engineering experience is not required
- Comfort working in a flat, fast-paced team
- Reliable and predictable availability

`加分要求 (Preferred)` — 原文:

- Exposure to HPC environments or large-scale compute clusters
- Experience with Kubernetes and containerized workloads
- Experience with bare-metal and hybrid infrastructure
- Additional depth in security, such as incident response or secure architecture design
- Experience in trading, financial services, or other high-availability environments

`其他條件 (Other)`:

- `source` 寫 `greenhouse`, 2026-12-07 以 Greenhouse board API (`jumptrading`) 抓取, 當日仍列於職缺清單.
- 地點含新加坡: 新加坡 (Singapore) 或香港.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| HPC / 大型運算叢集 | 領域 | 沒有; 以 GPU 推論排程 (TSMC) 作為接近經驗, 不可說成 HPC | 不必補 |
| 安全加固與稽核 | 技能 | 有 KMS / secret 管理, 補 IAM 與加固實作 | 1-2 個月 |
| Linux 核心與路由層 | 技能 | 複習 Linux 網路堆疊與 TLS / DNS / LB 故障排查 | 1-2 個月 |

`缺了會怎樣`: 履歷篩選風險低; 面試可能深挖網路與安全層, 這兩塊較薄.

`怎麼補`: 最高槓桿動作: 準備一個完整的雲端基礎設施設計案例 (網路, IAM, 運算, 儲存, 監控), 並補 Linux 網路與安全加固的複習.

`值不值得轉向`: 值得投. 條件與履歷的雲端 / 基礎設施主軸高度重疊, 年資不設限, 腳本層 Python 即可.

## 我的對位敘事 (Positioning Angle)

主軸走 `AWS, Terraform / Ansible 部署, Prometheus / Grafana, 事故根因追查, 跨資料中心設計`. Kubernetes 與 Terraform 只算部署使用, 不可主張擁有權. 不可寫 HPC 或安全加固負責人經驗. 通用 Python 只說腳本層.
