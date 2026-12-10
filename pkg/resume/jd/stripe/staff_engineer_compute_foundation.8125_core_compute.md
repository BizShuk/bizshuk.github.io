---
company: "Stripe"
title: "Staff Engineer, Compute Foundation"
department: "8125 Core Compute"
role_type: staff_ic
role_facing: internal
domain: cloud_platform
job_post_id: "8238733"
url: "https://stripe.com/jobs/search?gh_jid=8238733"
source: greenhouse
posted: 2026-10-06
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: 10
education: null
score: 58
status: not_applied
status_updated: 2026-12-10
---
# Stripe - Staff Engineer, Compute Foundation

[← 回到 Stripe 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `58 / 100`
>
> `結論`: Stripe Compute Foundation Staff (主機映像, 套件分發, 核心與 OS 設定, 開機流程), 是主機基礎設施本業, 履歷沒有 OS / kernel 層經驗, 結構性缺口. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `支付與金融交易`: ByteDance 錢包資料層: 對帳, 交易一致性, 跨資料中心交易資料備援, 約 5 億用戶, `20k` DB TPS.
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `災備與資料遷移`: 跨資料中心災備框架 (binlog, RPO ≤1 分鐘, RTO 5 分鐘), 約 25 天線上零停機用戶級資料遷移.
> - `AWS`: AWS Solutions Architect Associate (2018), Change Healthcare 的 AWS 專案 (S3, Lambda, SQS, SNS, RDS) 與自寫 Lambda 框架.
>
> `不符合的部分`:
>
> - `資安專業 (偵測, 事件應變, 滲透, IAM)`: 履歷沒有資安本業, 只有 JWT, KMS, Fortify 修復等應用層安全處理.
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `Azure 雲端`: 履歷只有 Azure DevOps 流水線, 沒有 Azure 雲端服務實作.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
> - 刊登日 2026-10-06 已超過 60 天, 但官方頁面抓取當日 (2026-12-10) 仍列出; 投遞前要確認仍開放.
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Stripe |
| 職稱 (Title) | Staff Engineer, Compute Foundation |
| 部門 (Department) | 8125 Core Compute |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `cloud_platform` |
| 分軌 (Track) | `infra` |
| 職級 (Level) | Staff |
| 地點 (Location) | Sydney / Melbourne, Australia |
| 職缺編號 (Job Post ID) | `8238733` |
| 原始連結 (Original Link) | [Greenhouse](https://stripe.com/jobs/search?gh_jid=8238733) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 10+ 年 (原文) |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-10-06 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Who we are

## 崗位職責 (Responsibilities)

- Own the foundation of Stripe’s compute fleet: Stripe’s services rely on host infrastructure that boots reliably, receives accurate configurations, and operates safely. Your decisions will directly shape the base operating system, package ecosystems, security posture, and bootstrap behavior of Stripe’s fleet.
- Lead active architectural transformations: The team is driving key platform evolutions, including modernizing the OS configuration layer, containerizing workloads, scaling machine image distribution across multi-cloud regions, and streamlining OS upgrades and critical security patching.
- Drive broad, end-to-end host lifecycle ownership: Work across the entire host lifecycle - from image construction, package distribution, kernel and OS configuration, early boot/systemd, storage, networking initialization, and workload readiness. You will tackle complex engineering challenges that balance reliability, security, compliance, developer experience, and performance.
- Your judgment prevents fleetwide incidents: Changes to machine images, packages, kernels, bootstrap systems, and host configuration can have broad consequences. You will design validation, canarying, rollout, health-evaluation, and rollback mechanisms that contain blast radius and make foundational infrastructure changes safer.
- Agency to shape technical strategy: As a Staff engineer, you will set technical direction for the team’s systems, author designs that span multiple teams, mentor engineers and be the person engineering managers and engineers rely on for the technical north-star.
- Lead large, ambiguous infrastructure projects from initial design through production launch, broad adoption, and long-term operation. Define the architecture and success criteria, sequence the work, resolve technical ambiguity, coordinate cross-team dependencies, and shepherd projects to measurable impact.
- Set technical direction for the evolution of Stripe’s host infrastructure, including how machine images are built, validated, distributed, and operated. Guide thoughtful decisions about when to containerize workloads and when host-based approaches remain appropriate.
- Design systems and practices that make broad infrastructure changes safe and predictable. Establish strong validation, staged rollout, observability, and rollback capabilities. Build guardrails that prevent unhealthy changes from progressing and give operators clear, actionable information when failures occur.
- Lead incident response for the systems the team owns. Systematically reduce operational toil and make reliability, security, debuggability, and maintainability first-class properties of the platform.
- Partner with technical leaders across infrastructure, security, compliance, and service teams to represent the Imaging team’s perspective and align on shared technical direction. Build strong relationships with partner teams and lead work that crosses organizational and system boundaries.
- Lead critical design reviews and establish standards for the safety, reliability, operability, and usability of Stripe’s host infrastructure. Mentor senior engineers through high-stakes architectural decisions. Raise the quality of designs and implementations through hands-on coding, code review, debugging, and operational leadership.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求區:

- We’re looking for someone who meets the minimum requirements to be considered for the role. If you meet these requirements, you are encouraged to apply. The preferred qualifications are a bonus, not a requirement.
- 10+ years of professional software engineering experience, with a demonstrated track record of designing and shipping production infrastructure systems of significant scale and complexity.
- Proven ability to lead large, ambiguous infrastructure projects end-to-end - from technical design through delivery - including managing cross-team dependencies and coordinating migrations across many consuming teams.
- Deep expertise in Linux systems, including boot and initialization, systems, processes, networking, filesystems, storage, packages, and production debugging.
- Strong foundations in cloud compute infrastructure, including machine images, virtual machines, autoscaling fleets, launch configuration, block storage, IAM, health evaluation, and multi-region operation in AWS, Azure, or an equivalent environment.
- Experience designing or operating fleet-scale image, host-management, configuration-management, or infrastructure-provisioning systems.
- Experience with safe infrastructure rollout practices, including automated validation, canarying, progressive rollout, health evaluation, rollback, and blast-radius containment.
- Strong background in service reliability and operational excellence: demonstrated ability to lead incident response, reduce toil, and build systems that are reliable, debuggable, and maintainable by a team.
- Track record of broad technical impact across multiple large systems: fluency across a complex codebase, force- multiplier effect through code review and mentorship, and the ability to set technical direction for a team rather than just execute within it.

`加分要求 (Preferred)` — 原文加分區:

- Experience building modern image-based, immutable, or declarative infrastructure platforms.
- Expertise with containers, Kubernetes, and migrating VM-based workloads to managed platforms
- Experience operating large-scale Linux fleets across AWS, Azure, or multiple regions.
- Familiarity with progressive delivery, automated validation, fleet health signals, and rollback systems.
- Experience modernizing legacy configuration-management or host-provisioning systems.
- Knowledge of OS security patching, software supply-chain security, and artifact provenance.
- Strong developer-platform instincts, with experience building safe abstractions and self-service workflows.

`其他條件 (Other)`:

- 地點 / 出勤: Sydney / Melbourne, Australia.
- 2026-12-10 由 Greenhouse 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 資安專業 (偵測, 事件應變, 滲透, IAM) | 領域 | 補資安基礎與一個偵測專案 | 6-12 個月 |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |
| Azure 雲端 | 技能 | 補 Azure 基礎與一個部署專案 | 1-2 個月 |

`缺了會怎樣`: 可靠度 / 平台類職缺, 對上履歷的 99.99% SLO, on-call, 容量規劃與災備; Kubernetes 與 Terraform 只有部署層經驗, 不是平台擁有者. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 補 Kubernetes 平台擁有者經驗; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `支付與金融交易 + 分散式系統與高流量 + 可靠度與事故處理`. 不可主張: C++ / Rust 生產經驗; Kubernetes / Terraform 平台擁有權 (只有部署層). 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
