# OCRia-nano-1 (LiteParse)

來源: [llamaindex/OCRia-nano-1](https://huggingface.co/llamaindex/OCRia-nano-1) (`ocria-nano-1-license`, 8.1M params, ONNX) · [run-llama/liteparse](https://github.com/run-llama/liteparse) (測試版本 `liteparse==2.21.5`)

LlamaIndex 推出的超輕量本機 CPU 文件解析管線, 透過 **LiteParse** 的 Rust 核心與 ONNX Runtime 執行 7 個串聯模型 (`det.onnx`, `router.onnx`, `rec_latin/cjk/rtl/world.onnx`, `tablenet.onnx`). 不依賴 GPU 或雲端 API, 定位是快速抽出文字與表格結構的純 OCR 引擎, `不是` 通用 Vision-Language Model (VLM).

## 介面與安裝

| 介面 | 安裝 / 啟用方式 | 說明 |
| --- | --- | --- |
| CLI (`lit`) | `lit models pull ocria-nano` 後執行 `lit parse <file>` | 首次下載模型與 ONNX Runtime (約 68 MB) |
| Python | `pip install liteparse` | `LiteParse(ocr_backend="ocria-nano", output_format="markdown").parse(path)` |
| Node.js / WASM | `@llamaindex/liteparse` / `@llamaindex/liteparse-wasm` | 支援 Node.js, Browser WASM 與 `@llamaindex/liteparse-rest` |
| Rust | `cargo install liteparse` | LiteParse 原生核心 (`ort` + PDFium) |

> `OCRia-nano-1` 僅透過 LiteParse / ONNX Runtime 執行, `不支援` Ollama, GGUF 或 `llama.cpp` (僅其 4B 兄弟模型 `OCRia-1` 支援), 亦無指令遵循或 tool call 能力.

## 實測評價 (2026-12-02)

以 `liteparse==2.21.5` (`ocria-nano@1.0.0`) 在 Apple Silicon CPU 上實測 6 張新加坡實際收據, 轉帳截圖與醫療單據 (`IMG_2022.JPG`, `IMG_2023.jpg`, `IMG_2053.jpg`, `IMG_2132.jpg`, `IMG_2133.jpg`, `IMG_2178.jpg`), 與原圖逐欄比對結果如下:

### 優點

- **推論極快且輕量**: CPU 單張耗時 `0.20s-1.17s` (首張含載入 `1.17s`, 後續每張 `0.20s-0.39s`), 離線不連網.
- **英數與關鍵編號準確**: 乾淨截圖 (`IMG_2022.JPG`) 幾乎 100% 準確; 紙本單據上的日期 (`02-04-2026`, `27-04-2026`), 金額 (`144.95`, `98.10`, `$7.20`), 發票/MC 編號 (`IN74546`, `MC-TL-011211`) 與 NRIC/UEN 皆能正確抽出.
- **表格結構還原佳**: `LayoutNet` 能將多欄收據明細與小計區塊轉成結構化 HTML `<table>` 或 Markdown 表格.

### 缺點與限制

- **中文 (CJK) 辨識幾乎不可用**: 實測所有中文皆漏失或誤認 (`劉騰元` -> `B7` / `B7C` / `E`, `長城中醫` 與 `左膝內側痛。` 完全遺失, `诊费` -> `i`, `左侧落枕3天` -> `7 03F`).
- **浮水印干擾嚴重**: 診所收據上的淡色重複浮水印 (`MY FAMILY CLINIC`) 會被當成正文輸出數十行亂碼 (`MY EAMILY CLINIC`), 甚至與緊鄰日期黏合 (`27-04-2026` -> `27-04-2026111`).
- **缺乏頁面裁切與背景過濾**: 拍照時入鏡的桌面月曆數字 (`Fri Sat 6 13...`) 會直接混入表格欄位, 污染 Markdown 結構.

## 適用評估

| 情境 | 建議 | 原因 |
| --- | --- | --- |
| 純英文/數字乾淨截圖或掃描 PDF | **推薦** | CPU 毫秒級完成, 免 API 成本, 表格結構完整 |
| 中英夾雜收據, 診斷書或中文姓名 | **不建議** | CJK recognizer 實測準確率接近 0%, 關鍵中文欄位會靜默遺失 |
| 帶底紋浮水印或未裁切拍照收據 | **不建議** | 無法區分前景正文與背景雜訊, 需額外做前景裁切或去浮水印 |
| `ocr_agent` 歸檔任務 | **不適用** | 無法處理中文收據且不支援 `mv` tool call; 若要導入只能當純英文 OCR 前處理 |
