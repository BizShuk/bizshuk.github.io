# 2026-09-17 HackerRank 題庫初始化與架構設計

## 決策與設計 (Decisions & Design)
- 依難度分層建立 `hackrank/intermediate` 與 `hackrank/advanced`。
- 每題包含規格說明 (`.md`)、核心演算法實作 (`.go`) 與驗證測試 (`_test.go`)。
- 採用標準庫純 Go 實作（包含 `container/heap`、Dinic 演算法、Binary Lifting 與 Bitmask DP）。
