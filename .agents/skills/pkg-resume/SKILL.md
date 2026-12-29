---
name: resume
description: >
    Use when updating, building, or finding the resume showcase, Resume.html,
    PDF outputs, navigating pkg/resume/ structure and index.html, or deciding
    how a cover letter should introduce the candidate (angle, story, opening). For
    specialized tasks like JD analysis, cover letters, employment outcomes,
    or resume tailoring, delegate to the dedicated special skills (job-analyze
    for JD-specific cover letters and tailored resumes, employment-research, resume-*). Triggers on: "pkg/resume",
    "Resume.html", "Resume.md", "build-pdf", "更新履歷", "履歷首頁".
---

# Resume & Job Hiring Workbench (`pkg/resume/`)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

個人履歷產出與 E2E job hiring 工作台，涵蓋公開履歷展示、職缺庫、就業結果資料集與招募隱私法遵。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/resume/`
- 線上履歷頁：[pkg/resume/index.html](../../../pkg/resume/index.html)
- 工作台說明：[pkg/resume/index.html](../../../pkg/resume/index.html)
- 履歷主稿：[pkg/resume/Resume.html](../../../pkg/resume/Resume.html)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/resume/
├── index.html          # 工作台總覽與公開線上履歷頁 (sunny 風格，樣式與腳本 inline)
├── README.todo         # 受管任務帳本
├── Resume.html         # 履歷內容單一事實來源 (SSOT，完整經歷細節)
├── Resume.general.html # 由 AI 依 Resume.html 自動精簡產出的通用 1 頁版 HTML
├── schedule.json       # 就業資料集更新排程
├── assets/             # Resume-ShukLiu.pdf (1頁版), Resume-ShukLiu-full.pdf (完整版), 截圖
│   ├── resume/         # 特定版本履歷: Resume[-<company>]-<date>.{md,pdf}
│   └── reference/      # 特定版本推薦人清單: Reference[-<company>]-<date>.{md,pdf}
├── templates/          # PDF 版型 HTML 模板
├── scripts/            # build-pdf.sh 等產出腳本
├── jd/                 # 職缺庫 (<company>/) 與 index.html 總表
├── data/               # 跨市場就業結果資料集 (<period>/<period>__<CC>.{json,html})
├── docs/               # 術語表 (terminology.html), scope.html, audits/, interview/, tutorials/
├── job-sources/        # 各國求職來源目錄
└── privacy/            # 招募隱私法遵文件
```

## 關聯專用 Skills (Associated Special Skills)

下列細分任務交給既有專用 skill 處理，本 skill 不重複覆寫其邏輯：

- 職缺分析與追蹤：`job-analyze`、`job-discover`、`job-description-analyzer`
- 求職信與冷信：`job-analyze` (Customize: 針對 JD 的 cover letter 與客製化履歷, 存在 JD 旁)、`cover-letter-generator`、`cold-email-writer`
- 履歷改寫與優化：`resume-tailor`、`resume-ats-optimizer`、`tech-resume-optimizer`、`resume-bullet-writer`、`resume-quantifier`、`resume-formatter`、`resume-section-builder`、`resume-version-manager`、`executive-resume-writer`、`academic-cv-builder`、`creative-portfolio-resume`
- 就業資料集／面試／談薪：`employment-research`、`interview-prep-generator`、`offer-comparison-analyzer`、`salary-negotiation-prep`、`linkedin-profile-optimizer`、`application-form-filler`

## 建立與更新流程 (Create / Update)

1. 履歷內容異動一律先改 [pkg/resume/Resume.html](../../../pkg/resume/Resume.html)（遵守 `docs/pdf_template.html` 與 `docs/terminology.html`）。
2. 每次更新 `Resume.html` 後，AI 必須重新生成精簡排版、嚴格單頁規模的 [pkg/resume/Resume.general.html](../../../pkg/resume/Resume.general.html)（省略高中學歷與 `Other Experience`，只保留事實與核心數據）。
3. 同步更新 [pkg/resume/index.html](../../../pkg/resume/index.html)（對齊 `Resume.html`）與 `pkg/resume/templates/` 內的 HTML 模板（`resume-tech.html` 對齊 `Resume.general.html`、`resume-full.html` 對齊 `Resume.html`）。
4. 在 repo 根目錄執行 `pnpm build:pdf`（`./pkg/resume/scripts/build-pdf.sh`）重新產出並驗證雙版本 PDF（`assets/Resume-ShukLiu.pdf` 與 `assets/Resume-ShukLiu-full.pdf`）。

## JD 對位敘事 (Positioning Angle)

寫入或更新 `jd/<company>/` 的 JD 檔時, `我的對位敘事` 區塊必須逐條對照 JD 的硬性與加分要求, 以現有經驗 ([Resume.html](../../../pkg/resume/Resume.html) 與 [pkg/projects/](../../../pkg/projects/) 細節頁) 回答`我拿什麼對應這條`.

1. `直接經驗`: 履歷有相同工具或職責 -> 寫出公司, 專案與數據.
2. `概念經驗`: 沒有相同工具時, 找背後同一個概念的實作 (例: Kubernetes controller 的 reconcile loop <-> 以 DB 為單一事實來源, 依狀態續跑的流程引擎) -> 寫成 `JD 概念 -> 我的實作 -> 換成 JD 工具會怎麼做`.
3. `無對應`: 連概念都對不上 -> 明寫缺口與補法, 不得硬湊.

格式為一張表 `JD 要求 | 對應類型 (直接 / 概念 / 無) | 我的經驗 | 講法重點`, 表後接敘事順序與必須主動處理的弱點. 概念對應一律標 `概念`, 不得寫成用過該工具.

## Cover Letter 寫法 (Cover Letter Writing)

本節是 cover letter `內容寫法`的單一來源. JD Gate, 事實規則, 檔案位置與 PDF 輸出依 [job-analyze](../job-analyze/SKILL.md) 的 `Customize`.

履歷回答`做過什麼`, cover letter 回答`怎麼看問題`. 信不是縮短版履歷, 也不是 JD 逐條對照表; 逐條對照留在 JD 檔的 `我的對位敘事`, JD 在信裡只用來`選故事`.

### 主線

`把大家忍受的一次性問題, 變成可重複使用的系統`. 每封信用同一條主線, 依 JD 換故事:

| 時期 | 原本的問題 | 變成什麼 | 適合的 JD |
| --- | --- | --- | --- |
| 中央大學 | 電子書搜尋受限於圖書館系統 | 自建搜尋, 省下 $20,000+ | 開場用, 強調主動性 |
| TSMC | GPU 任務沒有排程, 卡死靠人工處理 | 自動遞補的 GPU job scheduler | AI platform, MLOps, infra |
| ByteDance | 有期限的 EU 錢包資料遷移 | 2 條業務線採用的通用流程 | 支付, 資料, 合規, 分散式系統 |
| 現在 | 各家 AI model 介面不同 | 統一介面的 Agent SDK | AI engineer, agent, 開發者工具 |

數字與事實以 [Resume.html](../../../pkg/resume/Resume.html) 為準, 主稿更新時同步本表. [autobiography.html](../../../pkg/resume/docs/autobiography.html) 可提供語氣與素材, 但只出現在自傳的事實 (例: 電子書搜尋是`沒有人指派`) 要先請使用者確認.

### 步驟

1. 從 JD 找出對方`最痛的一個問題`, 寫成一句話. 這是推論, 信中用 `seems` 一類語氣, 不寫成事實.
2. 從上表選`一個`最接近的故事當主體, 最多再加一個短故事當開場.
3. 依下表寫信, 正文以 250-350 個英文字為目標, 限 1 頁.

| 段落 | 內容 |
| --- | --- |
| 開場 | 一個具體場景或觀點, 帶出主線 |
| 故事 | 當時的問題 -> 判斷與取捨 -> 結果 (最多 2 個數字) |
| 連結 | 這個經驗如何對應對方的問題, 以及為什麼是這家公司 |
| 缺口 | 只在缺少 JD 核心要求時寫, 1-2 句直說, 不附補救承諾 |
| 署名 | `Regards,` + 姓名 |

### 避免

- 開場寫年資, 職稱或 `I am writing to apply for`.
- 列技能清單, 證照或逐條 `JD 要求 -> 經驗`; 這些留給履歷.
- 把 team lead 經驗寫成 people management. 可寫 team routines 與 mentoring, 不宣稱 performance review.
- 同一封信放超過一個個人素材 (Motel 6, 衝浪). 只有能帶出工作方式時才用, 例如跨文化團隊用 Motel 6.

### 交稿前檢查

- 換掉公司名後整封信仍成立 -> `連結`段不夠具體, 重寫.
- 刪掉後讀者仍能從履歷得知同樣內容的句子 -> 刪除, 或補上當時的判斷.
- 每個數字都能在 Resume.html 找到.
