---
name: coding
description: >
    Use when navigating, maintaining, testing, or updating pkg/coding/
    structure, shared packages (data_structure/, algo/), or pkg/coding/index.html.
    For solving individual LeetCode/algorithm questions, delegate to the
    solving-coding-questions skill. Triggers on: "pkg/coding", "coding repo",
    "data_structure", "algo package", "coding index", "演算法題庫結構".
---

# Coding (`pkg/coding/`)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

Go 1.22+ 演算法與資料結構練習庫（零外部依賴）。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/coding/`
- 總覽頁：[pkg/coding/index.html](../../../pkg/coding/index.html)
- 技術脈絡與規範：[pkg/coding/AGENTS.html](../../../pkg/coding/AGENTS.html) · [pkg/coding/index.html](../../../pkg/coding/index.html)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/coding/
├── index.html                   # 題庫總覽與篩選首頁
├── AGENTS.html                  # 結構、複雜度與套件說明
├── go.mod                       # module coding (Go 1.22+, zero external deps)
├── <level>/<tag>/<question>/    # level: easy | medium | hard; tag: company > platform > general
│   ├── index.html                 # 題目拆解與互動式靜態頁 (.q-header / .q-meta / Go tabs)
│   ├── main.go                  # package main，支援 -example / -run flag
│   ├── example.go               # 整合示例 (// Output:)
│   └── *_test.go                # table-driven tests
├── data_structure/              # 共用資料結構套件 (import ds "coding/data_structure")
├── algo/                        # 共用演算法套件 (backtrack, dp, graph, search, sort, stringalgo)
└── scripts/                     # 輔助腳本與 level-map.html
```

## 關聯專用 Skill (Associated Special Skill)

- 新增或重構單一演算法題目（`<level>/<tag>/<question>/`）時，**直接交給 `solving-coding-questions` skill** 執行，勿繞過其規範。

## 建立與更新流程 (Create / Update)

1. 修改共用套件（`data_structure/`、`algo/`）或題目後，在 `pkg/coding/` 執行 `go test -v ./...`、`go build ./...`、`go vet ./...` 驗證。
2. 變數與函式命名須具領域語意，禁止無意義單字母；圖表一律使用 Mermaid，禁止 ASCII art。
3. 新增或調整題目與套件後，同步更新 [pkg/coding/index.html](../../../pkg/coding/index.html)。
