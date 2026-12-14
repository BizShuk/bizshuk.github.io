# Liu, Teng-Yuan (Shuk Liu)

<biz.shuk@gmail.com> · [LinkedIn](https://www.linkedin.com/in/bizshuk/) · [WhatsApp (+65 8012 9716)](https://api.whatsapp.com/send?phone=6580129716) · Last updated: 2026-12-14

> Singapore Permanent Resident (PR), based in Singapore · Notice period: 2 weeks (negotiable). 12+ years of experience in system architecture (organisation design included) and AI orchestration; interviewed ~100 engineers. Familiar with the majority of the tech stack, the SDLC and its methodologies.

## Skills

| Area | Detail |
| --- | --- |
| **Languages** | Golang, gRPC (Kitex); Java (Spring Boot, Batch, Data, MVC); JavaScript, HTML5, Bash, SQL, Python (scripting, functional tests) |
| **Infra & Data** | AWS (EC2, S3, RDS, SQS, SNS), Kubernetes (Istio), Terraform, GitOps (Argo CD), Ansible, Docker, Linux; MySQL, PostgreSQL, Redis, MongoDB, DynamoDB, Elasticsearch; Kafka, RocketMQ, RabbitMQ |
| **Observability & Test** | DataDog, Prometheus, Grafana, EFK, Jaeger; unit / integration / stress / load testing, capacity planning (>90% coverage) |
| **Architecture & AI** | Microservices, event-driven, HA, high concurrency (millions of QPS), payments / wallet, sharding & read/write splitting, SQL tuning, SOLID, CI/CD, TDD, SLO / SLA, incident handling, MLOps (GPU inference scheduling), multi-model AI & MCP / Agent SDK |
| **Leadership & Process** | Tech lead (ByteDance 3–6, Change Healthcare ~5, TSMC 2), RFC design docs, code review standards, hiring / interviewing, cross-team alignment; Scrum, Agile, Lean |
| **Certificates** | AWS Solutions Architect – Associate (2018/08) · TOEIC 830 (2019/01) |

## Work Experience

### AI Engineer — self-directed · 2026/06 ~ present

- Build with Gemini, Claude, GPT, Grok, MiniMax, DeepSeek, Qwen, and ElevenLabs across daily AI-native engineering workflows.
- Built a multi-provider Agent SDK exposing one unified interface using MCP and a Google GenAI ADK backend; orchestrated personal account, payment, and cloud infrastructure.
- Shipped iOS tool apps, a product service, a surfing tracker, and two voice agent prototypes (tutor, customer service) via AI-assisted development; integrating SEO and Google AdSense (in progress).

### Senior Software Engineer (Tech Lead) — ByteDance (TikTok PTE. LTD.), Singapore · 2023/01 ~ 2026/08

Owned the wallet data architecture roadmap and data SDLC, building Go/Kitex/gRPC microservices for reconciliation and transaction consistency (~20k DB TPS, >20 TB, ~500M users); led 3–6 engineers on cross-DC DR and compliance.

- **Cross-DC Redundancy Framework:** Designed a staff-scoped, binlog-based replication framework delivered with 2 junior engineers, unifying one-off cross-DC channels across all wallet DBs and a neighbouring team (RPO ≤1 min, RTO 5 min, 3-level forced routing).
- **Zero-Downtime Compliance Migration:** Delivered a ~25-day online user-level EU wallet migration (up to 100k MQ QPS, 70% MySQL CPU) and generalised it into a global change-region compliance process adopted by 2 business lines and referenced org-wide.
- **Data SDLC & Cross-Team Alignment:** Aligned internal/external services onto a new DC over ~3 years, drove automated cross-region DR reconciliation and data-warehouse backfill, and embedded residency and retention into the data SDLC.
- **Scale, SLO & Incidents:** Sharded by user/order ID for ~5M global peak QPS (~2M/DC); upheld a 99.99% availability SLO (load-tested at 2x DC traffic); resolved a DB lock-contention outage (~5 min failover) and a Redis shard cascade over ~3.5 years on-call.

### Senior Engineer — TSMC, Hsinchu, TW · 2022/03 ~ 2022/07

*Stack: Kubernetes (Docker, Istio, EFK, Prometheus, Grafana, Argo CD, NATS), Terraform, Node.js, Redis, Azure DevOps, MLOps*

- Tech lead of 2 engineers and technical PM; architected the AI platform, enforced code standards (functions <30 lines, >90% test coverage), and accelerated releases via GitOps (Argo CD) and Terraform.
- Built the MLOps GPU inference job scheduler packing *n* queued tasks onto *m* GPUs with automatic admission and dead-task recovery under a fixed accelerator budget.

### Tech Lead + Senior Engineer — Change Healthcare, Songshan, TW (Remote) · 2017/02 ~ 2021/09

*Stack: Scrum, AWS, Golang, Java (Spring Boot, MVC, Batch, Data), Elasticsearch, React*

- Tech lead of ~5 engineers on the Taiwan referral system collaborating with the US team; mentored engineers and conducted 30+ interview rounds.
- Authored shared internal frameworks (AWS Lambda boilerplate framework, EventBus, event annotation, Spring Secret Manager plugin) and fixed security issues (JWT unsubscribe, KMS in Jenkins CI, Fortify).
- Delivered async S3 file batch processing, user engagement service (Pinpoint, CloudFront), log alerting (CloudWatch, SNS), and enterprise AWS/Apigee migration.

### Cloud Engineer — Shanghai Droi Tech Co. Ltd., Taipei 101, TW · 2015/07 ~ 2016/05

*Stack: Bash, Lua, Linux, Nginx, Docker, Jenkins, Terraform, Ansible, Kubernetes, MongoDB, PostgreSQL*

- Built BaaS CI/CD (Jenkins, Docker, K8s), Git-driven Terraform/Ansible infra, an E2E test framework (API detection, profiling), and a linear version-control CLI.

### Game and BI Developer — Gamesofa Inc., Taipei, TW · 2012/11 ~ 2015/04

*Stack: LAMP, Perl, HTML5, JavaScript, AngularJS, CSS, Memcached, A/B testing, data pipeline*

- Built game features (*Godgame Big Two*, *Godgame Texas Hold'em*), optimised Omaha hand evaluation, and delivered BI analytics pipelines and user-group tools.

### Web Developer — National Central University, Jongli, TW · 2010/03 ~ 2011/06

- Built LAMP sites and an e-book search bypassing the library system, saving $20,000+ plus maintenance fees.

## Education

- **M.S. in Computer Science**, National Central University, Jongli, TW · 2009/09 ~ 2011/06
- **B.S. in Computer Science**, National Dong-Hua University, Hualien, TW · 2004/09 ~ 2009/06
