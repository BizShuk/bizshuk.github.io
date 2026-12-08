# Visa Coding Assignment Base Expansion Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Expand Visa company coding assignment coverage in `coding/` with 2 Medium and 2 Hard algorithmic problems covering CodeSignal and HackerRank OA patterns.

**Architecture:** Each problem follows the canonical `coding/<level>/visa/<slug>/` 3-tier structure containing:
1. `README.md` with YAML frontmatter, business analogy, problem description, constraints, and Mermaid diagram.
2. Domain component(s) implementing discrete logic.
3. Entrypoint orchestrator function.
4. Table-driven unit test suite.
5. Integration example (`example.go`) with `// Output:` block.
6. Main CLI runner (`main.go`).
Finally, synchronize `coding/README.md`.

**Tech Stack:** Go 1.22+, `pkg/data_structure` (MaxHeap, generic priority queue), Go standard library (`testing`, `fmt`, `sort`, `math`).

## Global Constraints
- Target directory layout: `coding/<level>/visa/<question>/`
- Language: Go (`go test ./...`, `go build ./...`)
- Do not use git worktrees or branches; develop on current working copy.
- No backward compatibility shims or unused speculative abstractions.

---

### Task 1: Medium Problem 1 - Alternating Parity Operations

**Files:**
- Create: `coding/medium/visa/alternating_parity_operations/README.md`
- Create: `coding/medium/visa/alternating_parity_operations/parity_transformer.go`
- Create: `coding/medium/visa/alternating_parity_operations/alternating_parity.go`
- Create: `coding/medium/visa/alternating_parity_operations/alternating_parity_test.go`
- Create: `coding/medium/visa/alternating_parity_operations/example.go`
- Create: `coding/medium/visa/alternating_parity_operations/main.go`

**Interfaces:**
- Produces: `func CountDivisionsToParity(value int, targetParity int) (int, bool)`
- Produces: `func CalculateMinParityOperations(arr []int) int`

- [ ] **Step 1: Create `README.md`**
Write YAML frontmatter, business context, problem statement, and diagram.

- [ ] **Step 2: Write failing unit test `alternating_parity_test.go`**
Write table-driven tests for empty array, already alternating, division needed, and impossible cases.

- [ ] **Step 3: Run test to verify it fails**
Run: `go test ./coding/medium/visa/alternating_parity_operations/...`
Expected: FAIL (compilation error, functions not defined).

- [ ] **Step 4: Implement `parity_transformer.go` and `alternating_parity.go`**
Implement the division simulation and dual-template matching.

- [ ] **Step 5: Implement `example.go` and `main.go`**
Write integration example with `// Output:` and standalone `main.go`.

- [ ] **Step 6: Run tests and verify build**
Run: `go test -v ./coding/medium/visa/alternating_parity_operations/...`
Expected: PASS
Run: `go build ./coding/medium/visa/alternating_parity_operations/...`
Expected: Build succeeds without errors.

---

### Task 2: Medium Problem 2 - Longest Common Prefix Lookup

**Files:**
- Create: `coding/medium/visa/longest_common_prefix_lookup/README.md`
- Create: `coding/medium/visa/longest_common_prefix_lookup/digit_trie.go`
- Create: `coding/medium/visa/longest_common_prefix_lookup/longest_common_prefix_lookup.go`
- Create: `coding/medium/visa/longest_common_prefix_lookup/longest_common_prefix_lookup_test.go`
- Create: `coding/medium/visa/longest_common_prefix_lookup/example.go`
- Create: `coding/medium/visa/longest_common_prefix_lookup/main.go`

**Interfaces:**
- Produces: `type DigitTrieNode struct`
- Produces: `type DigitTrie struct`
- Produces: `func NewDigitTrie() *DigitTrie`
- Produces: `func (trie *DigitTrie) Insert(number int)`
- Produces: `func (trie *DigitTrie) LongestPrefixLength(number int) int`
- Produces: `func FindLongestCommonPrefix(arr1 []int, arr2 []int) int`

- [ ] **Step 1: Create `README.md`**
Write YAML frontmatter, BIN routing business context, constraints, and diagram.

- [ ] **Step 2: Write failing unit test `longest_common_prefix_lookup_test.go`**
Write table-driven tests covering prefix matches, disjoint arrays, single digits, and large numbers.

- [ ] **Step 3: Run test to verify it fails**
Run: `go test ./coding/medium/visa/longest_common_prefix_lookup/...`
Expected: FAIL.

- [ ] **Step 4: Implement `digit_trie.go` and `longest_common_prefix_lookup.go`**
Implement digit trie insertion, traversal, and comparison entrypoint.

- [ ] **Step 5: Implement `example.go` and `main.go`**
Add integration example and executable demo.

- [ ] **Step 6: Run tests and verify build**
Run: `go test -v ./coding/medium/visa/longest_common_prefix_lookup/...`
Expected: PASS
Run: `go build ./coding/medium/visa/longest_common_prefix_lookup/...`
Expected: Build succeeds.

---

### Task 3: Hard Problem 1 - Cross-Border Refueling Relay

**Files:**
- Create: `coding/hard/visa/cross_border_refueling_relay/README.md`
- Create: `coding/hard/visa/cross_border_refueling_relay/relay_heap.go`
- Create: `coding/hard/visa/cross_border_refueling_relay/cross_border_refueling_relay.go`
- Create: `coding/hard/visa/cross_border_refueling_relay/cross_border_refueling_relay_test.go`
- Create: `coding/hard/visa/cross_border_refueling_relay/example.go`
- Create: `coding/hard/visa/cross_border_refueling_relay/main.go`

**Interfaces:**
- Produces: `func MinRefuelingRelays(target int, startFuel int, stations [][]int) int`
- Produces: `type RelayHeap struct`

- [ ] **Step 1: Create `README.md`**
Write YAML frontmatter, payment settlement relay analogy, constraints, sequence diagram.

- [ ] **Step 2: Write failing unit test `cross_border_refueling_relay_test.go`**
Table-driven tests: unreachable target, zero stations needed, greedy choice verification, all stations required.

- [ ] **Step 3: Run test to verify it fails**
Run: `go test ./coding/hard/visa/cross_border_refueling_relay/...`
Expected: FAIL.

- [ ] **Step 4: Implement `relay_heap.go` and `cross_border_refueling_relay.go`**
Implement max-heap priority queue and greedy forward scanner.

- [ ] **Step 5: Implement `example.go` and `main.go`**
Add integration example with `// Output:` and CLI main.

- [ ] **Step 6: Run tests and verify build**
Run: `go test -v ./coding/hard/visa/cross_border_refueling_relay/...`
Expected: PASS
Run: `go build ./coding/hard/visa/cross_border_refueling_relay/...`
Expected: Build succeeds.

---

### Task 4: Hard Problem 2 - Maximal Score After K Operations

**Files:**
- Create: `coding/hard/visa/maximal_score_k_operations/README.md`
- Create: `coding/hard/visa/maximal_score_k_operations/credit_pool.go`
- Create: `coding/hard/visa/maximal_score_k_operations/maximal_score_k_operations.go`
- Create: `coding/hard/visa/maximal_score_k_operations/maximal_score_k_operations_test.go`
- Create: `coding/hard/visa/maximal_score_k_operations/example.go`
- Create: `coding/hard/visa/maximal_score_k_operations/main.go`

**Interfaces:**
- Produces: `type CreditPool struct`
- Produces: `func MaxScoreKOperations(nums []int, k int) int64`

- [ ] **Step 1: Create `README.md`**
Write YAML frontmatter, dynamic credit pool business analogy, ceiling formula, Mermaid chart.

- [ ] **Step 2: Write failing unit test `maximal_score_k_operations_test.go`**
Table-driven tests: single element repeated ceiling reduction, large values, k > len(nums), tie values.

- [ ] **Step 3: Run test to verify it fails**
Run: `go test ./coding/hard/visa/maximal_score_k_operations/...`
Expected: FAIL.

- [ ] **Step 4: Implement `credit_pool.go` and `maximal_score_k_operations.go`**
Implement heap-backed credit pool and k-step extraction loop with ceiling division.

- [ ] **Step 5: Implement `example.go` and `main.go`**
Add integration example and CLI demo.

- [ ] **Step 6: Run tests and verify build**
Run: `go test -v ./coding/hard/visa/maximal_score_k_operations/...`
Expected: PASS
Run: `go build ./coding/hard/visa/maximal_score_k_operations/...`
Expected: Build succeeds.

---

### Task 5: Master Documentation & Workspace-Wide Verification

**Files:**
- Modify: `coding/README.md`

- [ ] **Step 1: Update `coding/README.md`**
Add all 4 newly implemented problems under `medium/visa/` and `hard/visa/` with time/space complexity notes.

- [ ] **Step 2: Run entire test suite across all Visa assignments**
Run: `go test -v ./coding/medium/visa/... ./coding/hard/visa/...`
Expected: PASS on all 6 packages (2 existing + 4 new).

- [ ] **Step 3: Build entire workspace**
Run: `go build ./coding/...`
Expected: Success with exit code 0.
