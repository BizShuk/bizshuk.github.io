# 規格文件：共用資料結構套件 `pkg/data_structure` (ds)

- 日期：2026-09-21
- 狀態：Approved
- 目標：建立 `coding` 模組的共用資料結構套件，封裝高頻演算法資料結構，並在題目中統一使用 `import ds "coding/pkg/data_structure"` 引用，消除題目間重複實作。

## 1. 架構與設計原則

1. **單一職責 (One File One Responsibility)**：每個資料結構擁有獨立的 `.go` 與對應的 `_test.go`。
2. **泛型支援 (Go Generics)**：適用結構採用 Go Generics（`any`、`cmp.Ordered` 等），保證型別安全與跨題目複用能力。
3. **簡潔別名 (Import Alias)**：所有外部呼叫端統一使用別名 `ds`：
   ```go
   import ds "coding/pkg/data_structure"
   ```
4. **零外部依賴 (Zero External Dependencies)**：僅使用 Go 標準庫（如 `container/heap`、`cmp`）。

## 2. 目錄與檔案配置

```tree
pkg/data_structure/
├── list_node.go               # ListNode[T any] 單向鏈結節點與序列化轉換工具
├── list_node_test.go
├── doubly_linked_list.go      # DoublyLinkedList[T any] 泛型雙向鏈結串列
├── doubly_linked_list_test.go
├── priority_queue.go          # PriorityQueue[T any] 自定義比較函式之優先隊列
├── priority_queue_test.go
├── min_heap.go                # MinHeap[T cmp.Ordered] 泛型最小堆積
├── min_heap_test.go
├── max_heap.go                # MaxHeap[T cmp.Ordered] 泛型最大堆積
├── max_heap_test.go
├── union_find.go              # UnionFind 互斥集（支援路徑減半與按大小合併）
├── union_find_test.go
├── trie.go                    # Trie 字典前綴樹（字元插入與前綴命中計數）
├── trie_test.go
├── binary_trie.go             # BinaryTrie 二進位前綴樹（位元最大 XOR 檢索）
├── binary_trie_test.go
├── tree_lca.go                # TreeLCA 樹狀倍增結構（LCA 與樹上距離計算）
└── tree_lca_test.go
```

## 3. 資料結構規格詳情

### 3.1 `list_node.go`
- **結構**：
  ```go
  type ListNode[T any] struct {
      Val  T
      Next *ListNode[T]
  }
  ```
- **輔助函式**：
  - `NewListNode[T any](val T) *ListNode[T]`
  - `ListFromSlice[T any](values []T) *ListNode[T]`
  - `(node *ListNode[T]) ToSlice() []T`

### 3.2 `doubly_linked_list.go`
- **結構**：
  ```go
  type DNode[T any] struct {
      Val        T
      prev, next *DNode[T]
  }
  type DoublyLinkedList[T any] struct { ... }
  ```
- **核心方法**：
  - `NewDoublyLinkedList[T any]() *DoublyLinkedList[T]`
  - `PushFront(node *DNode[T])`
  - `Remove(node *DNode[T])`
  - `MoveToFront(node *DNode[T])`
  - `Back() *DNode[T]`
  - `Len() int`

### 3.3 `priority_queue.go`
- **結構**：
  ```go
  type PriorityQueue[T any] struct { ... }
  ```
- **構造器**：`NewPriorityQueue[T any](less func(a, b T) bool) *PriorityQueue[T]`
- **核心方法**：
  - `Push(item T)`
  - `Pop() T`
  - `Peek() (T, bool)`
  - `Len() int`

### 3.4 `min_heap.go` & `max_heap.go`
- **結構**：
  - `MinHeap[T cmp.Ordered]`
  - `MaxHeap[T cmp.Ordered]`
- **核心方法**：
  - `NewMinHeap[T cmp.Ordered]() *MinHeap[T]`
  - `NewMaxHeap[T cmp.Ordered]() *MaxHeap[T]`
  - `Push(item T)`, `Pop() T`, `Peek() (T, bool)`, `Len() int`

### 3.5 `union_find.go`
- **結構**：
  ```go
  type UnionFind struct {
      parent []int
      size   []int
      sets   int
  }
  ```
- **核心方法**：
  - `NewUnionFind(elementCount int) *UnionFind`
  - `Add(element int)`
  - `Find(element int) int`
  - `Union(elementA, elementB int) bool`
  - `Sets() int`

### 3.6 `trie.go`
- **結構**：`TrieNode` 與 `Trie`
- **核心方法**：
  - `NewTrie() *Trie`
  - `Insert(word string)`
  - `FindCount(prefix string) int`

### 3.7 `binary_trie.go`
- **結構**：`BinaryTrieNode` 與 `BinaryTrie`
- **核心方法**：
  - `NewBinaryTrie() *BinaryTrie`
  - `Insert(val int)`
  - `QueryMaxXOR(val int) int`

### 3.8 `tree_lca.go`
- **結構**：`TreeLCA`
- **核心方法**：
  - `NewTreeLCA(nodeCount int, edges [][]int, rootNode int) *TreeLCA`
  - `LCA(nodeA, nodeB int) int`
  - `Distance(nodeA, nodeB int) int`
  - `KthAncestor(targetNode, stepCount int) int`

## 4. 題目重構與引用規格

以下題目將刪除各自內部的重疊資料結構檔案，並全面導入 `import ds "coding/pkg/data_structure"`：

| 題目目錄 | 刪除原檔案 | 替換使用之共用結構 |
|---|---|---|
| `easy/leetcode/merge_two_sorted_lists/` | `list_node.go`, `list_codec.go` | `ds.ListNode[int]`, `ds.ListFromSlice`, `ToSlice()` |
| `easy/leetcode/linked_list_cycle/` | `list_node.go` | `ds.ListNode[int]` |
| `medium/leetcode/number_of_islands/` | `union_find.go` | `ds.UnionFind` |
| `hard/leetcode/lru_cache/` | `dlist.go` | `ds.DoublyLinkedList` |
| `medium/hackerrank/shortest_reach/` | 移除行內手刻 priorityQueue | `ds.PriorityQueue[pqItem]` |
| `medium/hackerrank/contacts/` | 移除行內手刻 ContactsTrie | `ds.Trie` |
| `hard/hackerrank/maximum_xor/` | 移除行內手刻 BinaryTrie | `ds.BinaryTrie` |
| `hard/hackerrank/lowest_common_ancestor/` | 移除行內手刻 TreeLCA | `ds.TreeLCA` |

## 5. 驗證與測試

1. **套件單元測試**：`go test -v ./pkg/data_structure/...` 全數 PASS。
2. **全專案單元測試**：`go test -v ./...` 全數 PASS。
3. **靜態檢查**：`go vet ./...` 零 warning/error。
4. **建置檢查**：`go build ./...` 零編譯錯誤。
