# Go 常用演算法與資料結構基礎操作指南 (Golang Basic Operations Tutorial)

本教學文件統整在 Go 1.22+ 環境下解演算法與資料結構題時最常見的核心操作語法與 Idiomatic 慣用法。包含 Slice、Map、String、自定義排序、優先隊列、位元運算與常見的陷阱避坑指南。

---

## 1. 術語解釋 (Terminology)

本文件使用之核心術語統一定義如下（對照 [`docs/terminology.md`](../terminology.md)）：

- `Slice Header`（切片標頭）：Go 切片在執行時的記憶體結構（指標 `Data`、長度 `Len`、容量 `Cap`）。切片傳遞為值傳遞（Value Passing），但指向相同的底層陣列。
- `Hash Map`（雜湊映射）：Go 原生關聯陣列類型 `map[K]V`，其鍵需滿足可比較（`comparable`）約束，讀取不存在鍵時返回零值（Zero Value）及存在指示布林值。
- `Priority Queue`（`PQ` / 優先隊列）：利用堆積（Heap）性質維持極值順序的抽象資料結構，Go 標準庫透過 `container/heap` 提供介面支援。
- `Custom Comparator`（自定義比較器）：定義兩元素順序關係的函數或介面，Go 1.21+ 透過 `slices.SortFunc` 或 `cmp.Ordered` 提供泛型排序支援。
- `Two-Pointer`（雙指標）：一種透過兩個索引同向（滑動視窗）或反向（相向指針）掃描線性序列以達到 $O(N)$ 時間複雜度的技巧。

---

## 2. 步驟 1 (Step 1)：切片 (Slice) 與動態陣列基本操作

切片是演算法中最常用的序列結構。熟練切片的建立、擴容、截取與反轉是刷題的基礎。

### 操作範例

```go
package main

import (
 "fmt"
 "slices"
)

func SliceOperations() {
 // 1. 初始化與預分配容量 (推薦 make 預留容量以避免多次重新配置)
 sequence := make([]int, 0, 10)
 sequence = append(sequence, 10, 20, 30)

 // 2. 存取與子切片 (Sub-slice: [low:high:max])
 subSlice := sequence[1:3] // [20, 30]

 // 3. 元素插入 (指定索引 index = 1 插入 15)
 index := 1
 sequence = slices.Insert(sequence, index, 15) // [10, 15, 20, 30]

 // 4. 元素刪除 (刪除 index = 2 的元素)
 sequence = slices.Delete(sequence, 2, 3) // [10, 15, 30]

 // 5. 反轉切片 (In-place)
 slices.Reverse(sequence) // [30, 15, 10]

 // 6. 二分搜尋 (要求 sequence 必須已遞增排序)
 slices.Sort(sequence) // [10, 15, 30]
 target := 15
 targetIndex, found := slices.BinarySearch(sequence, target)
 fmt.Printf("found: %v, index: %d\n", found, targetIndex)
}
```

### 預期結果

```text
found: true, index: 1
```

> [!TIP]
> 善用 Go 1.21+ 引入的標準庫 `slices` 套件（如 `slices.Sort`、`slices.Reverse`、`slices.BinarySearch`、`slices.Clone`），取代傳統手動迴圈撰寫，既高效且減少出錯率。

---

## 3. 步驟 2 (Step 2)：字串與字元處理 (Strings & Runes)

Go 的字串底層為不可變的 byte array (`[]byte`)，UTF-8 字符通常以 `rune` (即 `int32`) 表示。

### 操作範例

```go
package main

import (
	"fmt"
	"strings"
	"unicode"
)

func StringOperations() {
	rawString := "Hello, 世界! 123"

	// 1. 高效字串拼接 (使用 strings.Builder)
	var builder strings.Builder
	for i := 0; i < 3; i++ {
		builder.WriteString("go-")
	}
	joinedString := builder.String() // "go-go-go-"

	// 2. 轉為 []rune 進行按字元索引存取與反轉
	runes := []rune(rawString)
	// 判斷字元類型
	for _, character := range runes {
		if unicode.IsLetter(character) {
			// 字母處理
		} else if unicode.IsDigit(character) {
			// 數字處理
		}
	}

	// 3. 字母頻率計數 (ASCII 題目常見最佳化：陣列代替 map)
	text := "anagram"
	frequencyTable := [26]int{}
	for i := 0; i < len(text); i++ {
		frequencyTable[text[i]-'a']++
	}

	// 4. ASCII Code 轉換 (ASCII to Char & String)
	asciiCode := 65 // 代表 'A'
	charByte := byte(asciiCode)      // 轉 byte 字元 ('A')
	charRune := rune(asciiCode)      // 轉 rune 字元 ('A')
	strFromCode := string(asciiCode) // 單一碼轉字串 ("A")

	// 字母偏移量還原 (例如 0~25 轉回 'a'~'z')
	offset := 2
	offsetChar := string('a' + byte(offset)) // "c"

	// ASCII 切片批次轉字串
	asciiSlice := []byte{72, 101, 108, 108, 111}
	batchString := string(asciiSlice) // "Hello"

	fmt.Printf("joined: %s, 'a' freq: %d, ascii: %c (%s), offset: %s, batch: %s\n",
		joinedString, frequencyTable[0], charByte, strFromCode, offsetChar, batchString)
}
```

### 預期結果

```text
joined: go-go-go-, 'a' freq: 3, ascii: A (A), offset: c, batch: Hello
```

---

## 4. 步驟 3 (Step 3)：雜湊表與集合 (Map & Set Idiom)

Go 原生不提供 `Set` 類型，解題時一律使用 `map[T]struct{}` 模擬 Set，佔用最小記憶體開銷。

### 操作範例

```go
package main

import "fmt"

func MapAndSetOperations() {
	// 1. 一般 Hash Map (查表與 Comma-ok 慣用法)
	counts := make(map[string]int)
	counts["apple"] = 3

	if value, exists := counts["apple"]; exists {
		fmt.Printf("apple count: %d\n", value)
	}

	// 2. Set Idiom (使用空結構 struct{} 節省記憶體空間)
	visitedSet := make(map[int]struct{})

	// 加入元素
	nodeId := 42
	visitedSet[nodeId] = struct{}{}

	// 檢查存在
	if _, visited := visitedSet[nodeId]; visited {
		fmt.Println("node 42 is visited")
	}

	// 移除元素
	delete(visitedSet, nodeId)
}
```

### 預期結果

```text
apple count: 3
node 42 is visited
```

---

## 5. 步驟 4 (Step 4)：自定義排序 (Custom Sorting)

演算法中常見需要依據多個欄位排序（如先依區間起點由小到大、再依終點由大到小）。

### 操作範例

```go
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type Interval struct {
	Start int
	End   int
}

func SortingOperations() {
	intervals := []Interval{
		{Start: 1, End: 4},
		{Start: 2, End: 3},
		{Start: 1, End: 2},
	}

	// 使用 slices.SortFunc 進行多維度穩定自定義排序
	slices.SortFunc(intervals, func(first, second Interval) int {
		// 優先比較 Start (升序)
		if startComparison := cmp.Compare(first.Start, second.Start); startComparison != 0 {
			return startComparison
		}
		// 次要比較 End (降序)
		return cmp.Compare(second.End, first.End)
	})

	fmt.Printf("sorted: %+v\n", intervals)
}
```

### 預期結果

```text
sorted: [{Start:1 End:4} {Start:1 End:2} {Start:2 End:3}]
```

---

## 6. 步驟 5 (Step 5)：優先隊列與堆積 (Priority Queue & Heap)

在 `coding/` 專案中，本專案於 `pkg/data_structure/` 封裝了泛型優先隊列與堆積，解題可直接使用泛型版本，亦可使用標準庫 `container/heap`。

### 專案內泛型 MinHeap / PriorityQueue 範例

```go
package main

import (
	"fmt"
	ds "coding/pkg/data_structure"
)

func GenericHeapOperations() {
	// 使用 coding 專案內建泛型 MinHeap
	minHeap := ds.NewMinHeap[int]()
	minHeap.Push(30)
	minHeap.Push(10)
	minHeap.Push(20)

	for minHeap.Len() > 0 {
		element := minHeap.Pop()
		fmt.Printf("%d ", element)
	}
	fmt.Println()
}
```

### 原生 `container/heap` 範例

```go
package main

import (
	"container/heap"
	"fmt"
)

type IntMinHeap []int

func (h IntMinHeap) Len() int           { return len(h) }
func (h IntMinHeap) Less(i, j int) bool { return h[i] < h[j] }
func (h IntMinHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *IntMinHeap) Push(x any)        { *h = append(*h, x.(int)) }
func (h *IntMinHeap) Pop() any {
	old := *h
	n := len(old)
	x := old[n-1]
	*h = old[0 : n-1]
	return x
}

func StdHeapOperations() {
	h := &IntMinHeap{5, 2, 8}
	heap.Init(h)
	heap.Push(h, 1)
	for h.Len() > 0 {
		fmt.Printf("%d ", heap.Pop(h).(int))
	}
	fmt.Println()
}
```

### 預期結果

```text
10 20 30
1 2 5 8
```

---

## 7. 步驟 6 (Step 6)：位元操作 (Bitwise Operations) 與計數

位元運算常用於狀態壓縮 DP（State Compression）、二進位枚舉與奇偶檢驗。

### 操作範例

```go
package main

import (
	"fmt"
	"math/bits"
)

func BitwiseOperations() {
	bitmask := 0

	// 1. 設置第 k 位為 1 (Set bit)
	k := 3
	bitmask |= (1 << k) // 0b1000 = 8

	// 2. 檢查第 k 位是否為 1 (Check bit)
	isSet := (bitmask & (1 << k)) != 0

	// 3. 清除第 k 位為 0 (Clear bit)
	bitmask &= ^(1 << k)

	// 4. 反轉第 k 位 (Toggle bit)
	bitmask ^= (1 << k)

	// 5. 提取最低有效位 1 (Lowbit: x & (-x))
	value := 12 // 0b1100
	lowestBit := value & (-value) // 0b0100 = 4

	// 6. 使用 math/bits 高效內建指令 (OnesCount, LeadingZeros)
	populationCount := bits.OnesCount(uint(value)) // 計算二進位中 1 的個數 (2)

	fmt.Printf("isSet: %v, lowbit: %d, onesCount: %d\n", isSet, lowestBit, populationCount)
}
```

### 預期結果

```text
isSet: true, lowbit: 4, onesCount: 2
```

---

## 8. 常見錯誤與避坑指南 (Common Pitfalls)

1. **切片重新賦值遺失 (Re-slice & Append Pitfall)**：
    - 在函式內對傳入的 `slice` 進行 `append` 若導致重新配置底層陣列，呼叫端的 `slice` 指針並不會更新。若需在副程式修改長度，應傳入切片指標 `*[]T` 或返回更新後的切片。
2. **閉包與迴圈變數捕獲 (Loop Variable Capture)**：
    - Go 1.22 起迴圈變數已改為每輪迭代具有獨立變數作用域，不再需要手動宣告 `v := v`。
3. **Map 並發讀寫崩潰 (Concurrent Map Writes)**：
    - 原生 `map` 非執行緒安全（Thread-safe），演算法題若採用多 Goroutine 並行需使用 `sync.Mutex` 或 `sync.Map`。
4. **字串按 Byte 索引中文字元亂碼**：
    - 在函式內對傳入的 `slice` 進行 `append` 若導致重新配置底層陣列，呼叫端的 `slice` 指針並不會更新。若需在副程式修改長度，應傳入切片指標 `*[]T` 或返回更新後的切片。
5. **閉包與迴圈變數捕獲 (Loop Variable Capture)**：
    - Go 1.22 起迴圈變數已改為每輪迭代具有獨立變數作用域，不再需要手動宣告 `v := v`。
6. **Map 並發讀寫崩潰 (Concurrent Map Writes)**：
    - 原生 `map` 非執行緒安全（Thread-safe），演算法題若採用多 Goroutine 並行需使用 `sync.Mutex` 或 `sync.Map`。
7. **字串按 Byte 索引中文字元亂碼**：
    - 對包含 UTF-8 多字節字元的字串進行 `str[i]` 索引存取的是單個 Byte 而非完整字元，應先轉換為 `[]rune(str)`。
