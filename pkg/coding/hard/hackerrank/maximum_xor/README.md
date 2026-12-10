---
platform: hackerrank
level: hard
time_complexity: easy O(M x N) -> hard O((N + M) x B)
space_complexity: easy O(N) -> hard O(N x B)
---

# Maximum XOR (Binary Trie & Bitwise Greedy Search)

## 1. 題目背景與 HackerRank 來源

- **HackerRank 類別**：Data Structures / Trie / Bit Manipulation
- **難度分級**：Medium-Hard / Advanced
- **業務場景**：密碼學金鑰相異度最大化、特徵二進位雜湊差值比對、最近鄰檢索 (Hamming Distance / Bitwise Distance Optimization)。

---

## 2. 題目完整描述 (Problem Statement)

給定一個長度為 $n$ 的非負整數陣列 $arr$，以及長度為 $m$ 的查詢陣列 $queries$。
對於陣列中的每個查詢值 $q \in queries$，請在陣列 $arr$ 中尋找一個元素 $x$，使得：
$$x \oplus q$$
的值達到最大（其中 $\oplus$ 代表按位異或運算 Bitwise XOR）。

同時，模組擴充支援計算陣列中任選兩元素之最大異或值：
$$\max_{0 \le i < j < n} (arr[i] \oplus arr[j])$$

---

## 解題口訣

> **口訣:** 把數字二進位從最高位到最低位塞進 Binary Trie, 查詢時每層貪婪走與當前位元相反的分支, 走不通才走同邊.

---

## 3. 函式簽名與參數規格 (Function Signature & Parameters)

```go
func MaximumXOR(arr []int, queries []int) []int
func MaxXORPair(arr []int) int
```

- **輸入參數**：
    - `arr` (`[]int`)：候選非負整數集合。
    - `queries` (`[]int`)：待查詢的整數清單。
- **回傳值**：
    - `MaximumXOR` 回傳每個查詢對應的最大異或值切片。
    - `MaxXORPair` 回傳整座陣列中任兩數的最大異或值。

---

## 4. 範例演示與圖解 (Example Walkthrough)

### 範例輸入

- 陣列：$arr = [3, 10, 5, 25, 2, 8]$
- 檢驗 $MaxXORPair$：
    - 數值二進位表示（考慮前 5 位）：
        - $3  = 00011_2$
        - $10 = 01010_2$
        - $5  = 00101_2$
        - $25 = 11001_2$
        - $2  = 00010_2$
        - $8  = 01000_2$
    - 配對 $5$ 與 $25$：
        - $5  \oplus 25 = 00101_2 \oplus 11001_2 = 11100_2 = 28$
    - 最大異或值為 **28**。

### 二元字典樹 (Binary Trie) 決策流程圖解

查詢 $q = 25$ ($11001_2$) 在 Trie 中的貪婪探索：

```mermaid
graph TD
    Root["Root"]
    Bit0["Branch 0<br/>(bit 4 = 0)"]
    Bit1["Branch 1<br/>(bit 4 = 1)"]
    Choice["Greedy Choice: 走向 0<br/>(與 25 的第 4 位相反，異或得 1)"]

    Root -->|bit 4 = 0| Bit0
    Root -->|bit 4 = 1| Bit1
    Bit0 --> Choice
```

- **貪婪原則**：若 $q$ 的第 $i$ 位為 $b$，最佳夥伴的第 $i$ 位應為 $1 - b$（因為 $b \oplus (1 - b) = 1$）。
- 優先走向與 $q$ 當前位元**相反**的子分支；若相反分支不存在，才被迫走向相同分支。

---

## 5. 資料規模與極端邊界條件 (Constraints & Edge Cases)

| 參數                 | 數值範圍           | 備註與考量                                                                        |
| -------------------- | ------------------ | --------------------------------------------------------------------------------- |
| 陣列大小 $n$         | $1 \le n \le 10^5$ | 需建構大小達 $O(n \times 31)$ 的樹狀結構                                          |
| 查詢次數 $m$         | $1 \le m \le 10^5$ | 單次查詢必須嚴格 $O(1)$ 或 $O(31)$                                                |
| 數值範圍 $arr[i], q$ | $0 \le x \le 10^9$ | $10^9 < 2^{30} \approx 1.07 \times 10^9$，故最多只需考慮 31 位（bit 30 到 bit 0） |
| 只有 1 個元素        | $len(arr) = 1$     | $MaxXORPair$ 應回傳 0；$MaximumXOR$ 回傳 $arr[0] \oplus q$                        |
| 陣列全為相同值       | $arr = [4, 4, 4]$  | 任意兩數異或皆為 0                                                                |

---

## 6. 為什麼暴力配對會超時？

- **Naive Nested Loop ($O(n \times m)$ 或 $O(n^2)$)**：
    - 對於每個查詢遍歷整個陣列，總時間為 $O(n \times m) \approx 10^5 \times 10^5 = 10^{10}$ 次運算，耗時約 10~20 秒，必然 TLE。
- **Binary Trie 優化**：
    - 將數值插入高度為 31 的二元樹中。
    - 單次查詢只從根節點向下走訪 31 步，與集合大小 $n$ 完全無關！
    - 總時間降為 $O((n + m) \times 31) \approx 6.2 \times 10^6$ 次操作，在 Go 中僅需 **10~20ms**。

---

## 7. 複雜度深入分析 (Complexity Analysis)

- **時間複雜度**：
    - 建樹時間：$O(n \times B)$，其中 $B = 31$。
    - 查詢時間：$O(m \times B)$。
    - 總時間複雜度：$O((n + m) \times B)$。
- **空間複雜度**：
    - 樹節點數至多 $n \times B$。
    - 每個節點包含兩個指標 `[2]*BinaryTrieNode`（16 bytes）。
    - 最大記憶體消耗約 $10^5 \times 31 \times 16 \text{ bytes} \approx 50 \text{ MB}$。

---

## 8. 面試常見陷阱與 Corner Cases

- ⚠️ **最高有效位元 (MSB) 估算不足**：若只考慮 30 位（bit 0~29），則當數值大於等於 $2^{29} \approx 5.36 \times 10^8$ 時最高位會被截斷導致計算錯誤。因為 $10^9 < 2^{30}$，必須至少從 bit 30 往下掃描至 bit 0。
- ⚠️ **位元運算優先級**：在 Go 語言中，位元運算子（如 `^`, `&`, `|`）與加減運算子的優先級容易混淆，撰寫 `(val >> i) & 1` 時必須加上括號。

---

## 9. 相關演算法與題目關聯 (Related Problems)

- [Contacts (Trie Prefix Frequency & Dynamic Count)](../../../medium/hackerrank/contacts/README.md)：探討 26 叉字元字典樹的前綴頻率動態維護，對比本題以二元字典樹 (Binary Trie / 0-1 Trie) 配合位元貪婪搜尋實現 $O(B)$ 範圍極值比對。

