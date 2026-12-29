---
name: coding
description: >
    Use when navigating, maintaining, testing, or updating pkg/coding/
    structure, shared packages (data_structure/, algo/), or pkg/coding/index.html,
    and when asked to solve, add, or rework an algorithm / coding-interview /
    online-judge question (LeetCode, HackerRank, Codeforces, AtCoder, Kattis,
    a pasted problem statement) or when a question directory needs an
    index.html breakdown. Triggers on: "pkg/coding", "coding repo",
    "data_structure", "algo package", "coding index", "演算法題庫結構",
    "solve this question", "add question", "LeetCode 146",
    "HackerRank contacts", "刷題", "解這題", "新增題目".
allowed-tools: Bash, Read, Write, Edit, Glob, Grep
user-invocable: true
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

## 建立與更新流程 (Create / Update)

1. 修改共用套件（`data_structure/`、`algo/`）或題目後，在 `pkg/coding/` 執行 `go test -v ./...`、`go build ./...`、`go vet ./...` 驗證。
2. 變數與函式命名須具領域語意，禁止無意義單字母；題目與解法步驟圖使用 SVG，結構與元件關係圖使用 Mermaid（見 [Diagram Standards](#diagram-standards-svg--mermaid)），禁止 ASCII art。
3. 新增或調整題目與套件後，同步更新 [pkg/coding/index.html](../../../pkg/coding/index.html)。

## 解題流程 (Solving a Question)

Deliverable = one question directory whose `index.html` explains the breakdown, whose Go files each own one component, and whose `main.go` merges the integration example and runnable entry point so the composition is directly executable via `go run .`. Language is Go unless the user names another. **Do not create `README.md` or unit test files (`*_test.go`).**

### Step 1: Breakdown before code

Write the breakdown into `index.html` **first**, then implement the Go files, and finally run `python3 pkg/coding/scripts/generate_question_index.py` to inject `Function & Parameters` and syntax-highlighted `Go Implementation & Tests` tabs and refresh the index pages.

#### Header & Meta Layout (mandatory in `index.html`)

Each question's `index.html` uses two compact top rows (generated and maintained by `generate_question_index.py`):

1. **Title + Path Bar (`.q-header`)**: `<h1><Title></h1>` on the left, `<nav class="breadcrumb" aria-label="Breadcrumb">` (`Portfolio / coding / <level> / <tag> / <question>`) on the **right side of the question title**.
2. **Tags + Complexity (`.q-meta`)**: `.badges` on the left, `.complexity-bar` on the **right side of the tags** (separated from `<article>` by a bottom border).

```html
<header class="q-header">
  <h1>LRU Cache</h1>
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="/index.html">Portfolio</a>
    <span class="sep">/</span>
    <a href="../../../index.html">coding</a>
    <span class="sep">/</span>
    <a href="../../index.html">medium</a>
    <span class="sep">/</span>
    <span>meta</span>
    <span class="sep">/</span>
    <strong>lru_cache</strong>
  </nav>
</header>

<div class="q-meta">
  <div class="badges">
    <span class="badge badge-level badge-medium">MEDIUM</span>
    <span class="badge badge-num">LC-146</span>
    <span class="badge badge-meta">leetcode</span>
    <span class="badge badge-company">meta</span>
  </div>
  <div class="complexity-bar">
    <div class="cx-item"><span class="cx-label">Time</span><code>easy O(C) -&gt; hard O(1)</code></div>
    <div class="cx-item"><span class="cx-label">Space</span><code>easy O(C) -&gt; hard O(C)</code></div>
  </div>
</div>
```

- `badge-level`: `easy | medium | hard` (matching `badge-easy`, `badge-medium`, `badge-hard`).
- `badge-num`: optional canonical id (`LC-146`, `HR-contacts`). Omit when unnumbered.
- `badge-meta` (`platform`): lower-case source judge (`hackerrank | leetcode | codeforces | atcoder | kattis | general`). Unattributed / interview-only questions use `general`. **Independent of `company`** — a question with a confirmed `company` still carries its source `platform` here (e.g. `lru_cache` has both `leetcode` and `meta`).
- `badge-company` (`company`): canonical company slug from `docs/terminology.html` (`google`, `meta`, `amazon`, `netflix`, `microsoft`, `apple`, etc.). **Omit `<span class="badge badge-company">...</span>` entirely** when no company attribution exists; the absence of `badge-company` is the explicit signal "no company tag". Do not write `general` or `null` in `badge-company`.
- `Time` & `Space` (`.complexity-bar`): progression across solution stages, from naive/baseline (`easy`) to optimal (`hard`), e.g. `easy O(N x N) -> hard O(N)` or `easy O(N x N x N) -> medium O(N x N) -> hard O(N)`. Mandatory on every question to document the optimization journey.
- Folder layout uses `level` first, then `tag` second where `tag` resolves in this priority: `company` → `platform` → `general`. `company` overrides `platform` in the folder even though both badges coexist in `.badges`.

#### Breakdown sections inside `<article id="readme-content">` (in order)

| Section | Content |
| --- | --- |
| Intro `<p>` | One-line judge link + business analogy (`LeetCode 146, medium, Design. <a href="...">...</a>. Business analogy: ...`) |
| `<h2>Problem</h2>` | Problem description spelling out **Conditions**, **Flow**, and **What It Looks For**, followed by `<h3>Signature</h3>` (`<pre><code class="language-go">...</code></pre>` with domain-meaningful parameter names — `generate_question_index.py` converts it to the interactive `Function & Parameters` studio), **Constraints**, **Worked Example** (step-by-step flow trace + Mermaid diagram for visual inputs or state transitions), and a **Problem SVG** (`<img alt="Problem Diagram" src="problem.svg" />` or `<div class="svg-wrap"><svg>...</svg></div>`) at the end of `Problem` right before `解題口訣` |
| `<h2>解題口訣</h2>` | 1-2 句濃縮核心不變量與操作步驟的記憶口訣, 以 `<blockquote><p><strong>...</strong></p></blockquote>` 呈現; 位於 `Problem` 之下、`Function & Parameters` 與 `Data Structures` 之上 (`generate_question_index.py` wraps it in `<section class="mnemonic-section">`) |
| `<h2>Data Structures</h2>` | `<table>`: structure, what it stores, why it fits the sub-problems, cost of the operation it serves |
| `<h2>Solving Direction</h2>` | 3-6 bullets of high-level abstraction: the invariant to keep, the greedy/DP/graph idea tying sub-problems and data structures together, why naive TLEs (use `<strong>...</strong>` on key terms for shallow-yellow highlight). Then one `<h3>` per solution with its **Solution SVG** (`<component>.svg`) and 2-4 bullets explaining it; two or more solutions end with a comparison table |
| `<h2>Sub-problems</h2>` | `<ol>` numbered list: each small sub-problem, the component (file + type) that solves it, and its complexity |
| `<h2>Composition</h2>` | How the entry point wires the components; Mermaid flowchart showing component interaction; which component to swap for a variant |
| `<h2>Edge Cases</h2>` | `<ul>` bullets of boundary and degenerate cases to handle |
| `<h2>Related Problems</h2>` | Optional cross-links to related questions (`../../../<level>/<tag>/<question>/index.html`) |

A question with only one sub-problem still lists it; the list is what the file layout is built from.

##### Making `<h2>Problem</h2>` clear

Write the `<h2>Problem</h2>` body so a reader can immediately grasp the mechanics without guessing:

- **Conditions**: what each input represents, allowed operations or rules, and what triggers special/error cases (e.g. cycles, invalid input, ties).
- **Flow**: how inputs/operations progress, propagate, or transition state step-by-step.
- **What It Looks For**: the exact target to compute, optimize, or return, including output format, ordering, tie-breaking, and error returns.
- **Worked Example**: walk through a concrete input step-by-step along the **Flow** (input → intermediate steps/states → final output), not just input and answer.

#### Diagram Standards (SVG & Mermaid)

- **Problem Visual (`<h2>Problem</h2>`, right before `<h2>解題口訣</h2>`)**: Every question must include a clean **SVG** illustrating the problem mechanics, inputs, and target output (saved as `problem.svg` in the question directory and linked via `<img alt="Problem Diagram" src="problem.svg" />`, or embedded inside `<div class="svg-wrap"><svg>...</svg></div>`).
- **Solution Visual (`<h2>Solving Direction</h2>`, under the solution's `<h3>`)**: Every solution must include one **SVG** named after the `.go` file that implements it (`two_pointer_scanner.go` → `two_pointer_scanner.svg`), linked via `<img alt="<what the steps show and the result>" src="<component>.svg" />`. Helper components (e.g. `boundary.go`) do not need one. When one `.go` file holds several solutions, name each SVG after its function in snake_case (`MinTapsDP` → `min_taps_dp.svg`).
  - Draw a **concrete example** step by step: each frame shows the current state (pointers, window, stack, DP cells, ...), the decision taken, and the running result; the last frame shows the final answer.
  - Pick a small input that exercises every branch of the solution, and use the same input for all solutions of a question so they can be compared.
  - Take the values from an actual run of the algorithm, never by hand. A signature → structure → output box template does not count as a solution visual.
  - Reference: [`hard/leetcode/trapping_rain_water`](../../../pkg/coding/hard/leetcode/trapping_rain_water/index.html).
- **Structure & Architecture Diagrams (Mermaid)**: Structural walkthroughs (**Worked Example** in `Problem`) and component wiring (`Composition`) must be rendered inside `<div class="mermaid-wrap"><pre class="mermaid">...</pre></div>`. **Never use ASCII art or plain-text drawings.**

- **When to generate a Mermaid diagram**:
    1. **Structural / State Walkthrough** (`Problem` Worked Example): trees, graphs, linked lists, tries, interval timelines, network flows, or DP state machines (`graph TD`, `flowchart LR`, `stateDiagram-v2`).
    2. **Component Architecture & Composition** (`Composition`): illustrating how the top-level question struct wires and delegates to lower-level component structs (`flowchart TD` or `flowchart LR`).
- **Syntax rules**:
  - Always quote node labels containing brackets, parentheses, colons, or type definitions to prevent syntax errors (e.g., `N1["Node 1 (val = 1)"]`, `Map["map[int]*node"]`). Escape HTML entities inside `<pre class="mermaid">` (`&quot;`, `&lt;`, `&gt;`, `&amp;`).
  - Keep diagrams clean and focused on structural clarity and invariants.

#### Minimal `index.html` skeleton (before running `generate_question_index.py`)

Write this structure in `<level>/<tag>/<question>/index.html` first; `generate_question_index.py` will fill in full styling, `Function & Parameters` (`sig-studio` extracted from `<h3>Signature</h3>`), syntax-highlighted `Go Implementation & Tests` tabs from `*.go`, KaTeX, and Mermaid scripts:

```html
<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="referrer" content="no-referrer" />
  <title>Title — Coding Practice</title>
</head>
<body>
  <main>
    <header class="q-header">
      <h1>Title</h1>
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="/index.html">Portfolio</a>
        <span class="sep">/</span>
        <a href="../../../index.html">coding</a>
        <span class="sep">/</span>
        <a href="../../index.html">medium</a>
        <span class="sep">/</span>
        <span>leetcode</span>
        <span class="sep">/</span>
        <strong>question_slug</strong>
      </nav>
    </header>

    <div class="q-meta">
      <div class="badges">
        <span class="badge badge-level badge-medium">MEDIUM</span>
        <span class="badge badge-num">LC-000</span>
        <span class="badge badge-meta">leetcode</span>
      </div>
      <div class="complexity-bar">
        <div class="cx-item"><span class="cx-label">Time</span><code>easy O(N^2) -&gt; hard O(N)</code></div>
        <div class="cx-item"><span class="cx-label">Space</span><code>easy O(1) -&gt; hard O(N)</code></div>
      </div>
    </div>

    <article id="readme-content">
      <p>LeetCode 000, medium, Topic. <a href="https://leetcode.com/problems/...">https://leetcode.com/problems/...</a>. Business analogy: ...</p>
      <h2>Problem</h2>
      ...
      <h3>Signature</h3>
      <pre><code class="language-go">func Solve(items []int) int</code></pre>
      ...
      <img alt="Problem Diagram" src="problem.svg" />
      <h2>解題口訣</h2>
      <blockquote><p><strong>口訣:</strong> ...</p></blockquote>
      <h2>Data Structures</h2>
      <table>...</table>
      <h2>Solving Direction</h2>
      <ul>...</ul>
      <h3>Approach 1: Name (<code>Component</code>)</h3>
      <img alt="Component: what the steps show and the result" src="component.svg" />
      <ul>...</ul>
      <h2>Sub-problems</h2>
      <ol>...</ol>
      <h2>Composition</h2>
      <div class="mermaid-wrap"><pre class="mermaid">flowchart LR ...</pre></div>
      <h2>Edge Cases</h2>
      <ul>...</ul>
    </article>
  </main>
</body>
</html>
```

### Step 2: Layout

```tree
<level>/<tag>/<question>/
├── index.html             # standalone question page + breakdown (no README.md)
├── problem.svg            # required: problem mechanics, input and target output
├── <component>.svg        # required per solution: step-by-step states on a concrete example
├── <component_a>.go       # one type / one responsibility, e.g. dlist.go
├── <component_b>.go       # e.g. trie.go, heap.go, union_find.go
└── main.go                # merged integration example + runnable CLI entry point (go run .)
```

- `level`: the canonical scale (`easy|medium|hard`). Always the **first** path segment. To map a platform-specific scale (HackerRank `intermediate` → `medium`, Codeforces `div2_c` → `hard`, AtCoder `gray` → `easy`, etc.) or to judge an unattributed question by semantics (constraints, structures used, line count), consult [`scripts/level-map.html`](../../../pkg/coding/scripts/level-map.html). That file is the single source of truth for platform → canonical mapping and semantic fallback; do not duplicate the table here.
- `tag`: the second path segment, exactly one of three — applied in this priority order:
    1. `company` (canonical slug from `docs/terminology.html`, e.g. `google`, `meta`) when the question has a confirmed company attribution.
    2. `platform` (lower-case: `leetcode`, `hackerrank`, `codeforces`, `atcoder`, `kattis`) when there is no company attribution but a known source judge exists.
    3. `general` only when the question has neither company nor platform — pure interview / practice / pasted statement.
- Path examples: `medium/meta/lru_cache/` (company known), `medium/leetcode/lru_cache/` (platform only), `hard/general/edit_distance/` (no source platform).
- `question`: snake_case slug of the title (`lru_cache`, `roads_and_libraries`). Package name = `main` for all files in the question directory so that `main.go` and its components can be directly executed via `go run .`.
- One file per component. A component is one struct plus its methods. Helpers used by one component live in that file; a helper used by two components becomes its own file.
- Do **not** create a separate `example.go` or `<question>.go` wrapper file; merge the integration example and `main()` directly into `main.go`, instantiating/calling the underlying component methods (`New<Type>(...).Method(...)`) or solution entry point directly inside `main.go`.

### Step 3: Object-oriented composition

- Every component is a struct with a `New<Type>(...)` constructor; state is private, behaviour is exported methods.
- Introduce an interface only where a variant of the question would swap the implementation (comparator, eviction policy, traversal order). One implementation, no interface.
- Use a design pattern only when the sub-problem list already shows the shape. Common fits:

| Pattern | When the breakdown shows |
| --- | --- |
| Strategy | a policy that variants change (eviction rule, cost function, comparison) |
| Composite / Iterator | walking a nested structure (tree, trie, segment tree) |
| Builder | many-step construction (graph from edge list, sparse table) |
| Template Method | same skeleton, one differing step (BFS vs Dijkstra relax) |
| Observer / Command | replaying an operation log (`["add","find"]` query streams) |

- Variant of an existing question: reuse the components, modify or swap one, do not copy the directory.

### Step 3b: Meaningful naming (no nonsense identifiers)

Function parameters, struct fields, and variables must carry domain-meaningful names. **Never use single-letter nonsense identifiers** like `n`, `c`, `x`, `u`, `v`, `s`, `t`, `k`, `m`, `q`:

- **Function signatures**: Even when the source judge provides abbreviated signatures (e.g. `CoinChange(n int, c []int)`), replace them with semantic names in the Go code and `index.html`:
  - `n` → `cityCount`, `nodeCount`, `targetAmount`, `arrayLength`, `capacity`
  - `c` → `costLib`, `coinValues`, `nodeValues`, `charVal`
  - `x` → `targetSum`, `deltaVal`, `queryVal`, `candidate`
  - `u, v` → `sourceCity, targetCity`, `nodeA, nodeB`, `fromNode, toNode`
  - `s, t` → `sourceNode, sinkNode`, `startCity, endCity`
  - `k` → `stepCount`, `kthLevel`, `windowSize`
  - `m` → `edgeCount`, `matrixRows`, `queryCount`
  - `q` → `queries`, `queryList`
- **Receiver names**: Standard Go short receivers (`s *Splicer`, `t *TreeLCA`) are permitted to avoid stutter, but method parameters and return values must be descriptive.
- **Loop indices**: `i`, `j` are strictly restricted to trivial 0-to-N sequential slice loops (`for i := 0; i < len(items); i++`). If an index represents domain logic (e.g. matrix row/col, bit position, tree depth, city ID), name it explicitly: `row`, `col`, `bitPos`, `depth`, `cityID`.

### Step 3c: Sub-problem annotations (`[<Subproblem>]`)

Every solution and component `.go` file (excluding `*_test.go`, `example*.go`, and `main.go`) must mark where each sub-problem is solved using `[<Subproblem>]` in the comment directly above it:

- **Tag format**: Use concise English technical labels in Title Case inside square brackets (e.g., `[Complement Lookup]`, `[Cycle Detection]`, `[BFS Level Graph]`, `[Union-Find]`). Keep tag names consistent between a component and any caller/entry point that invokes it.
- **Component & function level**: On component structs, functions, and solving methods, insert `[<Subproblem>]` right after the symbol name in Go doc comments (`// CycleDetector [<Subproblem>] checks...`), or place `// [<Subproblem>]` directly above when no symbol-prefixed doc comment exists. Skip trivial field-assignment constructors unless the constructor itself performs sub-problem computation (e.g., frequency counting or graph construction).
- **Inline block level**: Inside single-file, multi-phase, or orchestrating functions/methods, place `// [<Subproblem>]` on the line directly above each key block or delegation call that solves a sub-problem (preserving any existing inline comment text after the tag).

### Step 4: Integration run & executable entry (`main.go`)

`main.go` merges the integration example and the runnable entry point in `package main`:

- Instantiate the components directly (`scanner := NewEquilibriumScanner()`) and call their methods (`scanner.FindPivotIndex(...)`) inside `main()` (or helper `Example_*` functions called from `main()`), so the reader sees the parts and the whole in one executable file.
- Print with `fmt.Print*` and keep output deterministic (sort anything that comes out of a map before printing).
- A question with a single component still gets a `main.go` calling it on a concrete worked example (plus a degenerate input if helpful).
- Multiple flows can be organized as `Example_<feature>()` functions inside `main.go` and invoked sequentially from `main()`.

### Step 5: Verify, regenerate HTML, and report

```bash
# 靜態代碼分析
go vet ./<level>/<tag>/<question>/...

# 執行範例
go run ./<level>/<tag>/<question>/...

# 重新產生題目頁、總覽頁、難度頁與 Data Structure / Algo 定義頁
python3 pkg/coding/scripts/generate_question_index.py
```

`generate_question_index.py` reads `<level>/<tag>/<question>/index.html` and `*.go`, refreshes the question page (`q-header` with title + right-side breadcrumb, `q-meta` with tags + right-side complexity, `.mnemonic-section` for `解題口訣`, interactive Go/Python/JS/Java `Function & Parameters` editor extracted from `<h3>Signature</h3>`, syntax-highlighted `Go Implementation & Tests` tabs, KaTeX, Mermaid), and regenerates `pkg/coding/index.html`, `pkg/coding/{easy,medium,hard}/index.html`, `pkg/coding/data_structure/**/index.html`, and `pkg/coding/algo/**/index.html`. Report the tree, the data structures chosen, and the complexity. If `pkg/coding/index.html` lists modules, add one row for the question.

### Example: LeetCode 146 LRU Cache (medium)

Breakdown → sub-problems: (1) O(1) key lookup → `map[int]*node`; (2) O(1) recency reorder and eviction → doubly linked list with sentinels; (3) the cache = map + list kept in sync.

```tree
medium/leetcode/lru_cache/
├── index.html        # standalone breakdown + interactive page
├── dlist.go          # type dlist: PushFront, Remove, Back  (sub-problem 2)
└── main.go           # merged integration example + runnable entry point
```

If company attribution `meta` is confirmed, the folder moves to `medium/meta/lru_cache/` — same `index.html` (updating the breadcrumb and adding `<span class="badge badge-company">meta</span>`), same code, only the second segment of the path changes; `leetcode` stays in `badge-meta`.

`lru_cache.go` only does: lookup in `index`, call `order.Remove`/`order.PushFront`, evict `order.Back()` when `len(index) > cap`. The list never knows about keys' values; the cache never touches `prev`/`next`.

```mermaid
flowchart LR
    Client["Client / Judge Call"] --> LRUCache["LRUCache (Entry Point)"]
    subgraph Components
        Index["index: map[int]*node<br/>(O(1) Key Lookup)"]
        DList["order: *dlist<br/>(O(1) Recency Ordering)"]
    end
    LRUCache --> Index
    LRUCache --> DList
    Index -.->|node pointer| DList
```

### Common Mistakes

| Mistake | Fix |
| --- | --- |
| Creating `README.md` in a question directory | Only create `index.html`; `README.md` is not used in question directories |
| Files dropped at repo/module root | Create `<level>/<tag>/<question>/` before writing anything |
| Guessing a platform for an unattributed question | No platform named → `<level>/general/<question>/` (general is the last-resort tag, not the first) |
| Writing `general` or `null` in `.badge-company` | Omit `<span class="badge badge-company">` entirely; folder tag falls back to platform or general |
| Putting `level` after platform (`hackerrank/intermediate/foo/`) | Level is always the first path segment: `medium/hackerrank/foo/` |
| Confusing source platform with company | They are independent badges (`badge-meta` vs `badge-company`); folder tag resolves `company` → `platform` → `general` |
| Putting breadcrumb above `<h1>` or complexity in a separate box | Place `.breadcrumb` on the right side of `<h1>` inside `.q-header`, and `.complexity-bar` on the right side of `.badges` inside `.q-meta` |
| Missing complexity fields in `.q-meta` | Include `Time` and `Space` with progression stages (`easy ... -> hard ...`) inside `.complexity-bar` |
| ASCII art or text drawings | Use SVG for problem and solution-step visuals, Mermaid (`flowchart`, `graph`, `stateDiagram-v2`) inside `<div class="mermaid-wrap"><pre class="mermaid">` for structure and wiring |
| Missing solution SVG, or a box template with no steps | Add `<component>.svg` per solution under its `<h3>` in `Solving Direction`, tracing a concrete example to the final answer |
| Missing Mermaid diagram in visual problem or composition | Include a Mermaid diagram in `Problem` Worked Example for structure/tree/graph/flow and in `Composition` for component wiring |
| Vague `<h2>Problem</h2>` description (missing rules, flow, or goal) | Explicitly state **Conditions**, **Flow**, and **What It Looks For**, and trace the flow step-by-step in Worked Example |
| Wrong section order after `<h2>Problem</h2>` | Follow the exact order: `Problem` → `解題口訣` → `Data Structures` → `Solving Direction` → `Sub-problems` → `Composition` → `Edge Cases` → `Related Problems` |
| Putting reference implementation inside `<h2>Problem</h2>` | Keep `Problem` free of implementation code (only `<h3>Signature</h3>` belongs there); full Go code is rendered at the bottom from `.go` files by `generate_question_index.py` |
| Missing problem SVG before `<h2>解題口訣</h2>` | Include `<img alt="Problem Diagram" src="problem.svg" />` or inline `<div class="svg-wrap"><svg>` at the end of `Problem` right before `<h2>解題口訣</h2>` |
| Missing or unhighlighted `<h2>解題口訣</h2>` | Always place `<h2>解題口訣</h2>` right below `Problem` using `<blockquote><p><strong>...</strong></p></blockquote>` |
| Stale or missing `index.html` sections after adding/editing a question | Run `python3 pkg/coding/scripts/generate_question_index.py` to refresh question pages and regenerate root, level, data structure, and algo `index.html` pages |
| Nonsense single-letter parameter or variable names (`n`, `c`, `x`, etc.) | Use domain-meaningful names (e.g. `cityCount`, `nodeValues`, `targetAmount`, `sourceNode`) |
| Missing `[<Subproblem>]` annotations on solution code | Annotate both component/function declarations (`// Symbol [<Subproblem>] ...`) and key inline/orchestration blocks (`// [<Subproblem>]`) |
| Breakdown written after the code as a summary | `index.html` (`Sub-problems`, `Data Structures`, `Solving Direction`) exists before the first `.go` file |
| Interface for a single implementation | Concrete struct; add the interface when the second implementation arrives |
| Missing `main.go` | Every question directory must include `main.go` merging the integration example and `main()` |
| Separate `example.go` left behind | Merge `example.go` into `main.go` so each question has one runnable entry point |
| An example printing map iteration order | Sort before printing so output stays deterministic |
