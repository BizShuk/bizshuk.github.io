---
platform: hackerrank
level: medium
time_complexity: easy O(M x N) -> hard O(M + N)
space_complexity: easy O(N) -> hard O(N)
---

# Array Manipulation (Difference Array & Prefix Sum Optimization)

## 1. 題目背景與 HackerRank 來源

- **HackerRank 類別**：Arrays / Prefix Sum / Data Structures
- **難度分級**：Hard / Advanced
- **業務場景**：即時時序事件並發計數、伺服器頻寬預約區間峰值檢測、會議室或資源預訂最大重疊區間統計。

---

## 2. 題目完整描述 (Problem Statement)

給定一個長度為 $n$ 的整數陣列（索引用 1-indexed），初始狀態下陣列中所有索引位置的值皆為 0。
接著依序執行 $m$ 次區間累加操作。每次操作由三個參數組成：
$$[a, b, k]$$
代表將從索引 $a$ 到索引 $b$（包含邊界兩端）區間內的所有元素，皆加上正整數 $k$。

請在所有 $m$ 次操作全部完成後，找出並回傳**整座陣列中的最大數值**。

---

## 解題口訣

> **口訣:** 區間加值先標差分, 起點 `+k` 終點後 `-k`; 最後一遍前綴和掃描, 邊還原邊取最大值.

---

## 3. 函式簽名與參數規格 (Function Signature & Parameters)

```go
func ArrayManipulation(arrayLength int, queries [][]int) int64
```

- **輸入參數**：
    - `arrayLength` (`int`)：陣列大小 ($3 \le arrayLength \le 10^7$)。
    - `queries` (`[][]int`)：操作指令清單，長度為 $m$。每個元素為 `[startIndex, endIndex, addValue]`，代表在區間 $[startIndex, endIndex]$ 加上數值 $addValue$。
- **回傳值**：
    - `int64`：最終陣列內的最大元素值。數值最大可達 $m \times k \approx 2 \times 10^{14}$，回傳型別必須為 64 位元整數。

---

## 4. 範例演示與圖解 (Example Walkthrough)

### 範例輸入

- 陣列長度 $n = 5$
- 操作指令：
    ```
    [1, 2, 100]
    [2, 5, 100]
    [3, 4, 100]
    ```

### 差分陣列操作 (Difference Array Marks)

建立長度為 $n + 2$ 的 `diff` 陣列（初始為 0）：

1. 查詢 1: `[1, 2, 100]` $\implies diff[1] += 100, diff[3] -= 100$
2. 查詢 2: `[2, 5, 100]` $\implies diff[2] += 100, diff[6] -= 100$
3. 查詢 3: `[3, 4, 100]` $\implies diff[3] += 100, diff[5] -= 100$

### 差分狀態與前綴還原表

| 索引 $i$                 |    1    |    2    |      3       |    4    |    5    |  6   |
| :----------------------- | :-----: | :-----: | :----------: | :-----: | :-----: | :--: |
| **累加差分 $diff[i]$**   |  +100   |  +100   | 0 (-100+100) |    0    |  -100   | -100 |
| **前綴累積值 $currVal$** | **100** | **200** |   **200**    | **200** | **100** |  0   |

- 掃描過程中紀錄之最大值為 **200**。

---

## 5. 資料規模與極端邊界條件 (Constraints & Edge Cases)

| 參數         | 數值範圍                    | 備註與考量                                       |
| ------------ | --------------------------- | ------------------------------------------------ |
| 陣列長度 $n$ | $3 \le n \le 10^7$          | 一千萬長度的陣列，空間佔用需嚴格控制             |
| 操作次數 $m$ | $1 \le m \le 2 \times 10^5$ | 二十萬次區間操作                                 |
| 區間範圍     | $1 \le a \le b \le n$       | $b + 1$ 可能達到 $n + 1$，陣列邊界需預留安全空間 |
| 累加值 $k$   | $0 \le k \le 10^9$          | 需使用 `int64` 防止溢位                          |

---

## 6. 為什麼暴力法會致命超時？(Failure Analysis)

- **Naive Array Loop ($O(n \times m)$)**：
    - 每次操作直接使用 `for i := a; i <= b; i++ { arr[i] += k }`。
    - 最壞情況：每次操作區間長度皆為 $n = 10^7$，操作次數 $m = 2 \times 10^5$。
    - 總運算次數：$10^7 \times (2 \times 10^5) = 2 \times 10^{12}$ 次操作！
    - 現代 CPU 每秒約執行 $10^8 \sim 10^9$ 次基本運算，暴力法需耗時 **數千秒**，遠遠超過評測系統的 2 秒上限！
- **線段樹 (Segment Tree with Lazy Propagation)**：
    - 建樹時間 $O(n)$，單次區間更新與查詢 $O(\log n)$。
    - 總時間為 $O(n + m \log n) \approx 10^7 + 2 \times 10^5 \times 24 \approx 1.5 \times 10^7$，時間可行。
    - 但線段樹空間為 $4n$，若存儲 $4 \times 10^7$ 個 64-bit 整數將耗費超過 **320MB** 記憶體，且樹狀常數大，容易造成 GC 壓力。
- **最優解：離線差分前綴和 (Prefix Difference Array)**：
    - 利用所有查詢為**離線批次處理**的特性，僅需 $O(1)$ 標記差分，最後單次 $O(n)$ 線性前綴還原。

---

## 7. 複雜度與記憶體深入分析 (Complexity & Memory Layout)

- **時間複雜度**：$O(m + n)$
    - 處理 $m$ 個查詢：每筆僅做兩次陣列加減，$O(m)$。
    - 前綴和掃描：單次迴圈走訪 $1$ 到 $n$，$O(n)$。
    - 總時間：$2 \times 10^5 + 10^7 \approx 1.02 \times 10^7$ 次操作，在 Go 語言中僅耗時 **15~25ms**！
- **空間複雜度**：$O(n)$
    - 只需要一個長度為 $n + 2$ 的 `[]int64` 切片。
    - 記憶體用量：$(10^7 + 2) \times 8 \text{ bytes} \approx 80 \text{ MB}$，完全在典型 512MB 限制內。

---

## 8. 面試常見陷阱與 Corner Cases

- ⚠️ **陣列索引越界 ($b + 1$)**：當 $b = n$ 時，$b + 1 = n + 1$。若差分陣列長度只宣告為 $n + 1$，會直接引發 `runtime error: index out of range [n+1]`。切片容量必須至少為 $n + 2$。
- ⚠️ **全域最大值初始為 0**：因為元素只會加上正數 $k \ge 0$，若沒有任何操作，最大值為 0；但如果題目允許 $k < 0$，初始最大值應設為 $-\infty$。

