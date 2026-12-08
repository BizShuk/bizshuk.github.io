# 2026-09-18 建立 solving-coding-questions skill

## 決策
- 解題流程固定為: README 先寫拆解 (資料結構表, 解題方向, 子問題, 組合方式, 邊界) -> 每個元件一檔 -> entry 只組合 -> table-driven test.
- 目錄改為 `<platform>/<level>/<question>/`, package 名為 slug 去底線 (`lrucache`).
- 預設 Go; 只有題目自然出現可替換的策略時才引入 interface / design pattern.

## 驗證方式
- RED: 無 skill 的 `claude -p` baseline 把三個型別塞進 module 根層一個檔案, 沒有 README, 拆解只出現在回覆裡.
- GREEN: LeetCode 146 (design class) 與 HackerRank Journey to the Moon (函式題) 兩種題型都產出符合契約的目錄, 測試通過.

## 待辦
- 既有 `hackrank/` 10 題仍是扁平三檔佈局, 記在 README.todo.
