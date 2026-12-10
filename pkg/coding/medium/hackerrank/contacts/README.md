---
platform: hackerrank
level: medium
time_complexity: easy O(N x N x L) -> hard O(N x L)
space_complexity: easy O(N x L) -> hard O(N x L)
---

# Contacts (Trie Prefix Frequency & Dynamic Count)

## 1. 題目背景與 HackerRank 來源

- **HackerRank 類別**：Data Structures / Trie (Prefix Tree) / String Search
- **難度分級**：Medium / Intermediate
- **業務場景**：通訊錄即時聯想輸入 (Autocomplete / Typeahead)、搜尋引擎熱門關鍵字前綴提示、程式碼編輯器符號補全 (IntelliSense)。

---

## 2. 題目完整描述 (Problem Statement)

我們要實作一個高效能的聯絡人應用程式，系統必須支援按時間序列逐步執行的兩種操作指令：

1. `add name`：在通訊錄中新增一位聯絡人。給定小寫英文字串 `name`。
2. `find partial`：查詢目前通訊錄中，以字串 `partial` 作為**前綴 (Prefix)** 的聯絡人姓名數量。

請依序回傳所有 `find` 查詢操作對應的計數結果。

---

## 解題口訣

> **口訣:** Trie 每個節點直接存通過字數 `count`; 新增沿路加一, 查詢走到前綴尾端即 O(L) 取值.

---

## 3. 函式簽名與參數規格 (Function Signature & Parameters)

```go
func Contacts(queries [][]string) []int
```

- **輸入參數**：
    - `queries` (`[][]string`)：操作指令清單，每項為長度為 2 的字串切片 `[operation, argument]`。
        - `operation` 為 `"add"` 或 `"find"`。
        - `argument` 為對應的 `name` 或 `partial` 字串。
- **回傳值**：
    - `[]int`：所有 `"find"` 操作的查詢結果列表。

---

## 4. 範例演示與圖解 (Example Walkthrough)

### 範例輸入

```
queries = [
  ["add", "hack"],
  ["add", "hackerrank"],
  ["find", "hac"],
  ["find", "hak"]
]
```

### Trie 結構演進

1. 執行 `add hack`：
    - 沿途節點：`h(1) -> a(1) -> c(1) -> k(1)`
2. 執行 `add hackerrank`：
    - 沿途節點：`h(2) -> a(2) -> c(2) -> k(2) -> e(1) -> r(1) -> r(1) -> a(1) -> n(1) -> k(1)`
3. 執行 `find hac`：
    - 走訪路徑：`h -> a -> c`
    - 到達節點 `c`，其記錄的通過次數為 `count = 2`。直接回傳 `2`。
4. 執行 `find hak`：
    - 走訪路徑：`h -> a -> k`
    - 節點 `a` 之下不存在字元 `k` 的子節點。中斷搜尋，回傳 `0`。

### 結構樹示意圖

```mermaid
graph TD
    Root["Root"]
    H["h<br/>(count = 2)"]
    A["a<br/>(count = 2)"]
    C["c<br/>(count = 2)"]
    K["k<br/>(count = 2)"]
    E["e<br/>(count = 1)"]
    Rest["... (rrank)"]

    Root -->|'h'| H
    H -->|'a'| A
    A -->|'c'| C
    C -->|'k'| K
    K -->|'e'| E
    E --> Rest
```

---

## 5. 資料規模與極端邊界條件 (Constraints & Edge Cases)

| 參數                 | 數值範圍                       | 備註與考量                                             |
| -------------------- | ------------------------------ | ------------------------------------------------------ | --- | ------- | ------- | -------------------- |
| 總操作數 $n$         | $1 \le n \le 10^5$             | 查詢與新增次數均可達十萬次                             |
| 字串長度 $L$         | $1 \le                         | name                                                   | ,   | partial | \le 21$ | 字串短但查詢密度極高 |
| 字元集 $\Sigma$      | 僅包含英文字母小寫 `a-z`       | 固定大小 26，適合靜態陣列索引                          |
| 重複單詞插入         | 可能多次新增完全相同的名字     | 依題目定義，相同名字重複插入仍視為不同實例（累加計數） |
| 前綴長度等於單詞長度 | `partial` 與某 `name` 完全相同 | 仍屬合法前綴，需正確計入                               |

---

## 6. 為什麼單純字串清單與線性搜尋會 TLE？

- **Naive Approach (Slice Linear Scan)**：
    - 維護一個 `names []string` 切片，每次 `add` 耗費 $O(1)$ 追加。
    - 每次 `find` 時，遍歷整個切片，使用 `strings.HasPrefix(name, partial)` 檢查。
    - 最壞情況：有 $5 \times 10^4$ 次 `add` 與 $5 \times 10^4$ 次 `find`。
    - 總運算次數：$(5 \times 10^4) \times (5 \times 10^4) \times 21 \approx 5 \times 10^{10}$ 次操作，執行時間超過 15 秒，必死於 TLE。
- **優化：Trie 節點前綴計數 (Trie with Prefix Count)**：
    - 每個節點在字串通過時立即將 `count++`。
    - 查詢時無須在抵達前綴節點後走訪整棵子樹（Subtree Traversal 仍可能退化為 $O(N)$），直接讀取該節點的 `count` 即可在 $O(L)$ 時間完成！

---

## 7. 複雜度深入分析 (Complexity Analysis)

- **時間複雜度**：
    - `Add(name)`：$O(L)$，走訪 $L$ 個字元，每步常數時間 $O(1)$。
    - `Find(partial)`：$O(L)$，至多比對 $L$ 個字元即可取得結果。
    - 總時間複雜度：$O(\sum |queries|) \approx O(n \times L) \le 10^5 \times 21 \approx 2.1 \times 10^6$ 次運算，於 Go 語言可在 **15ms 內極速完成**。
- **空間複雜度**：
    - 最壞情況下無共享前綴，節點總數上限為 $n \times L$。
    - 每個節點佔用 $26 \times 8 \text{ bytes (指標)} + 8 \text{ bytes (count)} \approx 216 \text{ bytes}$。
    - 最大記憶體消耗約 $2 \times 10^6 \times 216 \approx 45 \text{ MB}$，完全在評測限制（512MB）內。

---

## 8. 面試常見陷阱與 Corner Cases

- ⚠️ **單詞結束標記 vs 前綴計數**：一般 Trie 題目常需要 `isEnd bool`，但在本題中，即便字串沒有在該節點結束，只要有任何單詞路過該節點，它就是合法前綴；因此維護 `count` 遠比 `isEnd` 關鍵。
- ⚠️ **陣列索引越界**：確保輸入字元僅有 `a-z`，索引公式 `char - 'a'` 範圍嚴格在 $[0, 25]$。

---

## 9. 相關演算法與題目關聯 (Related Problems)

- [Maximum XOR (Binary Trie & Bitwise Greedy Search)](../../../hard/hackerrank/maximum_xor/README.md)：探討基於 0-1 二元字典樹 (Binary Trie) 的數值位元貪婪搜尋，對比本題以 26 叉字元字典樹動態追蹤前綴覆蓋度。

