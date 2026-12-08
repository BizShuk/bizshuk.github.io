---
company: "GovTech"
title: "Senior Data Engineer (NEA)"
department: null
role_type: ic
role_facing: internal
domain: data_ai
job_post_id: "4007715201"
url: "https://jobs.careers.gov.sg/jobs/greenhouse/4007715201"
source: greenhouse
posted: null
expiry: null
fetched: 2026-12-07
created: 2026-12-07
min_years: 3
education: null
score: 72
status: not_applied
status_updated: 2026-12-07
---

# GovTech - Senior Data Engineer (NEA)

[← 回到 GovTech 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-07, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `72 / 100`
>
> `結論`: 資深 IC, 分軌 `infra`. 硬性要求達標但有領域或工具缺口, 值得投, 需準備說法. 依 2026-12-07 規則評分: 履歷已列語言完整給分, 其他非硬性語言給 80%, Kubernetes 與 Terraform 只算部署使用. 命中: `Python`, `訊息佇列`, `資料庫`, `CI/CD`, `可觀測性`, `on-call / SLO`. 主要缺口: 具名資料平台工具; LLM / RAG / 代理系統的生產舉證只有個人專案; 公共部門領域與合規流程.
>
> `符合的部分`:
>
> - `Strong proficiency in Python and SQL`: 履歷列有 Python (腳本與簡單功能測試); 敘事不寫成生產主力, 通用 Python 要求算命中.
>
> - `Familiarity with messaging and event-streaming technologies such as IBM MQ, Azure Event Hubs, Apache Kafka or equivalent`: ByteDance 承載 Kafka / RocketMQ 訊息, 最高 100k QPS.
>
> - `Experience designing and operating production-grade data pipelines`: CI/CD: Droi 的 Jenkins, Docker, Kubernetes 流程, TSMC 的 Argo CD GitOps 與 Azure DevOps, Terraform, Ansible.
>
> - `Experience implementing monitoring, logging and observability solutions`: DataDog, Prometheus, Grafana, EFK, Jaeger 追蹤皆在履歷.
>
> - `Platforms that help officers build a common operational picture by bringing together environmental, operational and public feedback data to support faster investigations and decision-making during environmental incidents.`: 履歷技能欄列有 on-call 與事故處理, SLO / SLA; ByteDance 設定 99.99% 可用性 SLO.
>
> - `Hands-on experience with Databricks, Apache Spark or similar distributed data processing technologies`: ByteDance 錢包資料層, 全球約 5M QPS / 單資料中心約 2M QPS, 跨資料中心備援與資料遷移.
>
> - `Implement automated testing, CI/CD and deployment best practices`: 單元測試 (mock), 整合測試, 壓測與容量規劃, 覆蓋率 90% 以上.
>
> `不符合的部分`:
>
> - 具名資料平台工具 (Databricks, Snowflake, Spark, Flink, Airflow, dbt 擇要) 沒有生產舉證 (`工具`).
>
> - LLM / RAG / 代理系統的生產舉證只有個人專案 (`舉證`).
>
> - 公共部門領域與合規流程 (政府採購, 公共服務, 機構相關系統) 沒有直接經驗 (`舉證`).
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
| 職稱 (Title) | Senior Data Engineer (NEA) |
| 部門 (Department) | 未載明 |
| 角色類型 (Role Type) | `ic` · `internal` · `data_ai` |
| 分軌 (Track) | `infra` (平台, 基礎設施, 可靠性或資料平台工程) |
| 地點 (Location) | Singapore |
| 職缺編號 (Job Post ID) | `4007715201` |
| 原始連結 (Original Link) | <https://jobs.careers.gov.sg/jobs/greenhouse/4007715201> |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `3 年以上` |
| 學歷要求 (Min Qualification) | 未載明 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-07) |
| 抓取日期 (Fetched) | 2026-12-07 |
| 建立日期 (Created) | 2026-12-07 |

## 團隊背景 (Team Context)

- The Government Technology Agency (GovTech) is the lead agency driving Singapore’s Smart Nation initiatives and public sector digital transformation. As the Centre of Excellence for Infocomm Technology and Smart Systems (ICT & SS), GovTech develops the Singapore Government’s capabilities in Data Science & Artificial Intelligence, Application Development, Smart City Technology, Digital Infrastructure, and Cybersecurit…
- At GovTech, we offer you a purposeful career to make lives better. We empower our people to master their craft through continuous and robust learning and development opportunities all year round. Our GovTechies embody our Agile, Bold and Collaborative values to deliver impactful solutions.
- GovTech aims to transform the delivery of Government digital services by taking an "outside-in" view, putting citizens and businesses at the heart of everything we do. Play a part in Singapore’s vision to build a Smart Nation and embark on your meaningful journey to build tech for public good.
- Join us to advance our mission and shape your future with us today!
- Learn more about GovTech at tech.gov.sg
- GovTech builds digital products for the Singapore Government. We are hiring a Data Engineer to support NEA's environmental protection and incident response mission.

## 崗位職責 (Responsibilities)

- Platforms that help officers build a common operational picture by bringing together environmental, operational and public feedback data to support faster investigations and decision-making during environmental incidents.
- Capabilities that integrate environmental monitoring systems, sensor networks, weather information, public feedback and operational datasets into trusted and actionable information for officers, analysts and management.
- Environmental Intelligence & Data Products
- Data products that transform fragmented data into trusted, decision-ready insights for operational response, reporting, advanced analytics and future AI-enabled use cases.
- A) Systems & Data Integration
- Design and develop scalable backend services and APIs to integrate environmental monitoring systems, sensor networks, public feedback platforms and operational systems
- Build reliable data ingestion capabilities for internal and external data sources
- Develop data integration services that support the timely exchange of environmental and operational data across multiple systems
- Implement robust error handling, retry mechanisms and observability practices to ensure operational reliability
- Ensure data quality, traceability and lineage across critical environmental datasets
- B) Data Platform & Engineering
- Build and maintain batch and near real-time data pipelines that process environmental, operational and public feedback data
- Design scalable data models that support incident investigations, operational reporting and analytics use cases
- Transform fragmented datasets into trusted, consumable and decision-ready data products
- Optimise pipeline performance, reliability and scalability to support mission-critical operations
- Monitor, troubleshoot and resolve production data issues to maintain platform health
- C) Analytics & Intelligence Enablement
- Develop curated datasets that support operational dashboards, investigative workflows and management reporting
- Partner with Product Managers, engineers, analysts and NEA stakeholders to translate business needs into data products
- Enable self-service analytics through discoverable, well-governed and trusted data assets
- Support environmental intelligence, advanced analytics, modelling and future AI-enabled use cases
- Identify opportunities to improve data accessibility, usability and decision-making across the organisation
- Implement automated testing, CI/CD and deployment best practices
- Maintain platform monitoring, alerting and operational health dashboards

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文要求段:

- 3-8 years of experience in Data Engineering, Software Engineering or related fields
- Experience designing and operating production-grade data pipelines
- Comfortable working with product managers, engineers, analysts and business stakeholders
- Able to work independently in ambiguous problem spaces
- Strong analytical and problem-solving skills
- Data Engineering & Data Platforms
- Strong proficiency in Python and SQL
- Experience designing and building ETL / ELT pipelines
- Strong understanding of data modelling, data warehousing and data lake architectures
- Hands-on experience with Databricks, Apache Spark or similar distributed data processing technologies
- Systems Integration & Real-Time Processing
- Experience designing and developing APIs, backend services and data integration solutions
- Experience integrating data from operational systems, sensor networks and external data sources
- Familiarity with messaging and event-streaming technologies such as IBM MQ, Azure Event Hubs, Apache Kafka or equivalent
- Experience building near real-time or streaming data pipelines
- Experience working with cloud-native architectures and managed cloud services
- Familiarity with CI/CD, Git and DevOps practices
- Experience implementing monitoring, logging and observability solutions

`加分要求 (Preferred)` — 原文加分段:

- Experience working with environmental, scientific or geospatial datasets
- Experience integrating IoT devices, environmental monitoring systems or sensor networks
- Experience supporting mission-critical operational systems

`其他條件 (Other)`:

- 地點: Singapore. 新加坡 PR 不需簽證或擔保.

## 我的對位敘事 (Positioning Angle)

先講與 JD 最貼近的事實: 履歷列有 Python (腳本與簡單功能測試); 敘事不寫成生產主力, 通用 Python 要求算命中. 再講規模與可靠性: ByteDance 錢包資料層約 5M QPS, 99.99% SLO. 弱點要主動處理: 具名資料平台工具 (Databricks, Snowflake, Spark, Flink, Airflow, dbt 擇要) 沒有生產舉證. 不宣稱履歷沒有的經驗.
