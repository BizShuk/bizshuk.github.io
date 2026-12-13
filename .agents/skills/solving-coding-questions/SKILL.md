---
name: solving-coding-questions
description: Use when asked to solve, add, or rework an algorithm / coding-interview / online-judge question (LeetCode, HackerRank, Codeforces, AtCoder, Kattis, a pasted problem statement) in a practice repo, or when a question directory needs a README or breakdown. Triggers on "solve this question", "add question", "LeetCode 146", "HackerRank contacts", "刷題", "解這題", "新增題目".
allowed-tools: Bash, Read, Write, Edit, Glob, Grep
user-invocable: true
---

# Solving Coding Questions

Deliverable = one question directory whose README explains the breakdown, whose Go files each own one component, and whose `main.go` merges the integration example and runnable entry point so the composition is directly executable via `go run .`. Language is Go unless the user names another. Do not create unit test files (`*_test.go`).

## Step 1: Breakdown before code

Write the breakdown into `README.md` **first**, then implement it. The README begins with a YAML frontmatter block, then the breakdown sections.

### Frontmatter (mandatory)

```yaml
---
platform: hackerrank | leetcode | codeforces | atcoder | kattis | general
level: easy | medium | hard
company: google | meta | amazon | netflix | microsoft | apple | ... # optional
number: LC-146 | HR-contacts # optional, canonical id
time_complexity: easy O(N x N) -> hard O(N)
space_complexity: easy O(1) -> hard O(N)
---
```

- `platform`: the source judge, lower-case. Unattributed / interview-only questions use `general`. **Independent of `company`** — a question with a confirmed `company` still carries its source `platform` here (e.g. `lru_cache` is `platform: leetcode, company: meta`).
- `company`: which company the question is associated with (canonical slugs in `docs/terminology.md`). **Omit the field entirely** when no company attribution exists; the absence of `company` is the explicit signal "no company tag". Do not write `company: general` or `company: null` — the missing key is the contract.
- `time_complexity`: progression across solution stages, from naive/baseline (`easy`) to optimal (`hard`), e.g. `easy O(N x N) -> hard O(N)` or multi-stage `easy O(N x N x N) -> medium O(N x N) -> hard O(N)`. Mandatory on every question to document the optimization journey.
- `space_complexity`: progression of auxiliary/extra memory usage across stages, e.g. `easy O(1) -> hard O(N)` or `easy O(N) -> hard O(1)`. Mandatory on every question.
- Folder layout uses `level` first, then `tag` second where `tag` resolves in this priority: `company` → `platform` → `general`. `company` overrides `platform` in the folder even though both fields coexist in frontmatter.

### Breakdown sections (in order)

| Section                | Content                                                                                                                                                                                                                                                                                       |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `# <Title>`            | one-line business analogy (platform / level / number already in frontmatter)                                                                                                                                                                                                                  |
| `## Problem`           | problem description clearly spelling out **Conditions**, **Flow**, and **What It Looks For**, followed by `### Signature` (domain-meaningful parameter names), `### Constraints`, `### Worked Example` (step-by-step flow trace + Mermaid diagram for visual inputs or state transitions), and a **Problem SVG** (`![Problem Diagram](problem.svg)` or inline `<svg>`) at the end of `## Problem` right before `## 解題口訣` |
| `## 解題口訣`          | 1-2 句濃縮核心不變量與操作步驟的記憶口訣, 以 blockquote (`> **...**`) 呈現使其在 Markdown 與生成的 HTML 中醒目高亮; 位於 `## Problem` 之下、`Function & Parameters` 與 `## Data Structures` 之上                                                                                   |
| `## Data Structures`   | table: structure, what it stores, why it fits the sub-problems, cost of the operation it serves                                                                                                                                                                                               |
| `## Solving Direction` | 3-6 lines of high-level abstraction: the invariant to keep, the greedy/DP/graph idea tying sub-problems and data structures together, why naive TLEs                                                                                                                                          |
| `## Sub-problems`      | numbered list: each small sub-problem, the component (file + type) that solves it, and its complexity                                                                                                                                                                                         |
| `## Composition`       | how the entry point wires the components; Mermaid flowchart showing component interaction; which component to swap for a variant                                                                                                                                                              |
| `## Edge Cases`        | bullets of boundary and degenerate cases to handle                                                                                                                                                                                                                                            |
| `## Related Problems`  | optional cross-links to related questions (`../../../<level>/<tag>/<question>/README.md`)                                                                                                                                                                                                     |

A question with only one sub-problem still lists it; the list is what the file layout is built from.

#### Making `## Problem` clear

Write the `## Problem` body so a reader can immediately grasp the mechanics without guessing:

- **Conditions**: what each input represents, allowed operations or rules, and what triggers special/error cases (e.g. cycles, invalid input, ties).
- **Flow**: how inputs/operations progress, propagate, or transition state step-by-step.
- **What It Looks For**: the exact target to compute, optimize, or return, including output format, ordering, tie-breaking, and error returns.
- **`### Worked Example`**: walk through a concrete input step-by-step along the **Flow** (input → intermediate steps/states → final output), not just input and answer.

### Diagram Standards (SVG & Mermaid)

- **Problem Visual (`## Problem`, right before `## 解題口訣`)**: Every question must include a clean **SVG** illustrating the problem mechanics, inputs, and target output (saved as `problem.svg` in the question directory and linked via `![Problem Diagram](problem.svg)` so it renders on both GitHub and `index.html`, or embedded as an inline `<svg>`).
- **Flow & Architecture Diagrams (Mermaid)**: Structural walkthroughs (`### Worked Example` in `## Problem`, or `## Solving Direction`) and component wiring (`## Composition`) must be rendered using fenced `mermaid` code blocks. **Never use ASCII art or plain-text drawings.**

- **When to generate a Mermaid diagram**:
    1. **Structural / State Walkthrough** (`### Worked Example` in `## Problem`, or `## Solving Direction`): trees, graphs, linked lists, tries, interval timelines, network flows, or DP state machines (`graph TD`, `flowchart LR`, `stateDiagram-v2`).
    2. **Component Architecture & Composition** (`## Composition`): illustrating how the top-level question struct wires and delegates to lower-level component structs (`flowchart TD` or `flowchart LR`).
- **Syntax rules**:
    - Always quote node labels containing brackets, parentheses, colons, or type definitions to prevent syntax errors (e.g., `N1["Node 1 (val = 1)"]`, `Map["map[int]*node"]`).
    - Keep diagrams clean and focused on structural clarity and invariants.

## Step 2: Layout

```tree
<level>/<tag>/<question>/
├── README.md              # the breakdown above (the question file)
├── problem.svg            # visual SVG illustrating the problem (linked at end of ## Problem)
├── index.html             # generated static page (Problem, 解題口訣, Function & Parameters, ...)
├── <component_a>.go       # one type / one responsibility, e.g. dlist.go
├── <component_b>.go       # e.g. trie.go, heap.go, union_find.go
└── main.go                # merged integration example + runnable CLI entry point (go run .)
```

- `level`: the canonical scale (`easy|medium|hard`). Always the **first** path segment. To map a platform-specific scale (HackerRank `intermediate` → `medium`, Codeforces `div2_c` → `hard`, AtCoder `gray` → `easy`, etc.) or to judge an unattributed question by semantics (constraints, structures used, line count), consult [`scripts/level-map.md`](../../scripts/level-map.md). That file is the single source of truth for platform → canonical mapping and semantic fallback; do not duplicate the table here.
- `tag`: the second path segment, exactly one of three — applied in this priority order:
    1. `company` (canonical slug from `docs/terminology.md`, e.g. `google`, `meta`) when the question has a confirmed company attribution.
    2. `platform` (lower-case: `leetcode`, `hackerrank`, `codeforces`, `atcoder`, `kattis`) when there is no company attribution but a known source judge exists.
    3. `general` only when the question has neither company nor platform — pure interview / practice / pasted statement.
- Path examples: `medium/meta/lru_cache/` (company known), `medium/leetcode/lru_cache/` (platform only), `hard/general/edit_distance/` (no source platform).
- `question`: snake_case slug of the title (`lru_cache`, `roads_and_libraries`). Package name = `main` for all files in the question directory so that `main.go` and its components can be directly executed via `go run .`.
- One file per component. A component is one struct plus its methods. Helpers used by one component live in that file; a helper used by two components becomes its own file.
- Do **not** create a separate `example.go` or `<question>.go` wrapper file; merge the integration example and `main()` directly into `main.go`, instantiating/calling the underlying component methods (`New<Type>(...).Method(...)`) or solution entry point directly inside `main.go`.

## Step 3: Object-oriented composition

- Every component is a struct with a `New<Type>(...)` constructor; state is private, behaviour is exported methods.
- Introduce an interface only where a variant of the question would swap the implementation (comparator, eviction policy, traversal order). One implementation, no interface.
- Use a design pattern only when the sub-problem list already shows the shape. Common fits:

| Pattern              | When the breakdown shows                                                 |
| -------------------- | ------------------------------------------------------------------------ |
| Strategy             | a policy that variants change (eviction rule, cost function, comparison) |
| Composite / Iterator | walking a nested structure (tree, trie, segment tree)                    |
| Builder              | many-step construction (graph from edge list, sparse table)              |
| Template Method      | same skeleton, one differing step (BFS vs Dijkstra relax)                |
| Observer / Command   | replaying an operation log (`["add","find"]` query streams)              |

- Variant of an existing question: reuse the components, modify or swap one, do not copy the directory.

## Step 3b: Meaningful naming (no nonsense identifiers)

Function parameters, struct fields, and variables must carry domain-meaningful names. **Never use single-letter nonsense identifiers** like `n`, `c`, `x`, `u`, `v`, `s`, `t`, `k`, `m`, `q`:

- **Function signatures**: Even when the source judge provides abbreviated signatures (e.g. `CoinChange(n int, c []int)`), replace them with semantic names in the Go code and README:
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

## Step 3c: Sub-problem annotations (`[<Subproblem>]`)

Every solution and component `.go` file (excluding `*_test.go`, `example*.go`, and `main.go`) must mark where each sub-problem is solved using `[<Subproblem>]` in the comment directly above it:

- **Tag format**: Use concise English technical labels in Title Case inside square brackets (e.g., `[Complement Lookup]`, `[Cycle Detection]`, `[BFS Level Graph]`, `[Union-Find]`). Keep tag names consistent between a component and any caller/entry point that invokes it.
- **Component & function level**: On component structs, functions, and solving methods, insert `[<Subproblem>]` right after the symbol name in Go doc comments (`// CycleDetector [<Subproblem>] checks...`), or place `// [<Subproblem>]` directly above when no symbol-prefixed doc comment exists. Skip trivial field-assignment constructors unless the constructor itself performs sub-problem computation (e.g., frequency counting or graph construction).
- **Inline block level**: Inside single-file, multi-phase, or orchestrating functions/methods, place `// [<Subproblem>]` on the line directly above each key block or delegation call that solves a sub-problem (preserving any existing inline comment text after the tag).

## Step 4: Integration run & executable entry (`main.go`)

`main.go` merges the integration example and the runnable entry point in `package main`:

- Instantiate the components directly (`scanner := NewEquilibriumScanner()`) and call their methods (`scanner.FindPivotIndex(...)`) inside `main()` (or helper `Example_*` functions called from `main()`), so the reader sees the parts and the whole in one executable file.
- Print with `fmt.Print*` and keep output deterministic (sort anything that comes out of a map before printing).
- A question with a single component still gets a `main.go` calling it on a concrete worked example (plus a degenerate input if helpful).
- Multiple flows can be organized as `Example_<feature>()` functions inside `main.go` and invoked sequentially from `main()`.

## Step 5: Verify, regenerate HTML, and report

```bash
# 靜態代碼分析
go vet ./<level>/<tag>/<question>/...

# 執行範例
go run ./<level>/<tag>/<question>/...

# 重新產生題目頁、總覽頁、難度頁與 Data Structure / Algo 定義頁
python3 pkg/coding/scripts/generate_question_index.py
```

`generate_question_index.py` regenerates `<level>/<tag>/<question>/index.html` (rendering `## 解題口訣` as a highlighted callout right below `## Problem` and above the interactive Go/Python/JS/Java `Function & Parameters` editor), `pkg/coding/index.html`, `pkg/coding/{easy,medium,hard}/index.html`, `pkg/coding/pkg/data_structure/index.html`, and `pkg/coding/pkg/algo/**/index.html`. Report the tree, the data structures chosen, and the complexity. If the repo has a README module list, add one row for the question.

## Example: LeetCode 146 LRU Cache (medium)

Breakdown → sub-problems: (1) O(1) key lookup → `map[int]*node`; (2) O(1) recency reorder and eviction → doubly linked list with sentinels; (3) the cache = map + list kept in sync.

```tree
medium/leetcode/lru_cache/
├── README.md
├── dlist.go          # type dlist: PushFront, Remove, Back  (sub-problem 2)
└── main.go           # merged integration example + runnable entry point
```

If company attribution `meta` is confirmed, the folder moves to `medium/meta/lru_cache/` — same README, same code, only the second segment of the path changes; `platform: leetcode` stays in frontmatter. Frontmatter includes:

```yaml
---
platform: leetcode
level: hard
company: meta
number: LC-146
time_complexity: easy O(C) -> hard O(1)
space_complexity: easy O(C) -> hard O(C)
---
```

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

## Common Mistakes

| Mistake                                                                  | Fix                                                                                                                                                                              |
| ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Files dropped at repo/module root                                        | Create `<platform>/<level>/<question>/` before writing anything                                                                                                                  |
| Guessing a platform for an unattributed question                         | No platform named → `<level>/general/<question>/` (general is the last-resort tag, not the first)                                                                                |
| Writing `company: general` / `company: null` to mean "no company"        | Omit the `company` key entirely; folder tag falls back to platform or general                                                                                                    |
| Putting `level` after platform (`hackerrank/intermediate/foo/`)          | Level is always the first path segment: `intermediate/hackerrank/foo/`                                                                                                           |
| Confusing source platform with company                                   | They are independent frontmatter fields; folder tag resolves `company` → `platform` → `general`                                                                                  |
| Frontmatter missing on a new README                                      | Step 1 mandates the YAML block before any `## Problem` section                                                                                                                   |
| Frontmatter missing complexity fields                                    | Include `time_complexity` and `space_complexity` with progression stages (`easy ... -> hard ...`)                                                                                |
| ASCII art or text drawings instead of Mermaid                            | Always use Mermaid (`flowchart`, `graph`, `stateDiagram-v2`) inside fenced code blocks                                                                                           |
| Missing Mermaid diagram in visual problem or composition                 | Include a Mermaid diagram in `### Worked Example` (under `## Problem`) for structure/tree/graph/flow and in `## Composition` for component wiring                                |
| Vague `## Problem` description (missing rules, flow, or goal)            | Explicitly state **Conditions**, **Flow**, and **What It Looks For**, and trace the flow step-by-step in `### Worked Example`                                                    |
| Wrong section order after `### Worked Example`                           | Follow the exact order: `## Problem` (ending with `### Worked Example`) → `## 解題口訣` → `## Data Structures` → `## Solving Direction` → `## Sub-problems` → `## Composition` → `## Edge Cases` → `## Related Problems` |
| Putting reference implementation inside `## Problem` (e.g. `### Go 參考實作`) | Keep `## Problem` free of implementation code (only `### Signature` belongs there); full Go code is rendered at the bottom from `.go` files by `generate_question_index.py` |
| Missing problem SVG before `## 解題口訣`                                  | Include `problem.svg` (`![Problem Diagram](problem.svg)`) or inline `<svg>` at the end of `## Problem` right before `## 解題口訣`                                                                                |
| Missing or unhighlighted `## 解題口訣`                                   | Always place `## 解題口訣` right below `## Problem` using a blockquote (`> **...**`) so it is highlighted in both `README.md` and the generated `index.html`                                                      |
| Stale or missing `index.html` after adding/editing a question            | Run `python3 pkg/coding/scripts/generate_question_index.py` to regenerate question, level, root, data structure, and algo `index.html` pages                                                              |
| Nonsense single-letter parameter or variable names (`n`, `c`, `x`, etc.) | Use domain-meaningful names (e.g. `cityCount`, `nodeValues`, `targetAmount`, `sourceNode`)                                                                                       |
| Missing `[<Subproblem>]` annotations on solution code                    | Annotate both component/function declarations (`// Symbol [<Subproblem>] ...`) and key inline/orchestration blocks (`// [<Subproblem>]`)                                         |
| No README, breakdown only in the chat reply                              | README first; the reply summarises the README                                                                                                                                    |
| `node`, list ops, and cache in one file                                  | One struct per file; entry file composes                                                                                                                                         |
| Breakdown written after the code as a summary                            | `Sub-problems` + `Data Structures` + `Solving Direction` sections exist before the first `.go` file                                                                              |
| Interface for a single implementation                                    | Concrete struct; add the interface when the second implementation arrives                                                                                                        |
| Missing `main.go`                                                        | Every question directory must include `main.go` merging the integration example and `main()`                                                                                     |
| Separate `example.go` left behind                                        | Merge `example.go` into `main.go` so each question has one runnable entry point                                                                                                  |
| An example printing map iteration order                                  | Sort before printing so output stays deterministic                                                                                                                               |
