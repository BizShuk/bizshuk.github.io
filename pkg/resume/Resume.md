# Liu, Teng-Yuan (Shuk Liu)

<biz.shuk@gmail.com> · [LinkedIn](https://www.linkedin.com/in/bizshuk/) · [WhatsApp](https://api.whatsapp.com/send?phone=6580129716) Last updated: 2026-12-07.

> Singapore Permanent Resident (PR), currently based in Singapore. 12+ years of experience, focused on
> system architecture (organisation design included) and AI orchestration; interviewed ~100 engineers.
> Familiar with the majority of the tech stack, the SDLC and its methodologies.
> Fully AI-native in daily work

## Education

- M.S. in Computer Science, National Central University, Jongli, TW · 2009/09 ~ 2011/06
- B.S. in Computer Science, National Dong-Hua University, Hualien, TW · 2004/09 ~ 2009/06
- Taipei Municipal Heping High School, Taipei, TW · 2001/09 ~ 2004/06

## Skills

Tools matter less than the patterns and concepts behind them.

| Area            | Detail                                                                                                                                                                                                                                                                                                                                               |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Certificate     | AWS Solutions Architect – Associate (2018/08) · TOEIC 830 (2019/01)                                                                                                                                                                                                                                                                                  |
| Language        | Golang, gRPC (Kitex); Java (Spring Boot, Spring Batch, Spring Data, MVC); authored a shared EventBus framework, a Spring Secret Manager plugin and an AWS Lambda framework. JavaScript, HTML5, Bash, SQL, Python (scripting, simple functional tests)                                                                                                |
| Test            | Unit test (mock), integration test, stress / load testing, capacity planning; coverage above 90%                                                                                                                                                                                                                                                     |
| Infra / Tooling | AWS (EC2, S3, RDS, SQS, SNS), Kubernetes (Istio), Terraform, GitOps (Argo CD), Ansible, Docker, Linux, GitLab, Azure DevOps, MySQL, PostgreSQL, Redis, MongoDB, DynamoDB, Elasticsearch, Kafka, RocketMQ, RabbitMQ, DataDog, Prometheus, Grafana, EFK, distributed tracing (Jaeger)                                                                  |
| Concept         | Microservice decomposition and service governance, event-driven, HA, high concurrency (millions of QPS), scalability, payments / wallet, sharding and read/write splitting, SQL tuning and index design, SOLID, design pattern, CI/CD, cache, TDD, RWD, SDLC, SLO / SLA, on-call and incident handling, MLOps (GPU scheduling for inference serving) |
| Engineering     | Tech lead of teams of ~3–6 engineers, code review standards, technical design docs (RFC), interviewing / hiring, cross-team coordination and tech selection                                                                                                                                                                                                                                |
| Methodology     | Scrum, Agile, Lean                                                                                                                                                                                                                                                                                                                                   |

## Work Experience

### AI Engineer — self-directed · 2026/06 ~ present

- Work across a variety of AI models: Gemini, Claude, GPT, Grok, MiniMax, DeepSeek, Qwen, ElevenLabs.
- Built an Agent SDK that accommodates different providers and models behind one interface; uses MCP, with a backend built on Google GenAI ADK.
- Orchestrated personal infrastructure covering account, payment and cloud.
- Shipped several iOS tool apps, one product service, a surfing tracker and two voice agent prototypes
  (tutor, customer service), using AI-assisted mobile / iOS development.
- Currently integrating SEO and Google AdSense for growth in a personal project (in progress).

### Senior Software Engineer (Tech Lead) — ByteDance (TikTok PTE. LTD.), Singapore · 2023/01 ~ 2026/08

Owned the wallet data architecture roadmap and its data SDLC, turning "where data lives" from one-off
migration projects into a platform property. Built Go microservices with Kitex/gRPC on the wallet data
layer, including reconciliation and transaction consistency. Tech lead of a team of ~3–6 engineers.

- ~3 years of cross-department collaboration (internal stakeholders), coordinating across teams.
- Aligned internal and external services onto a new data centre, coordinating across teams to land the
  region before any of the data work could start.
- Delivered a deadline-driven EU data migration for wallet, then generalised it into global change-region
  compliance under eventual compliance consistency across data centres.
- Upgraded that migration into a high-abstraction process serving multiple purposes, adopted by business
  lines outside wallet rather than staying a wallet-only tool.
- Defined the data SDLC behind it, so residency, retention and compliance consistency became a lifecycle
  property instead of a per-project checklist.
- Designed and built the data-layer remote data-centre backup (cross-DC redundancy) framework:
  consolidated the one-off cross-data-centre channels left by the deadline-driven phase into a single
  transport, and designed transaction data redundancy across data centres, lowering implementation and
  maintenance effort by 2 job grades.
- Sharded the wallet data layer mostly by user id, with special cases by order id, under peak traffic of
  ~5M QPS globally (~2M QPS per datacentre); carried Kafka / RocketMQ messaging at up to 100k QPS.
- Set a 99.99% availability SLO that held except in whole single-datacentre infrastructure failures;
  load-tested at 2x single-datacentre traffic and, under resource constraints, expanded
  data-centre capacity by only ~50%.

### Senior Engineer — TSMC, Hsinchu, TW · 2022/03 ~ 2022/07

The largest semiconductor company.
Stack: Kubernetes (Docker, Istio, EFK, Prometheus, Grafana, Argo CD, NATS), Terraform, Node.js, Redis, Azure DevOps, MLOps (GPU inference scheduling).

- Acted as technical project manager: broke work into tasks and set target schedules against goals.
- Tech lead of a team of ~3–6 engineers.
- Architected the AI platform to make scope explicit, drive direction and align with business needs.
- Set a high project standard: functions under 30 lines, testing coverage above 90%; established code review standards.
- Deployed services with GitOps (Argo CD) and Terraform so environments stayed reproducible and reviewable.
- Owned MLOps for the inference tier: a GPU job scheduler that packs n queued inference tasks onto m GPU
  resources and immediately admits the next task whenever one finishes, keeping the pool saturated and
  the queue draining under a fixed accelerator budget.
- Projects: GPU inference job scheduler, PoC tooling, CI/CD flow on Azure.
- Left over company culture fit, with appreciation from both managers and the department manager.

### Tech Lead + Senior Engineer — Change Healthcare, Songshan, TW · 2017/02 ~ 2021/09

US healthcare company (remote).
Stack: Scrum, AWS, Golang, Java (Spring Boot, MVC, Batch, Data), Elasticsearch, React.

- Managed 5 people, coordinated across teams, established code review standards, and assessed candidates over 30+ interview rounds.
- Authored shared frameworks: an AWS Lambda framework that removed repeated boilerplate across functions, event annotation, a Spring Secret Manager plugin and EventBus.
- Designed and resolved security issues: email unsubscribe with JWT, KMS in Jenkins CI, Fortify findings.
- Projects: async file event batch processing (S3), user engagement service (Pinpoint, CloudFront),
  log alerting (CloudWatch, SNS), enterprise solutions migration (AWS, Apigee).

### Cloud Engineer — Shanghai Droi Tech Co. Ltd., Taipei 101, TW · 2015/07 ~ 2016/05

Internet company, 500+ people, spanning device hardware to backend as a cloud application solution
(comparable to parse.com).
Stack: Bash, Lua, Linux, Nginx, Docker, Jenkins, Terraform, Ansible, Kubernetes, MongoDB, PostgreSQL.

- Modelled the CI/CD of a Backend-as-a-Service platform by integrating Jenkins, Docker and Kubernetes.
- Deployed and configured environments with Terraform and Ansible, using Git as the single source of
  truth so every change to the platform landed through review rather than manual steps.
- Built an end-to-end test framework with syntax checks, API detection and request profiling.
- Shipped a CLI that gives users linear version control over their own code.

### Game and BI Developer — Gamesofa Inc., Taipei, TW · 2012/11 ~ 2015/04

Online game company, 200 people, self-made titles across Mahjong, Poker, FPS and RPG.
Stack: LAMP, Perl, HTML5, JavaScript, AngularJS, CSS, Memcached, A/B testing, data pipeline.

- Developed game features and worked as data engineer for the analytics side.
- Projects: Win8 app "Godgame Big Two", "Godgame Texas Hold'em", Omaha hand-evaluation time-complexity
  optimisation, friend service, survey service, user group analysis tool, customer service refactor.

### Web Developer — National Central University, Jongli, TW · 2010/03 ~ 2011/06

- Set up LAMP sites and an e-book search bypassing the library system, saving $20,000+ plus maintenance fees.

## Other Experience

### Working Holiday — Europe · 2016/06 ~ 2017/02

Went to Ireland on a working-holiday visa, which permits any role in the country. Even after clarifying
that ambiguous policy with the WHA immigration office, it was not recognised for a permanent SE role.
After 80 days there and a 30-day Euro tour I returned to Taiwan, revisited the role criteria I had seen
on the trip and studied more algorithms.

- Participated in a language exchange community.
- LeetCode with Python, C++ and JavaScript (2016/05 ~ present).
- Google C++ education (2016/06).

### Break and Self-Study — Taiwan · 2015/04 ~ 2015/06

- freeCodeCamp with HTML5 (2015/09 ~ 2015/11).
- Personal website <http://shuk.info/> with ReactJS and RWD (2015/04 ~ 2015/06); domain no longer available.

### Alternative Civilian Service — Dept. of Civil Servant Development, Taipei, TW · 2011/12 ~ 2012/11

- Assisted staff in specifying the Taipei e-campus system in PHP and set priorities with third-party engineers.

### Housekeeper — Motel 6 (working holiday), Moab, US · 2011/06 ~ 2011/11

- US working-holiday project (J1 visa), working alongside American, Mexican, Indian, Russian, Chinese and
  Turkish colleagues.
