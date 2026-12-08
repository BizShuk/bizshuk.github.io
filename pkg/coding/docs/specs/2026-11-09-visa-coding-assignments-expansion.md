# 規格文件：Visa 評測題庫矩陣擴充 (Visa Coding Assignment Matrix Expansion)

- 日期：2026-11-09
- 狀態：Approved
- 目標：針對 **Visa** 公司的技術評測體系（涵蓋 CodeSignal OA、HackerRank OA 與 LeetCode 高頻面試題庫），擴充 2 題 Medium 與 2 題 Hard 等級的程式題解與架構分析，補全交易限流、BIN 前綴路由、跨境中繼清算與動態信用調度四大核心領域場景。

---

## 1. 架構全景與題型矩陣 (Architecture Overview & Matrix)

```mermaid
flowchart TD
    subgraph VisaExisting["既有題庫 (Existing Assignments)"]
        EX_M["Medium: matrix_growing_colors<br/>Multi-Source Grid Expansion + Collision"]
        EX_H["Hard: package_processing_centers<br/>Cyclic Queue Routing + Saturation Reset"]
    end

    subgraph VisaExpansion["本次擴充題庫 (New Expansions)"]
        subgraph Medium["Level: Medium (coding/medium/visa/)"]
            M1["1. alternating_parity_operations<br/>交易串流限流與奇偶負載均衡<br/>O(N log M) / O(1)"]
            M2["2. longest_common_prefix_lookup<br/>BIN 路由與卡號前綴清算比對 (LC 3043)<br/>O((M+N) log₁₀ V) / O(M)"]
        end

        subgraph Hard["Level: Hard (coding/hard/visa/)"]
            H1["3. cross_border_refueling_relay<br/>跨境支付中繼儲備補充最佳化 (LC 871)<br/>O(N log N) / O(N)"]
            H2["4. maximal_score_k_operations<br/>動態信用額度提取與階梯衰減 (LC 2530)<br/>O(K log N + N) / O(N)"]
        end
    end

    VisaExisting --> VisaExpansion
```

---

## 2. 題目詳細規格與模組拆解 (Question Specifications)

### 2.1 Medium 題目

#### 1. Alternating Parity Operations (交易串流限流與奇偶負載均衡)
- **目錄**：`coding/medium/visa/alternating_parity_operations/`
- **Frontmatter**：
  ```yaml
  ---
  platform: general
  level: medium
  company: visa
  time_complexity: easy O(N x log M) -> hard O(N x log M)
  space_complexity: O(1)
  ---
  ```
- **核心概念**：
  給定一個整數陣列 `arr`，每次操作可將某元素以整數除以 2（`x = floor(x/2)`），每次除法計為 1 次操作。求使陣列相鄰元素奇偶性完全交錯（無相鄰兩數同為偶數或同為奇數）的最小操作次數。
  演算法分別評估兩種目標交錯樣板：
  - Template 0: 偶數開頭 `[0, 1, 0, 1, ...]`
  - Template 1: 奇數開頭 `[1, 0, 1, 0, ...]`
  若某數字為 0 且目標奇數時，因 0 除以 2 永遠為 0（無法變為奇數），該樣板標記為不可行。取兩樣板中最小操作總數。
- **元件規劃**：
  - `parity_transformer.go`：單一元素降頻運算模擬（`CountDivisionsToParity(val int, targetParity int) (int, bool)`）。
  - `alternating_parity.go`：核心進入點（`CalculateMinParityOperations(arr []int) int`）。
  - `alternating_parity_test.go`：Table-Driven 單元測試。
  - `example.go`、`main.go`：整合示例與 CLI 展示。

#### 2. Longest Common Prefix Lookup (BIN 路由與卡號前綴清算比對)
- **目錄**：`coding/medium/visa/longest_common_prefix_lookup/`
- **Frontmatter**：
  ```yaml
  ---
  platform: leetcode
  level: medium
  company: visa
  number: LC-3043
  time_complexity: easy O(M x N x log V) -> hard O((M + N) x log₁₀ V)
  space_complexity: O(M x log₁₀ V)
  ---
  ```
- **核心概念**：
  給定兩組正整數陣列 `arr1` 與 `arr2`，尋找任何來自 `arr1` 的數字與來自 `arr2` 的數字之間，所能形成的最長十進制數字前綴長度。
  使用十進位前綴樹（Digit Trie，每節點 10 個分支 `0-9`）或前綴集合（Prefix Set），先將 `arr1` 的所有數字逐位插入前綴結構，再以 `arr2` 的每個數字自最高位向下比對，維護最大連續匹配深度。
- **元件規劃**：
  - `digit_trie.go`：專屬十進制數字前綴樹節點結構與操作（`NewDigitTrie()`, `InsertNumber(num int)`, `LongestPrefix(num int) int`）。
  - `longest_common_prefix_lookup.go`：核心進入點（`FindLongestCommonPrefix(arr1 []int, arr2 []int) int`）。
  - `longest_common_prefix_lookup_test.go`：Table-Driven 單元測試。
  - `example.go`、`main.go`：整合示例與 CLI 展示。

---

### 2.2 Hard 題目

#### 3. Cross-Border Refueling Relay (跨境支付中繼儲備補充最佳化)
- **目錄**：`coding/hard/visa/cross_border_refueling_relay/`
- **Frontmatter**：
  ```yaml
  ---
  platform: leetcode
  level: hard
  company: visa
  number: LC-871
  time_complexity: easy O(N x N) -> hard O(N log N)
  space_complexity: O(N)
  ---
  ```
- **核心概念**：
  交易從節點 0 出發，目標距離為 `target`，初始具備儲備流動性 `startFuel`。路徑上存在一系列中繼清算站 `relays[i] = [position, reserve]`。每前進 1 單位距離消耗 1 單位流動性。
  當前進途中流動性不足以抵達下一個中繼點或終點時，貪婪地從先前已經路過但尚未提取的中繼站中，選取儲備量最大的節點進行補充（Max-Heap）。若隊列已空仍無法抵達目標，返回 `-1`。
- **元件規劃**：
  - `relay_heap.go`：封裝 `pkg/data_structure/max_heap.go` 或自訂最大堆積管理可用流動性儲備。
  - `cross_border_refueling_relay.go`：進入點（`MinRefuelingRelays(target int, startFuel int, stations [][]int) int`）。
  - `cross_border_refueling_relay_test.go`：Table-Driven 單元測試（含不可抵達、無須停靠、全停靠等邊界案例）。
  - `example.go`、`main.go`：整合示例與 CLI 展示。

#### 4. Maximal Score After K Operations (動態信用額度提取與階梯衰減)
- **目錄**：`coding/hard/visa/maximal_score_k_operations/`
- **Frontmatter**：
  ```yaml
  ---
  platform: leetcode
  level: hard
  company: visa
  number: LC-2530
  time_complexity: easy O(K x N) -> hard O(K log N + N)
  space_complexity: O(N)
  ---
  ```
- **核心概念**：
  給定整數陣列 `nums` 與整數 `k`，初始評分（信用提領額度）為 0。每次操作：
  1. 選取當前數組中最大元素 `x`
  2. 將 `x` 累加至總評分
  3. 將該位置元素替換為 $\lceil x / 3 \rceil = \lfloor (x + 2) / 3 \rfloor$
  執行 $k$ 次操作，求最大總評分。
  使用最大堆積（Max-Heap）維護資產池，每次抽取頂部元素更新並重新插入堆積，時間複雜度為 $O(N + K \log N)$。
- **元件規劃**：
  - `credit_pool.go`：封裝基於 `pkg/data_structure/max_heap.go` 的動態信用池管理。
  - `maximal_score_k_operations.go`：進入點（`MaxScoreKOperations(nums []int, k int) int64`）。
  - `maximal_score_k_operations_test.go`：Table-Driven 單元測試。
  - `example.go`、`main.go`：整合示例與 CLI 展示。

---

## 3. 全局約束與程式碼標準 (Global Constraints & Standards)

1. **結構規範**：
   - 每題目錄放置於 `coding/<level>/visa/<question>/`。
   - 每個題目目錄必須包含 6 個檔案：
     - `README.md`
     - 領域元件（如 `parity_transformer.go`、`digit_trie.go` 等）
     - 題目主函式進入點（`<question>.go`）
     - 單元測試（`<question>_test.go`）
     - 整合示例（`example.go`，含 `// Output:`）
     - 命令列執行點（`main.go`）
2. **目錄更新**：
   - 同步更新 `coding/README.md` 的模組組織樹狀圖與題目說明。
   - 確保所有測試皆可透過 `go test ./coding/...` 一次性通過。
3. **無向後相容包袱**：簡潔俐落實作，避免不必要的間接層或未使用的配置。
