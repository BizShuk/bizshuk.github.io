---
name: resume
description: >
    Use when updating, building, or finding the resume showcase, Resume.md,
    PDF outputs, or navigating pkg/resume/ structure and index.html. For
    specialized tasks like JD analysis, cover letters, employment outcomes,
    or resume tailoring, delegate to the dedicated special skills (job-analyze,
    coverletter, employment-research, resume-*). Triggers on: "pkg/resume",
    "Resume.md", "build-pdf", "更新履歷", "履歷首頁".
---

# Resume & Job Hiring Workbench (`pkg/resume/`)

個人履歷產出與 E2E job hiring 工作台，涵蓋公開履歷展示、職缺庫、就業結果資料集與招募隱私法遵。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/resume/`
- 線上履歷頁：[pkg/resume/index.html](../../../pkg/resume/index.html)
- 工作台說明：[pkg/resume/README.md](../../../pkg/resume/README.md)
- 履歷主稿：[pkg/resume/Resume.md](../../../pkg/resume/Resume.md)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/resume/
├── index.html          # 公開線上履歷頁 (sunny 風格，樣式與腳本 inline)
├── README.md           # 工作台總覽與業務領域說明
├── README.todo         # 受管任務帳本
├── Resume.md           # 履歷內容單一事實來源 (SSOT，完整經歷細節)
├── Resume.general.md   # 由 AI 依 Resume.md 自動精簡產出的通用 1 頁版 Markdown
├── schedule.json       # 就業資料集更新排程
├── assets/             # Resume-ShukLiu.pdf (1頁版), Resume-ShukLiu-full.pdf (完整版), 截圖
├── templates/          # PDF 版型 HTML 模板
├── scripts/            # build-pdf.sh 等產出腳本
├── jd/                 # 職缺庫 (<company>/) 與 README.md 總表
├── data/               # 跨市場就業結果資料集 (<period>/<period>__<CC>.{json,md})
├── docs/               # 術語表 (terminology.md), scope.md, audits/, interview/, tutorials/
├── job-sources/        # 各國求職來源目錄
└── privacy/            # 招募隱私法遵文件
```

## 關聯專用 Skills (Associated Special Skills)

下列細分任務交給既有專用 skill 處理，本 skill 不重複覆寫其邏輯：

- 職缺分析與追蹤：`job-analyze`、`job-discover`、`job-description-analyzer`
- 求職信與冷信：`coverletter`、`cover-letter-generator`、`cold-email-writer`
- 履歷改寫與優化：`resume-tailor`、`resume-ats-optimizer`、`tech-resume-optimizer`、`resume-bullet-writer`、`resume-quantifier`、`resume-formatter`、`resume-section-builder`、`resume-version-manager`、`executive-resume-writer`、`academic-cv-builder`、`creative-portfolio-resume`
- 就業資料集／面試／談薪：`employment-research`、`interview-prep-generator`、`offer-comparison-analyzer`、`salary-negotiation-prep`、`linkedin-profile-optimizer`、`application-form-filler`

## 建立與更新流程 (Create / Update)

1. 履歷內容異動一律先改 [pkg/resume/Resume.md](../../../pkg/resume/Resume.md)（遵守 `docs/pdf_template.md` 與 `docs/terminology.md`）。
2. 每次更新 `Resume.md` 後，AI 必須重新生成精簡排版、嚴格單頁規模的 [pkg/resume/Resume.general.md](../../../pkg/resume/Resume.general.md)（省略高中學歷與 `Other Experience`，只保留事實與核心數據）。
3. 同步更新 [pkg/resume/index.html](../../../pkg/resume/index.html)（對齊 `Resume.md`）與 `pkg/resume/templates/` 內的 HTML 模板（`resume-tech.html` 對齊 `Resume.general.md`、`resume-full.html` 對齊 `Resume.md`）。
4. 在 repo 根目錄執行 `pnpm build:pdf`（`./pkg/resume/scripts/build-pdf.sh`）重新產出並驗證雙版本 PDF（`assets/Resume-ShukLiu.pdf` 與 `assets/Resume-ShukLiu-full.pdf`）。
