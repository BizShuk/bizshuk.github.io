# coding/ — 技術脈絡 (Technical Context)

本檔記錄 `coding/` 專案的技術結構、建置與驗證規範。

## 技術棧 (Tech Stack)
- 語言：Go 1.22+
- 標準庫：`container/heap`、`math`、`math/bits`、`testing`
- 零外部依賴 (Zero External Dependencies)

## 目錄結構 (Directory Layout)

```tree
coding/
├── README.md
├── AGENTS.md
├── README.todo
├── go.mod
├── docs/
│   ├── terminology.md
│   └── memory/
├── easy/
│   ├── google/
│   ├── leetcode/
│   └── visa/
├── medium/
│   ├── amazon/
│   ├── hackerrank/
│   ├── leetcode/
│   ├── meta/
│   └── visa/
├── hard/
│   ├── general/
│   ├── hackerrank/
│   ├── leetcode/
│   └── visa/
├── pkg/
│   ├── ai/
│   ├── algo/
│   │   ├── backtrack/
│   │   ├── dp/
│   │   ├── graph/
│   │   ├── search/
│   │   ├── sort/
│   │   └── stringalgo/
│   └── data_structure/
└── scripts/
```

## 題目慣例 (Question Convention)

新增或改寫題目一律走 `solving-coding-questions` skill: 目錄為
`<level>/<tag>/<question>/`, `tag` 採 `company` > `platform` > `general` 優先序, `level`
永遠在最外層. `README.md` 開頭必須有 YAML frontmatter (`platform`, `level`, 可選
`company` 與 `number`, 以及帶有階段演進的 `time_complexity` 與 `space_complexity`, 如 `easy O(N x N) -> hard O(N)`), 接著才是題目與拆解檔. `platform` 與 `company` 是兩個`互相獨立`
欄位, 同題可同時存在 (例如 LRU Cache 同時有 `platform: leetcode` 與 `company: meta`).
`company` 白名單與獨立欄位規則見 `docs/terminology.md`. `level` 對映規則
(平台原生 scale 與語意判斷) 見 `scripts/level-map.md`, 為單一來源. 每個資料結構元件一個 `.go`, entry 檔只做組合, 以 table-driven `_test.go` 驗證. 每題統一使用 `package main` 並包含 `main.go` 作為執行入口, 整合呼叫所有 example 函式, 支援透過 flag (預設 all, 可用 `-example=<name>` 或 `-run=<name>`) 執行特定範例. 每題另有一支 `example.go` 作為整合示例: 先直接呼叫各元件, 再呼叫 entry, 以 `// Output:` 區塊寫下預期輸出. 單一示例用 `example.go` 與 `Example_integration`; 同題有多個示例時, 一個流程一檔並以功能或編號作後綴 (`example_tsp.go`, `example_1.go`), 函式名同步. 檔名不帶 `_test` 後綴, 因此`不由 go test 執行`, 正確性仍由 `<question>_test.go` 負責. 函式參數與變數命名必須具備領域語意 (meaningful naming), 嚴禁使用 `n`, `c`, `x` 等無語意單字母命名 (nonsense naming). 題目拆解與架構圖表一律使用 Mermaid (`mermaid` 代碼塊) 生成, 禁止使用 ASCII art 或純文字圖示. 所有題目皆已遷至 `<level>/<tag>/<question>/` 子目錄結構, 並補上 frontmatter.

## 測試指令 (Verification Commands)

```bash
# 驗證所有測試案例
go test -v ./...

# 編譯所有題目
go build ./...

# 靜態代碼分析
go vet ./...

# 執行特定題目所有範例 (預設 all)
go run ./<level>/<tag>/<question>/...

# 執行特定題目之特定範例
go run ./<level>/<tag>/<question>/... -example=<name>
```

## `pkg/` 慣例 (Package Convention)

`pkg/<name>/` 預設為 Go 套件, 走 `go test ./pkg/<name>/...`.
- `pkg/data_structure/`: 通用資料結構套件 (包含 `ListNode`, `DoublyLinkedList`, `PriorityQueue`, `MinHeap`, `MaxHeap`, `UnionFind`, `Trie`, `BinaryTrie`, `TreeLCA` 等), 題目引用時一律使用 `import ds "coding/pkg/data_structure"`.
- `pkg/algo/`: 基礎演算法套件，包含 `graph/`（圖結構 `Graph`、`WeightedGraph`、廣度優先走訪 `BreadthFirstSearch`、深度優先走訪 `DepthFirstSearch`、Dijkstra 加權最短路徑 `Dijkstra`、Kahn 拓撲排序 `KahnTopologicalSort`、Kruskal 最小生成樹 `Kruskal`、Prim 最小生成樹 `Prim`、Borůvka 最小生成樹 `Boruvka`、最小生成森林與分割 `MinimumSpanningForest`、次小生成樹 `SecondMST`）、`search/`（二分搜尋 `BinarySearcher`、快速選擇 `QuickSelector`）、`sort/`（快速排序 `QuickSorter`、合併排序 `MergeSorter`、堆積排序 `HeapSorter`）、`stringalgo/`（KMP 搜尋 `KMPSearcher`、Rabin-Karp 滾動雜湊 `RabinKarpSearcher`）、`dp/`（背包問題 `KnapsackSolver`、最長公共子序列 `LongestCommonSubsequence`、最長遞增子序列 `LongestIncreasingSubsequence`）以及 `backtrack/`（排列 `PermutationGenerator`、組合 `CombinationGenerator`、子集 `SubsetGenerator`）。題目引用時使用 `import "coding/pkg/algo/<domain>"`。
- `pkg/ai/`: 是 `唯一` 例外, 為純 Markdown AI 工程面試題庫 (鏡像 `pallavi-shekhar/ai-engineering-interview-questions-company-wise`), 不含任何 `.go` 檔, 也不進 `go test`. CI guard: `find pkg/ai -name "*.go"` 應為空. 任何對 `pkg/ai/` 內檔案的擴充, 一律遵循 `pkg/ai/terminology.md` 的 frontmatter schema 與檔名規則. 重新匯入來源資料: `python3 scripts/import_ai_questions.py all`.

