---
name: playground
description: >
    Use when creating, updating, running, or finding Go algorithm and data
    structure experiments under pkg/playground/. Triggers on: "pkg/playground",
    "go playground", "playground quest", "實驗沙盒".
---

# Go Playground (`pkg/playground/`)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

Go 演算法、資料結構與實戰情境題實驗沙盒（獨立 `go.mod`，module `playground`）。

## 位置與概覽 (Where to Find)

- 根目錄：`/Users/shuk/projects/product/bizshuk.github.io/pkg/playground/`
- 總覽頁：[pkg/playground/index.html](../../../pkg/playground/index.html)
- 執行入口：[pkg/playground/main.go](../../../pkg/playground/main.go)

## 資料夾與檔案格式 (Folder & File Format)

```tree
pkg/playground/
├── index.html          # 沙盒套件與檔案總覽頁
├── go.mod              # module playground
├── main.go             # package main，整合呼叫各 package Example 函式
└── <topic>/            # 既有: graph, heap, slice, pipeline, quest
    ├── *.go            # package <topic>，純 Go 實作與 Example* 函式
    └── *.html          # (選用) 題目或設計說明，如 quest/server_process.html
```

## 建立與更新流程 (Create / Update)

1. 在 `pkg/playground/<topic>/` 新增或修改 `.go` 檔（套件名與資料夾名一致）；若新增可執行範例，於 `main.go` 匯入並呼叫。
2. 於 `pkg/playground/` 執行 `go run .`、`go build ./...` 與 `go vet ./...` 驗證編譯與輸出。
3. 新增 `<topic>/` 或重要檔案後，同步更新 [pkg/playground/index.html](../../../pkg/playground/index.html) 的 `.doc-grid` 卡片與計數。
