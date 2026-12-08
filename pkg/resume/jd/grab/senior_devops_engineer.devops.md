---
company: "Grab"
title: "Senior Devops Engineer"
department: null
role_type: ic
role_facing: internal
domain: cloud_platform
job_post_id: "744000157967176"
url: "https://jobs.smartrecruiters.com/Grab/744000157967176-senior-devops-engineer-"
source: direct
posted: "2026-10-27"
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: null
score: 71
status: not_applied
status_updated: 2026-12-07
---

# Grab - Senior Devops Engineer

[← 回到 Grab 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `71 / 100`
>
> `結論`: 資深 IC, 分軌 `infra`. 硬性要求達標但有領域或工具缺口, 值得投, 需準備說法. 依 2026-12-07 規則評分: 履歷已列語言完整給分, 其他非硬性語言給 80%, Kubernetes 與 Terraform 只算部署使用. 命中: `Go`, `Python`, `AWS`, `K8s / Terraform (部署層)`, `Docker / Linux`, `CI/CD`. 主要缺口: 企業基礎設施工具; LLM / RAG / 代理系統的生產舉證只有個人專案; `Kubernetes` / `Terraform` 在基礎設施職缺是核心, 履歷只到部署使用, 沒有叢集擁有權或 IaC 模組設計.
>
> `符合的部分`:
>
> - `Strong scripting and automation skills in Python and Bash; Go is a plus.`: ByteDance 錢包資料層以 Go (Kitex / gRPC) 建置微服務.
>
> - `Cloud engineering on Alibaba Cloud (Aliyun) and/or AWS with Terraform as the primary IaC tool.`: AWS (EC2, S3, RDS, SQS, SNS), AWS Solutions Architect Associate (2018/08), Change Healthcare 的 AWS Lambda 框架.
>
> - `Configuration management and reproducible environments (Ansible, Nix, Chef/Puppet, devcontainers or equivalent).`: Kubernetes (Istio) 與 Terraform 只到部署使用 (Droi, TSMC), 不主張叢集擁有權.
>
> - `Deep Linux (Ubuntu) systems knowledge: packaging, systemd, networking, storage, and troubleshooting from kernel to userspace.`: Docker 與 Linux, Droi 與 TSMC 的容器化部署.
>
> - `Strong CI/CD engineering with GitLab CI, Jenkins, GitHub Actions or similar, including cross-compilation and multi-architecture builds.`: CI/CD: Droi 的 Jenkins, Docker, Kubernetes 流程, TSMC 的 Argo CD GitOps 與 Azure DevOps, Terraform, Ansible.
>
> - `Comfortable being on-call and supporting engineers and field sites across time zones.`: 履歷技能欄列有 on-call 與事故處理, SLO / SLA; ByteDance 設定 99.99% 可用性 SLO.
>
> - `Experience working across APAC sites or with distributed, cross-border teams.`: ByteDance 錢包資料層, 全球約 5M QPS / 單資料中心約 2M QPS, 跨資料中心備援與資料遷移.
>
> `不符合的部分`:
>
> - 企業基礎設施工具 (OpenShift, VMware, Windows, Cisco, BGP, SQL Server, Oracle 擇要) 履歷沒有 (`工具`).
>
> - LLM / RAG / 代理系統的生產舉證只有個人專案 (`舉證`).
>
> - `Kubernetes` / `Terraform` 在基礎設施職缺是核心, 履歷只到部署使用, 沒有叢集擁有權或 IaC 模組設計 (`工具`).
>
> `投遞前必問`:
>
> - 日常是平台建置還是維運值班; Kubernetes 與 Terraform 是否要求叢集擁有權.


## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Grab |
| 職稱 (Title) | Senior Devops Engineer |
| 部門 (Department) | 未載明 |
| 角色類型 (Role Type) | `ic` · `internal` · `cloud_platform` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 地點 (Location) | Singapore, , Singapore |
| 職缺編號 (Job Post ID) | `744000157967176` |
| 原始連結 (Original Link) | <https://jobs.smartrecruiters.com/Grab/744000157967176-senior-devops-engineer-> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未載明 |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 崗位職責 (Responsibilities)

- The Robotics Technology team is a core part of Grab's long-term vision to build urban embodied AI. Our engineers take full ownership of the product lifecycle: designing and manufacturing hardware in-house, developing control and machine-learning systems, and rigorously testing in real-world conditions and production fleet operations. This is a fast-moving, multidisciplinary environment where software, hardware and d…
- Based in Singapore and China, our team offers opportunities to work on cutting-edge autonomy, deploy solutions in complex urban environments, and directly influence the future of last-mile logistics. If you're excited by tangible impact, large-scale systems and cross-functional engineering, you'll find meaningful challenges and rapid career growth here.
- We are looking for a DevOps Engineer to own the engineering environments our robotics team builds on — cloud, developer workstations, and the robots themselves. Our software runs on ARM64 computers on a moving vehicle, is developed and run on Ubuntu, macOS and Windows, and is built and operated from two engineering sites with different network and cloud constraints. Your job is to make those environments consistent,…
- Own and evolve developer environment tooling across Ubuntu, macOS and Windows — reproducible, declarative and version-controlled setups rather than wiki instructions.
- Build and maintain CI/CD pipelines for cloud services, backend systems and cross-compiled embedded/robot software, including ARM64 targets.
- Own container image and artifact strategy: registries, base images, caching, provenance and promotion between environments.
- Manage the on-robot software environment: OS images, system packages, dependency pinning, and safe rollout and rollback of host-level changes.
- Build and operate cloud environments and Infrastructure as Code across regions, including networking, identity and access management.
- Standardize and unify toolchains and environments across our engineering sites, while respecting the constraints that genuinely differ between regions.
- Evaluate, specify and support developer and compute hardware — workstations, GPUs, test rigs and onboard compute — and own the lifecycle around it.
- Automate what is currently manual: provisioning, onboarding, credential rotation, environment refreshes and routine operational tasks.
- Improve build and test speed, and treat engineer wait time as a first-class metric.
- Write and maintain runbooks and internal documentation, and coach engineers so that platform knowledge is shared rather than concentrated.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求段:

- Deep Linux (Ubuntu) systems knowledge: packaging, systemd, networking, storage, and troubleshooting from kernel to userspace.
- Practical experience managing macOS and Windows developer environments alongside Linux.
- Configuration management and reproducible environments (Ansible, Nix, Chef/Puppet, devcontainers or equivalent).
- Strong CI/CD engineering with GitLab CI, Jenkins, GitHub Actions or similar, including cross-compilation and multi-architecture builds.
- Docker and Kubernetes in production, plus artifact and registry management (Artifactory, Harbor or equivalent).
- Cloud engineering on Alibaba Cloud (Aliyun) and/or AWS with Terraform as the primary IaC tool.
- Strong scripting and automation skills in Python and Bash; Go is a plus.
- Solid networking and security fundamentals: VPNs and overlay networks, DNS, TLS/PKI, IAM and secret management.
- Experience supporting build systems for compiled software (CMake, Bazel, colcon or similar).
- Comfortable being on-call and supporting engineers and field sites across time zones.
- Strong ownership and bias for action; picks up the unglamorous work that unblocks everyone else.
- Service mindset: treats internal engineers as customers and measures success by their productivity.
- Excellent prioritization across a wide surface area — knows what to automate, what to defer and what to decline.
- Clear communicator and documenter who builds systems other people can operate.
- Collaborative across software, hardware, ML and operations teams.
- Comfortable working across two sites and cultures, and able to standardize without steamrolling legitimate local needs.

`加分要求 (Preferred)` — 原文加分段:

- Experience with ROS/ROS2 build and packaging (colcon, bloom, .deb pipelines, apt repositories).
- Embedded or edge fleet management: OTA update systems, device provisioning and remote access (balena, Mender, KubeEdge or equivalent).
- Experience with ARM64 and NVIDIA Jetson or comparable edge compute platforms.
- Endpoint management and compliance tooling (Jamf, Intune or equivalent) in an engineering context.
- Experience with hardware-in-the-loop rigs and lab infrastructure.
- Experience operating infrastructure across multiple regions, including cross-border network and compliance constraints.
- Experience working across APAC sites or with distributed, cross-border teams.
- If you like owning the whole toolchain — from the laptop an engineer opens in the morning to the image running on a robot that afternoon — and you want the mandate to make it coherent, we'd love to hear from you. Please apply with your resume and a brief note describing a developer environment or build system you standardized: what was inconsistent before, what you changed, and what it saved.

`其他條件 (Other)`:

- 地點: Singapore, , Singapore. 新加坡 PR 不需簽證或擔保.

## 我的對位敘事 (Positioning Angle)

先講與 JD 最貼近的事實: ByteDance 錢包資料層以 Go (Kitex / gRPC) 建置微服務. 再講規模與可靠性: ByteDance 錢包資料層約 5M QPS, 99.99% SLO. 弱點要主動處理: 企業基礎設施工具 (OpenShift, VMware, Windows, Cisco, BGP, SQL Server, Oracle 擇要) 履歷沒有. 不宣稱履歷沒有的經驗.
