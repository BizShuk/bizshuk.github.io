---
company: "Canva"
title: "Staff Software Engineer - Export"
department: "Information Technology"
role_type: staff_ic
role_facing: internal
domain: null
job_post_id: "6000000001591054"
url: "https://jobs.smartrecruiters.com/Canva/6000000001591054-staff-software-engineer-export"
source: direct
posted: 2026-11-19
expiry: null
fetched: 2026-12-10
created: 2026-12-10
min_years: null
education: null
score: 56
status: not_applied
status_updated: 2026-12-10
---
# Canva - Staff Software Engineer - Export

[← 回到 Canva 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-10, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `56 / 100`
>
> `結論`: Canva Export 的第二位 Staff Engineer: 主軸是 Chromium 為基礎的匯出渲染管線, 上游 Chromium 變更造成的渲染問題, PDF 無障礙 (PDF/UA, WCAG); 是渲染 / 瀏覽器引擎領域, 履歷沒有這條線, 通用分散式後端經驗只能接外圍. 有結構性缺口, 見缺口分析, 投遞前要評估值不值得.
>
> `符合的部分`:
>
> - `分散式系統與高流量`: ByteDance 錢包資料層: 全球約 `5M QPS`, 單資料中心約 `2M QPS`, `99.99%` 可用性 SLO, 2x 負載測試.
> - `可靠度與事故處理`: 約 3.5 年 on-call, 99.99% SLO, Redis 單分片事故與連鎖故障, DB 鎖競爭事故追查.
> - `Java / Spring`: Java (Spring Boot, Batch, Data, MVC) 約 4.5 年, Change Healthcare 主力.
> - `技術領導與標準`: 帶 3-6 人技術領導, code review 標準, RFC, 面試約 100 人.
> - `可觀測性`: DataDog / Prometheus / Grafana / EFK / Jaeger 實戰, 端到端監控 service, DB, binlog, MQ.
>
> `不符合的部分`:
>
> - `系統底層 / C++ / 嵌入式 / 多媒體`: 履歷沒有 C++ 或 Rust 生產經驗, 沒有嵌入式, 核心或多媒體堆疊經驗.
> - `機器學習 / 模型訓練`: 履歷只有 GPU 推論排程 (TSMC), 沒有模型訓練或 ML 產品經驗.
> - `前端 / TypeScript 全端`: 履歷前端是 JavaScript / React (Change Healthcare 時期), 近年沒有 TypeScript 或現代前端生產經驗.
>
> `風險與紅旗`:
>
> - 澳洲工作權: 使用者是新加坡 PR, 不具澳洲工作權, 在澳洲工作需要雇主擔保簽證 (見 [job-sources/australia.md](../../job-sources/australia.md)).
>
> `投遞前必問`:
>
> - 簽證擔保意願與時程 (使用者是新加坡 PR, 無澳洲工作權).
> - 薪帶原文未公開, 投遞前要問範圍 (不主動提供期望或現職薪資).

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Canva |
| 職稱 (Title) | Staff Software Engineer - Export |
| 部門 (Department) | Information Technology |
| 角色類型 (Role Type) | `staff_ic` · `internal` · `null` |
| 分軌 (Track) | `backend` |
| 職級 (Level) | Staff |
| 地點 (Location) | Sydney, Australia |
| 職缺編號 (Job Post ID) | `6000000001591054` |
| 原始連結 (Original Link) | [官方職缺頁](https://jobs.smartrecruiters.com/Canva/6000000001591054-staff-software-engineer-export) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | 未寫明年資 |
| 學歷要求 (Min Qualification) | 未另寫學位門檻 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-10) |
| 發佈日期 (Posted) | 2026-11-19 |
| 抓取日期 (Fetched) | 2026-12-10 |
| 建立日期 (Created) | 2026-12-10 |

## 團隊背景 (Team Context)

Company Description

## 崗位職責 (Responsibilities)

`原頁沒有明確分節, 以下為原文全文 (已移除公司福利與平等機會等範本段落)`:


`Company Description`:


`Job Description`:


`Hey, g'day, mabuhay, kia ora, 你好, hallo, vítejte!`:

- Thanks for stopping by. We know job hunting can be a little time consuming and you're probably keen to find out what's on offer, so we'll get straight to the point.

`What you'd be doing in this role`:

- As Canva scales, change continues to be part of our DNA. But we like to think that's all part of the fun. So this will give you the flavour of the type of things you'll be working on when you start, but this will likely evolve.
- You'd be the second Staff Engineer on Export, splitting the domain with our existing Staff Engineer so neither of us is a single point of failure on the hardest parts of the system.

`At the moment, this role is focused on`:

- Owning the technical direction of how Canva renders designs into files, including our Chromium-based export pipeline, and setting the architecture that keeps it reliable as both Canva's editor and Chromium itself keep moving
- Being the person the team turns to on the hardest rendering problems: upgrade breakages, rendering race conditions, and production incidents caused by upstream Chromium changes
- Deciding how we absorb upstream change rather than react to it, which covers monitoring and testing infrastructure that catches Chromium regressions before users do, and designs that survive Chromium's frequent output structure changes
- Setting the direction for PDF accessibility and compliance (PDF/UA, WCAG) across exported files for our Enterprise customers, and making the calls on how deeply we tag, where we draw the line, and what we build versus buy
- Leading on export reliability and performance at the scale of over 50 million weekly downloads, spanning format optimisation, distributed systems design, and the failure modes that only show up at that volume
- Raising the level of the engineers around you through design review, pairing on gnarly debugging sessions, and the kind of documentation that turns one person's Chromium knowledge into the team's
- Working across the Editing Platform group and beyond it, so that teams shipping new editor features know their work will hold up when someone hits download

`You're probably a match if`:

- You're comfortable in C++ when a problem takes you into a large third-party codebase, and you can build a clear picture of code you didn't write
- You're a strong Java backend engineer, that's what our product is built on
- You have a background in rendering pipelines, graphics programming, or print production systems
- You've owned a technical domain end to end: you set the architecture, made the trade-offs, and lived with the consequences
- You've debugged layered systems where the problem spans multiple codebases and languages, and you've led others through that kind of investigation
- You bring the engineers around you along with you, through mentoring, design review, and the standards you hold
- You've built or maintained systems where upstream dependencies change frequently, and you have a view on how to make that sustainable

`Nice to have`:

- You have deep experience with Chromium or another browser rendering engine, and you've worked inside it rather than just around it
- PDF specification knowledge, or experience with PDF generation and post-processing
- Experience with accessibility standards in document or file output

`About the team`:

- The Export team sits within the Editing Platform group and owns one of Canva's most critical workflows: transforming designs into downloadable files that users can share, print, and bring to life. Over 50 million people download their creations through us every week. We focus on three things: reliability users can count on, speed that keeps pace with their creativity, and flexibility across every format and use case.
- Beyond the main download flow, we power print production, enable AI model training, generate thumbnails, and make sure every new editor feature works seamlessly when someone hits that download button. As a Staff Software Engineer here, you'd be shaping how one of Canva's highest-leverage systems evolves, and the decisions you make will be felt by every team that ships something a user needs to download.

`Other stuff to know`:

- We make hiring decisions based on your experience, skills and passion, as well as how you can enhance Canva and our culture. When you apply, please tell us the pronouns you use and any reasonable adjustments you may need during the interview process.
- We celebrate all types of skills and backgrounds at Canva so even if you don't feel like your skills quite match what's listed above, we still want to hear from you!
- Please note that interviews are conducted virtually.

`Qualifications`:


`Additional Information`:


## 任職要求 (Requirements)

`硬性要求 (Must-have)` 與 `加分要求 (Preferred)`: 見上方崗位職責區的原文全文, 原頁沒有拆分.

`其他條件 (Other)`:

- 地點 / 出勤: Sydney, Australia.
- 2026-12-10 由 官方職缺頁 / 公開職缺 API 取回全文; 澳洲掃描批次 (job-sources/australia.md). 分數由規則式評分起算, 再依人工讀原文調整.

## 缺口分析 (Gap Analysis)

`缺什麼`:

| 缺口 | 類型 | 補法 | 可補期 |
| --- | --- | --- | --- |
| 系統底層 / C++ / 嵌入式 / 多媒體 | 技能 | 做低層 C++ / Rust 專案 | 6-12 個月 |
| 機器學習 / 模型訓練 | 技能 | 補 ML 工程專案與模型服務 | 6-12 個月 |
| 前端 / TypeScript 全端 | 技能 | 補 TypeScript 與 React 專案 | 2-3 個月 |

`缺了會怎樣`: 後端工程職缺, 主軸與履歷的 Go / Java 後端, 高流量與分散式系統同向. 履歷篩選時這些缺口容易被認為是領域不符, 即使通用後端與可靠度經驗相近.

`怎麼補`: 維持 Go / Java 後端主線, 補該公司領域知識; 最高槓桿動作是先確認簽證與是否值得轉向, 再決定投入.

`值不值得轉向`: 視簽證與意願而定, 非主投.

## 我的對位敘事 (Positioning Angle)

主軸走 `分散式系統與高流量 + 可靠度與事故處理 + Java / Spring`. 不可主張: RAG, 向量搜尋, Agent 評測或模型訓練經驗; C++ / Rust 生產經驗. 澳洲工作權要先確認, 否則不必進入評分後的投遞流程.
