---
company: "Jane Street"
title: "Linux Engineer"
department: "IT and Systems Engineering"
role_type: ic
role_facing: internal
domain: low_latency_trading
job_post_id: "5701269002"
url: "https://www.janestreet.com/join-jane-street/apply/5701269002?gh_jid=5701269002"
source: greenhouse
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: null
education: bachelor_stem
score: 55
status: not_applied
status_updated: 2026-12-07
---
# Jane Street - Linux Engineer

[← 回到 Jane Street 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `55 / 100`
>
> `結論`: Jane Street 新加坡 Linux Engineer: 維護與改進支撐交易生產系統的 Linux 平台, 工作含核心效能除錯, 管理工具開發, 部署自動化, 設定管理與監控. 要求 Unix 內部機制深入知識 (C, sockets, 虛擬記憶體, 行程生命週期), 網路協定基礎, gdb / perf / DTrace / eBPF / SystemTap, 以及任一語言程式能力. 履歷的 Linux 與自動化對得上, 但 OS 內部機制與核心層除錯是缺口, 因為近年經驗偏應用與資料層. 分軌: `infra`.
>
> `符合的部分`:
>
> - `Fluency with the Unix command line and shell scripting`: Bash, Linux 長期使用, Droi 時期的 Linux 與 Nginx.
> - `Programming experience in any language`: Go / Java 為主.
> - `Basic understanding of network protocols`: TCP / HTTP 等日常使用.
> - `Deployment automation, configuration management`: Terraform, Ansible, GitOps.
> - `Strong troubleshooting`: 事故根因追查, 指標與追蹤.
> - OCaml 不要求, 可學.
>
> `不符合的部分`:
>
> - `Deep knowledge of operating system fundamentals, especially Linux` 與 `systems programming concepts like C, sockets, virtual memory, process life cycle`: 近年未做 OS 層, C 沒有實務.
> - `gdb, perf, DTrace, eBPF or SystemTap` 剖析 / 除錯工具: 沒有實務.
> - 無交易生產 Linux 平台經驗.
>
> `投遞前必問`:
>
> - 核心層除錯在日常工作的比例.
> - 此職缺偏系統管理還是系統程式.
> - 新加坡薪幅與獎金 (JD 未揭露).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Jane Street (全球量化自營交易與做市商) |
| 職稱 (Title) | Linux Engineer |
| 部門 (Department) | IT and Systems Engineering |
| 角色類型 (Role Type) | `ic` · `internal` · `low_latency_trading` |
| 分軌 (Track) | `infra` (Linux 平台, 部署自動化, 核心層除錯) |
| 地點 (Location) | 新加坡 (Singapore) |
| 職缺編號 (Job Post ID) | Greenhouse `5701269002` |
| 原始連結 (Original Link) | [Jane Street careers](https://www.janestreet.com/join-jane-street/apply/5701269002?gh_jid=5701269002) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未載明 |
| 學歷要求 (Min Qualification) | Bachelor’s degree in Computer Science, Software Engineering or other technical discipline (or equivalent experience) |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

Greenhouse 首次發佈 2021-11-16, updated_at 2026-11-25. 屬 IT and Systems Engineering. 職缺描述日常可能是除錯核心效能, 開發管理工具, 或即時解決生產問題.

## 崗位職責 (Responsibilities)

- Linux Engineers work with the critical infrastructure underlying the rest of the firm’s technology. Members of this group are hard-working Systems Engineers, Administrators and Programmers, tasked with maintaining and improving the platform that powers Jane Street's production trading systems. Our mix of in-house and open source software allows you to investigate and innovate a…
- Deployment automation, scalable configuration management, and obsessive monitoring are the focus of some of our ongoing projects. We automate as much of our work as we can, but not because we are lazy. We find that automation reduces our error rate and overall workload - plus, we think it's fun.
- Working in our group provides opportunities for involvement with almost every other facet of the company. We work directly with colleagues in Trading, Technology, and Operations to build and maintain systems with a firm-wide scope. Using feedback from other groups and our custom monitoring tools, we strive to resolve production issues quickly, perform comprehensive root-cause a…

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文:

- Bachelor's degree in Computer Science, Software Engineering or other technical discipline (or equivalent experience)
- Clear and concise communication skills, as well as the ability to efficiently analyze and deconstruct technical problems
- Deep knowledge of operating system fundamentals, especially Linux
- Fluency with the Unix command line and shell scripting
- Practical experience with modern Linux systems and systems programming concepts like C, sockets, virtual memory, and the process life cycle
- Basic understanding of network protocols
- Strong troubleshooting skills and knowledge of profiling/debugging tools such as gdb, perf, DTrace, eBPF or SystemTap
- Programming experience in any language (functional languages a plus)
- Fluent in English

`加分要求 (Preferred)` — 原文:

- (原文未列)

`其他條件 (Other)`:

- `source` 寫 `greenhouse`, 2026-12-07 以 Greenhouse board API (`janestreet`) 抓取, 當日仍列於職缺清單.
- 地點含新加坡: 新加坡 (Singapore).

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| OS 內部機制 (虛擬記憶體, 行程, 核心) | 技能 | 沒有近期實務; 投遞前複習並做小型 perf / eBPF 練習 | 1-2 個月 |
| C 與 sockets 系統程式 | 技能 | 沒有實務; 可用 Go 的網路程式類比 | 1-2 個月 |
| gdb / perf / eBPF 工具 | 工具 | 沒有; 先學 perf 與 eBPF 基本 | 1 個月 |

`缺了會怎樣`: 面試很可能深挖 OS 與核心層題目, 這是履歷最薄的部分, 容易被擋.

`怎麼補`: 最高槓桿動作: 先複習 Linux 行程, 記憶體, 網路堆疊, 並用 perf 在自己的服務上做一次剖析再投.

`值不值得轉向`: 看情況. 與基礎設施軌道相關, 但 OS 內部深度要求高, 建議排在其他 Jane Street 職缺之後.

## 我的對位敘事 (Positioning Angle)

主軸走 `Linux 長期使用, 自動化, 部署, 事故根因追查`. 承認 OS 內部機制近年沒有深入, 不可聲稱核心除錯經驗; C 與 eBPF 不可寫成有用過.
