# Plan: 將 ai-engineering-interview-questions-company-wise 整理進 `pkg/ai/`

## Context

來源 repo `pallavi-shekhar/ai-engineering-interview-questions-company-wise` (單一 `main` branch, 2,047 行 README, ~305 真題 + 數十題 coding/implementation prompt, 涵蓋 13 個 topic 軸 + 35+ 公司) 是公開 AI 工程師面試題庫. `pkg/ai/` 目前是空目錄 (2026-09-20 創建, 無說明). 使用者決定: 全範圍收、主題為主分類軸、檔案內容含題目+來源+連結.

目標: 將該 repo 鏡像成本機可索引 Markdown 知識庫, 按 13 個 AI 主題切片, 每題一檔, 配 master + per-topic + by-company 三層 index. 同時在 `coding/CLAUDE.md` 與 `coding/README.md` 宣告 `pkg/ai/` 的純 Markdown 例外慣例, 避免未來 session 把它當 Go 套件誤用.

## Source-of-truth

- Repo: `https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise`
- 單一 branch: `main` (HEAD `14c0106e2794bd4d355e6a9145b375a19b912bac`, 2026-09-20 確認)
- Raw 連結: `https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/<sha>/README.md`
- 結構: README.md 內 5 個 `##` 大區塊 (Common, Frontier Labs 12, Big Tech 6, AI Infra 6, AI-Native 10, Forward-Deployed 1), 13 個 `####` topic 子標籤.

## 13 個 Topic

> 來源 README 用 13 種 `####` 子標籤. Common Questions 只有前 10 個; 後 3 個 (`ml-and-dl-fundamentals`, `behavioral-and-culture`, `applied-and-forward-deployed-scenarios`) 只在公司 section 內出現. 全收 = 13 個 dir.

| # | Dir | 來源 `####` 名 |
|---|-----|----------------|
| 1 | `llm-internals-and-architecture/` | LLM Internals and Architecture |
| 2 | `inference-serving-and-gpu-performance/` | Inference, Serving and GPU Performance |
| 3 | `rag-and-retrieval/` | RAG and Retrieval |
| 4 | `agents-and-tool-use/` | Agents and Tool Use |
| 5 | `fine-tuning-post-training-and-alignment/` | Fine-Tuning, Post-Training and Alignment |
| 6 | `evaluation-and-observability/` | Evaluation and Observability |
| 7 | `safety-security-and-responsible-ai/` | Safety, Security and Responsible AI |
| 8 | `multimodal-speech-and-voice-ai/` | Multimodal, Speech and Voice AI |
| 9 | `ai-system-design/` | AI System Design |
| 10 | `coding-and-data-structures/` | Coding and Data Structures |
| 11 | `ml-and-dl-fundamentals/` | ML and DL Fundamentals |
| 12 | `behavioral-and-culture/` | Behavioral and Culture |
| 13 | `applied-and-forward-deployed-scenarios/` | Applied and Forward-Deployed Scenarios |

## 目錄佈局

```tree
pkg/ai/
├── README.md                                      # master index: 13 topics + 35 companies + 總題數
├── by-company.md                                  # 公司導覽: 列出每家公司涵蓋的 topic 連結
├── terminology.md                                 # frontmatter schema, slug 規則, 來源標註
├── llm-internals-and-architecture/                # 13 個 topic 各一個目錄
│   ├── README.md                                  # per-topic index (題目清單 + asked_at)
│   ├── kv-cache-a1b2c3.md                         # content-addressed: <slug>-<sha1[6]>.md
│   ├── flash-attention-d4e5f6.md
│   └── ...
├── ... (12 個其他 topic)
└── _import/                                       # 稽核軌跡 (不入 README 導覽)
    ├── source_README.<sha>.md                     # 凍結的來源快照
    ├── questions.jsonl                            # 解析後結構化題目
    ├── coverage_gaps.md                           # 例: 解析時遇到無法歸類的題
    └── verify.log                                 # 最後一次 verify 結果
scripts/
└── import_ai_questions.py                         # 解析腳本 (一次性, 之後可重跑增量)
```

## 檔案格式 (per-question file)

Frontmatter 含題目來源全文 + 答案 (若有) + 來源連結. **題目唯一性以內容 SHA1 為錨**: 同題被多家公司考 → 一個檔, `asked_at` 列出所有來源公司.

```markdown
---
id: llm-internals-kv-cache-a1b2c3
topic: llm-internals-and-architecture
title: "Explain how the KV-cache works during multi-head attention"
asked_at: [anthropic, openai, mistral, deepseek]
source_section: LLM Internals and Architecture
source_url: https://raw.githubusercontent.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise/14c0106e2794bd4d355e6a9145b375a19b912bac/README.md
source_line: "122-124"
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_sha256: <hex of downloaded README>
source_synced_at: 2026-09-20
---

# Explain how the KV-cache works during multi-head attention

## Question

Explain how the KV-cache works during multi-head attention, including memory layout
and why it grows with sequence length.

## Answer

(若來源 README 該題有 `Answer:` 子項則保留原文. 沒答案則整段省略.)

## Sources

- Anthropic — `### Anthropic` → `#### LLM Internals and Architecture` (line 460-462)
- OpenAI — `### OpenAI` → `#### LLM Internals and Architecture` (line 540)
- Mistral — `### Mistral AI` → `#### LLM Internals and Architecture` (line 762)
- DeepSeek — `### DeepSeek` → `#### LLM Internals and Architecture` (line 845)

## Source

- https://github.com/pallavi-shekhar/ai-engineering-interview-questions-company-wise# (use raw permalink, not fragment)
- 本地副本: `pkg/ai/_import/source_README.14c0106e...md` line 122-124
```

## Slug 與去重規則 (content-addressed)

1. **Slug 衍生**: 取題目第一個有意義子句, 移除常見起頭 (`Explain`, `What is`, `How do you`, `Describe`, `Walk me through`, `Compare`, `Why`, `When should`, `Implement`, `Build`, `Design`, `Write`), 取前 3-6 個關鍵詞, 全小寫 kebab-case.
   - 例: `Explain how the KV-cache works during multi-head attention` → `kv-cache`
   - 例: `Walk me through FlashAttention and why it is faster` → `flash-attention`
   - 例: `Implement a KV cache` → `implement-kv-cache` (不能與上例合併, 內容不同)
2. **內容雜湊**: `sha1(question_text)[:6]`. 撞 slug 但雜湊不同 → 兩檔並存 (`slug-aaaaaa.md` + `slug-bbbbbb.md`).
3. **題目相同 + 雜湊相同 → 一個檔**, `asked_at` 累加公司.
4. **Filename**: `<slug>-<sha1[6]>.md`, 同一檔可被多公司索引.
5. **Frontmatter `id`**: `<topic>-<slug>-<sha1[6]>` 全域唯一.

## Frontmatter Schema (規範於 `pkg/ai/terminology.md`)

| 欄位 | 型別 | 必填 | 說明 |
|------|------|------|------|
| `id` | string | yes | `<topic>-<slug>-<sha1[6]>`, 全域唯一 |
| `topic` | string | yes | 13 個 topic-slug 之一 |
| `title` | string (quoted) | yes | 題目原文, 含冒號必須 quoted |
| `asked_at` | list[string] | yes | 出題公司 slug list, 可空 (`[]`) |
| `source_section` | string | yes | 來源 `####` 子標籤原文 |
| `source_url` | string | yes | raw permalink (不用 fragment, GitHub anchor 不穩) |
| `source_line` | string | yes | `"<start>-<end>"` 行號區間 |
| `source_commit` | string | yes | 來源 git SHA |
| `source_sha256` | string | yes | 下載檔 hex digest |
| `source_synced_at` | date (YYYY-MM-DD) | yes | 抓取日期 |

## Index 檔案結構

### `pkg/ai/README.md` (master)

列出 13 個 topic 目錄 (含題數)、總題數、來源 repo commit / 同步日期, 提供 `by-company.md` 與 `terminology.md` 連結.

### `pkg/ai/<topic>/README.md` (per-topic)

每題一行, 含題目連結、asked_at 列表 (從 frontmatter 抽取). 結構:

```markdown
---
topic: llm-internals-and-architecture
question_count: 42
---

# LLM Internals and Architecture

| Question | Asked at |
| --- | --- |
| [KV-cache](kv-cache-a1b2c3.md) | Anthropic, OpenAI, Mistral, DeepSeek |
| [FlashAttention](flash-attention-d4e5f6.md) | Anthropic, Mistral |
| ... | |
```

### `pkg/ai/by-company.md` (公司導覽)

35+ 家公司, 列出每家公司涵蓋的 topic (反向索引), 每行鏈結到該 topic 的 README.

## Parser 設計 (避免 Plan agent 找到的 H4 state-machine bug)

來源 README 結構是巢狀:

```
## Big Tech AI Organizations        (H2 = 大區塊)
### Apple                           (H3 = 公司)
#### Inference/Serving/GPU ...      (H4 = topic)
- question 1                        (bullet)
  - Answer: ...
  - Asked at: ...
- question 2
```

狀態機:

```python
state = "outside"
current_h2 = None
current_h3 = None
current_h4 = None

on `^## ` → current_h2, reset h3/h4
on `^### ` (in a known company list) → current_h3 = company
on `^### ` (not in company list, e.g., "Prepared and...") → skip
on `^#### ` → current_h4 = topic_slug (must be in 13)
on `^- ` (top-level) → if h4 set: record question (no `?` required)
on `^  - ` (indented) → append to current question as Answer/Asked at
```

Coding/implementation prompt (沒問號) 一併納入, 不再 `?` 過濾. 解析後 `len(questions)` 對得上 `wc -l` bullet 數減 Roles/Interview-loop 段.

## 關鍵檔案

新增:

- `pkg/ai/README.md` — master index
- `pkg/ai/by-company.md` — 公司反向索引
- `pkg/ai/terminology.md` — frontmatter schema + slug 規則
- `pkg/ai/<topic>/README.md` × 13 — per-topic index
- `pkg/ai/<topic>/<slug>-<sha>.md` × ~305 — 題目檔
- `pkg/ai/_import/source_README.<sha>.md` — 凍結來源快照
- `pkg/ai/_import/questions.jsonl` — 結構化題目
- `pkg/ai/_import/coverage_gaps.md` — 解析失敗題目
- `pkg/ai/_import/verify.log` — verify 結果
- `scripts/import_ai_questions.py` — 解析腳本 (含 download / parse / write / verify 四個子命令)

修改:

- `CLAUDE.md` — 加 `## pkg/ 慣例` 段, 宣告 `pkg/<name>/` 預設為 Go, 但 `pkg/ai/` 為純 Markdown 例外, 引用 `pkg/ai/terminology.md` 作規範.
- `README.md` — 模組表新增 `pkg/ai/` 一列.

## 實作步驟

### Phase 1 — Schema + 10 個 sample (驗證端到端)

1. `scripts/import_ai_questions.py` 雛型: download raw, parse, 寫第一個 topic (`llm-internals-and-architecture`) 的全部題目 + 該 topic README.
2. Spot-check 5 個檔, 確認 frontmatter / slug / SHA1 / asked_at list / line 範圍皆對.
3. 確認 `go test ./hackrank/... ./general/... ./leetcode/...` 仍綠 (沒被 `pkg/ai/` 影響).

### Phase 2 — Bulk 295 (剩下 12 個 topic)

1. 跑 `python3 scripts/import_ai_questions.py write-all`.
2. 跑 `python3 scripts/import_ai_questions.py verify` (見「驗證」段).
3. 修正 coverage gaps.

### Phase 3 — Index + Audit

1. 寫 `pkg/ai/README.md` (master).
2. 寫 `pkg/ai/by-company.md` (公司反向索引, 從 frontmatter 聚合).
3. 跑 `--audit` 模式: 確認 frontmatter schema 一致、`id` 全域唯一、`asked_at` 非空 (或帶 `coverage_note`)、標題 ↔ H1 ↔ frontmatter 一致.

### Phase 4 — Convention 宣告

1. 改 `CLAUDE.md`: 加 `## pkg/ 慣例` 段.
2. 改 `README.md`: 模組表加 `pkg/ai/` 一列.

### Phase 5 — 提交

1. branch: `w-ai-interview-import` (依 global rule `w-<feature>`)
2. 3 個 commit (按 Phase 1/2/3 拆), 1 個 commit for CLAUDE.md + README.md (Phase 4)
3. `gh pr create`

## 驗證 (Verification)

```bash
# 1. 結構檢查
find pkg/ai -mindepth 2 -name "*.md" ! -name "README.md" | wc -l     # ≈ 305 ± 5
find pkg/ai -mindepth 2 -type d | wc -l                              # = 13 topic dirs
find pkg/ai -name "*.go"                                              # 空 (CI guard)

# 2. Frontmatter 可解析 + id 全域唯一
python3 scripts/import_ai_questions.py verify \
    --check=frontmatter,id-unique,asked-at,topic-mapping,title-h1-agree

# 3. 計數一致
python3 scripts/import_ai_questions.py verify --check=counts
#   master total_question_count == sum(per-topic question_count)
#   per-topic question_count == ls <topic>/*.md (excluding README)
#   by-company row_count == unique companies in asked_at

# 4. 來源檔一致 (再下載同 SHA 比對 sha256)
python3 scripts/import_ai_questions.py verify --check=source-integrity

# 5. Go build/test 不受影響
go test -v ./hackrank/... ./general/... ./leetcode/...
```

驗證腳本不回傳 `wc -l == 305` 這種剛好數字 (來源會持續更新), 只回 `delta` 與 `count`, 出現非預期時 exit 1.

## 風險與緩解

| 風險 | 緩解 |
|------|------|
| 來源 repo 內容更新 | pin commit SHA + sha256; frontmatter 留 `source_synced_at`; 腳本支援增量 (`--since=<sha>`) |
| 題目無 `?` 結尾 (coding prompt) 被漏 | parser 不再以 `?` 過濾, 全收 top-level bullet |
| H4 topic state-machine 把題目歸錯 | parser 維護 `(current_h3, current_h4)` 雙層 state, 題目只在 `current_h4` 為 13 個 topic 之一時入庫, 否則進 `coverage_gaps.md` |
| Slug 撞名 (同 topic 兩題前 3-6 字同) | sha1[6] 後綴強制唯一 |
| YAML title 含冒號 | frontmatter 寫入時一律 quote (`yaml.safe_dump(..., default_style='"')`) |
| GitHub fragment URL 不穩 | `source_url` 用 raw permalink, `source_line` 給行號, 不用 anchor |
| `pkg/ai/` 變 Go 套件慣例污染 | CLAUDE.md + README.md 雙重宣告; CI guard (`find pkg/ai -name '*.go'` 應空) |
| 一次性生成 305 檔出錯風險 | 分 3 phase 提交, Phase 1 先做 1 個 topic sample 驗證再放大 |

## 不做的事 (Explicit non-goals)

- 不寫自寫 answer skeleton — 使用者決定「題目+來源+連結」已足
- 不做重排成純粹「公司視角」版本 — topic 軸優先, by-company.md 只是反向導覽
- 不為 `pkg/ai/` 寫 Go 檔 — 它是純 Markdown 例外
- 不動 `coding/CLAUDE.md` 既有「題目慣例」(那是給 hackrank/general/leetcode 用); 只新增 `pkg/ 慣例` 段