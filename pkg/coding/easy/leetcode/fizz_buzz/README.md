---
platform: leetcode
level: easy
number: LC-412
time_complexity: easy O(N) -> hard O(N)
space_complexity: easy O(1) -> hard O(N)
---

# Fizz Buzz (Single-Flush Buffer Architecture)

LeetCode 412, easy, String / Buffer Formatting. <https://leetcode.com/problems/fizz-buzz/>. Business analogy: 批次帳務流水號與標記發票產生器 (Batch Invoice & Receipt Number Formatter) —— 在高吞吐日誌或列印任務中，避免對每條紀錄呼叫底層 I/O 系統調用，而是將百萬筆標籤與流水號彙總至記憶體緩衝區 (byte buffer / string buffer) 中，最後僅以一次 I/O 輸出。

## Problem

Given an integer `upperLimit`, return a string array `resultTokens` (1-indexed) where:

- `resultTokens[currentNumber - 1] == "FizzBuzz"` if `currentNumber` is divisible by 3 and 5.
- `resultTokens[currentNumber - 1] == "Fizz"` if `currentNumber` is divisible by 3.
- `resultTokens[currentNumber - 1] == "Buzz"` if `currentNumber` is divisible by 5.
- `resultTokens[currentNumber - 1] == currentNumber` (as a string) if none of the above conditions are true.

In high-concurrency and systems programming contexts, naive line-by-line printing (`fmt.Println` executed `N` times) incurs `N` system calls (`write(2)`). We extend this problem with a buffered formatter that accumulates the entire formatted sequence in memory using a byte buffer (`bytes.Buffer` / preallocated byte slice) and writes to the destination writer in exactly one single I/O write operation ("only print one time only").

```go
func FizzBuzz(upperLimit int) []string
func PrintFizzBuzzOnce(destinationWriter io.Writer, upperLimit int) (int, error)
func GenerateFizzBuzzByteBuffer(upperLimit int) []byte
```

Constraints:

- `1 <= upperLimit <= 10^5`
- Non-positive values (`upperLimit <= 0`) should safely produce empty outputs and 0 writes.

Example 1: `upperLimit = 3` -> `["1", "2", "Fizz"]`
Example 2: `upperLimit = 5` -> `["1", "2", "Fizz", "4", "Buzz"]`
Example 3: `upperLimit = 15` -> `["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"]`

```mermaid
flowchart TD
    subgraph NaiveApproach["Naive Approach: N I/O Syscalls"]
        Loop["Loop 1..N"] --> ModCheck{"Divisibility Check"}
        ModCheck --> SyscallWrite["fmt.Println() -> OS Syscall (N writes)"]
    end

    subgraph BufferedApproach["Buffered Single-Flush Architecture"]
        InputRange["Input: 1..upperLimit"] --> Evaluator["FizzBuzz Condition Evaluator"]
        Evaluator --> MemoryBuffer["FizzBuzzBuffer (bytes.Buffer in memory)"]
        MemoryBuffer --> SingleFlush["Single destinationWriter.Write() (1 write only)"]
        SingleFlush --> OutputSink["os.Stdout / io.Writer"]
    end
```

## 解題口訣

> **口訣:** 判斷順序由嚴到寬: 先判 15 (3 與 5 公倍數) 再判 3 與 5, 否則轉數字字串; 全程寫入記憶體 buffer 最後單次 Flush 省下 I/O 呼叫.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `FizzBuzzBuffer` (`bytes.Buffer`) | 記憶體內連續位元組緩衝區 (in-memory byte buffer) | 避免重複引發底層 `write` 系統調用，預先擴展容量後快速追加字串與數字 | 空間 `O(N)`，追加均攤 `O(1)`，刷新 `O(1)` 次 I/O |
| `[]string` | 題目要求之字串切片 | 標準 LeetCode 412 API 輸出形式 | 空間 `O(N)`，時間 `O(N)` |

## Solving Direction

- **條件判定順序**：先檢查是否同時能被 3 與 5 整除（即 15 的倍數），再檢查 3，接著檢查 5，最後回退至十進位字串轉換。
- **緩衝區累積 (Buffering)**：在迴圈中將每個結果格式化為位元組並附加換行符號 `\n`，全數寫入 `bytes.Buffer` 內部切片。
- **單次輸出保證 (Single-Flush Invariant)**：完成所有範圍迭代後，直接呼叫 `destinationWriter.Write(buffer.Bytes())`，達成一次性系統呼叫刷新，顯著降低 I/O 延遲。

## Sub-problems

1. 評估單一數值的標籤分類與格式化追加 -> `fizz_buzz_buffer.go` (`FizzBuzzBuffer.AppendNumber`, `FizzBuzzBuffer.PopulateRange`)，平均時間 `O(1)`。
2. 聚合記憶體緩衝區並單次寫入目標準備輸出 -> `fizz_buzz_buffer.go` (`FizzBuzzBuffer.FlushTo`)，單次 I/O 呼叫。
3. 產生相容於 LeetCode 412 介面之切片 -> `fizz_buzz.go` (`FizzBuzz`)，時間 `O(N)`，空間 `O(N)`。

## Composition

- `PrintFizzBuzzOnce` 初始化 `FizzBuzzBuffer`，預先估算容量 (`upperLimit * estimatedBytesPerLine`) 減少記憶體重配，遍歷填充後一次性寫入 `destinationWriter`。
- 單元測試中透過自定義 `countingWriter` 記錄 `Write()` 調用次數，強制驗證單次寫入之不變性。

## Edge Cases

- 非正數輸入：`upperLimit <= 0`，回傳空切片或寫入 0 位元組，不發動任何 I/O 寫入。
- 最小有效輸入：`upperLimit = 1`，僅輸出 `"1\n"`，單次寫入。
- 複合倍數邊界：`15`, `30`, `45` 等正確輸出 `"FizzBuzz"`。
