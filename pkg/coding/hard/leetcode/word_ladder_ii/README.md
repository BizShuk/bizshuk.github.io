---
platform: leetcode
number: 126
level: hard
time_complexity: easy O(N! x L) -> hard O(N x L^2 + |Paths| x L)
space_complexity: easy O(N x L) -> hard O(N x L)
---

# Word Ladder II (BFS + DFS 最短轉換序列全枚舉)

## 1. 題目背景與 LeetCode 來源

- **LeetCode 題號**：126. Word Ladder II
- **難度分級**：Hard
- **業務場景**：
  - **生物資訊學**：DNA/RNA 密碼子最小突變鏈條全路徑追蹤，尋找演化分支中的所有關鍵中間過渡態。
  - **狀態機合約審計**：在分散式狀態機或智慧合約升級中，枚舉由起始合法狀態變更至目標狀態的所有最短安全遷移步驟。

---

## 2. 題目完整描述 (Problem Statement)

給定兩個單字 `beginWord` 和 `endWord`，以及一個字典清單 `wordList`。
每次轉換只能改變一個字母，且轉換過程中的每一個中間單字都必須存在於 `wordList` 中（`beginWord` 本身不需要在 `wordList` 中）。

請找出所有從 `beginWord` 到 `endWord` 的**最短轉換序列 (Shortest Transformation Sequences)**。
若不存在任何可達轉換序列，則回傳空陣列。

```go
func FindLadders(beginWord, endWord string, wordList []string) [][]string
```

- **輸入參數**：
  - `beginWord` (`string`)：起始單字。
  - `endWord` (`string`)：目標單字。
  - `wordList` (`[]string`)：合法單字字典。
- **回傳值**：
  - `[][]string`：所有長度均為最短距離的轉換序列清單。

---

## 解題口訣

> **口訣:** 先用 BFS 逐層擴展並記錄前驅節點建出最短路徑 DAG, 再從 endWord 沿 DAG 反向 DFS 回溯枚舉所有最短序列.

---

## 3. 架構設計：為什麼是 BFS + DFS？

此題若單純使用 DFS 回溯，搜尋樹極為龐大（最壞情況 $O(N!)$），必然超時（TLE）；若單純使用 BFS 佇列儲存整條路徑，每一層佇列中會複製龐大的字串陣列，引發記憶體爆炸（MLE）。

### 最佳實踐：職責嚴格分離

1. **Phase 1 (BFS 廣度定界與前驅 DAG 建構)**：
   - 透過通配符索引（Wildcard Pattern Indexing，如 `h*t`）將單字相鄰圖建構複雜度降至 $O(N \cdot L^2)$。
   - 使用 BFS 計算出從 `beginWord` 至 `endWord` 的精確最短步數。
   - 記錄每個節點在最短路徑上的前驅節點集合：`predecessors[targetWord] -> []string`，過濾所有非最優分支與回頭路，構建出乾淨的有向無環圖（DAG）。
2. **Phase 2 (DFS 深度回溯)**：
   - 從 `endWord` 開始，沿著 `predecessors` DAG 嚴格向 `beginWord` 遞迴回溯。
   - 由於路徑上的每一條邊都已經由 BFS 驗證為最短路，DFS 不會遇到任何死路或無效長分支，直接以最簡潔的 Call Stack 產出全路徑。

```mermaid
graph TD
    subgraph BFS_Phase["Phase 1: BFS 建構最短前驅 DAG"]
        hit["hit (dist: 0)"] --> hot["hot (dist: 1)"]
        hot --> dot["dot (dist: 2)"]
        hot --> lot["lot (dist: 2)"]
        dot --> dog["dog (dist: 3)"]
        lot --> log["log (dist: 3)"]
        dog --> cog["cog (dist: 4)"]
        log --> cog
    end

    subgraph DFS_Phase["Phase 2: DFS 沿 DAG 反向回溯"]
        cog -.-> dog & log
        dog -.-> dot
        log -.-> lot
        dot & lot -.-> hot
        hot -.-> hit
    end
```

---

## 4. 複雜度分析 (Complexity Analysis)

- **時間複雜度**：
  - 字典圖索引建構：$O(N \cdot L^2)$，其中 $N$ 為字典單字數，$L$ 為單字長度。
  - BFS 分層與前驅圖生成：$O(N \cdot L^2)$，每個單字至多進出佇列一次。
  - DFS 回溯：$O(|\text{Paths}| \cdot L)$，僅走訪有效最短路徑，直接輸出結果。
  - 總時間複雜度：$O(N \cdot L^2 + |\text{Paths}| \cdot L)$。
- **空間複雜度**：$O(N \cdot L)$，用於存儲字典圖模式索引、距離陣列與前驅節點鄰接表。

---

## 5. 常見邊界與 Corner Cases

1. **目標單字不存在**：`endWord` 不在 `wordList` 內，直接返回空陣列。
2. **起點即終點**：`beginWord == endWord`，返回包含單一元素的路徑 `[[beginWord]]`。
3. **無連通路徑**：BFS 遍歷完畢仍無法抵達 `endWord`，安全返回空陣列。
4. **多個等長最短路徑**：同一個前驅節點會有多個合法的下一個單字（如 `dot` 與 `lot` 皆通向 `cog`），必須保證所有等長路徑皆被完整輸出且不遺漏。

---

## 6. 相關演算法與題目關聯 (Related Problems)

- [Edit Distance in a Word Ladder](../../general/edit_distance/README.md)：同樣使用通配符圖索引與 BFS 求最短轉換距離（單純求最小轉換步數 $O(V+E)$），可作為本題 Phase 1 單字相鄰圖與最短距離搜尋的基礎原型。

