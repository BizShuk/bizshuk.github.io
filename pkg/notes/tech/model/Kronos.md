# Kronos

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/shiyu-coder/Kronos> |
| Type | `project` |
| Author / License | Yu Shi 等 (`shiyu-coder`, AAAI 2026 / arXiv:2508.02739) / `MIT` |
| Stats | 49,073 stars, 8,204 forks, 303 open issues, no releases, last push `2026-04-13` (2026-12-14 via GitHub API) |
| Noted | 2026-12-14 |
| Brief | 專為金融市場 K 線 (OHLCV) 序列預訓練的開源 Decoder-only 基礎模型家族, 結合層級離散 Tokenizer 與自回歸 Transformer |

## 摘要 (Summary)

`shiyu-coder/Kronos` 是首個針對金融 K 線 (OHLCV + `amount`) 訓練的開源基礎模型家族 (`49k` stars, `MIT`, AAAI 2026), 涵蓋 `4.1M` (`mini`), `24.7M` (`small`), `102.3M` (`base`) 開源權重與閉源 `499.2M` (`large`). 最大優勢是把連續高噪聲的金融時序先用 `BSQuantizer` 壓縮成 `s1` / `s2` 雙層離散 Token, 再以原生支援 `predict_batch`, `CUDA`/`MPS`/`CPU` 與 CSV 微調 (`finetune_csv/`) 的極簡 Python API 推論; 最大限制是 `small`/`base` 上下文窗僅 `512` 根 K 線, 專案自 `2026-04-13` 後未再推進且 `499.2M` 大模型未開源, 回測範例亦僅為未做因子中性化與滑價建模的教學腳本. 適合`量化研究原型實驗, K 線形態機率路徑抽樣與時序特徵探索` (`建議觀望 / 僅作研究實驗`; 不可直接當成實盤 Alpha 訊號源).

## 它是什麼 (What is it)

有別於把金融價格硬塞進通用時間序列模型 (TSFM), Kronos 以兩階段框架處理超過 45 個全球交易所的 K 線資料:

| 元件 | 實作位置 | 核心機制 |
| --- | --- | --- |
| `KronosTokenizer` (`BSQuantizer`) | `model/kronos.py:13-114` | 以 Encoder/Decoder Transformer 結合 Binary Spherical Quantization, 將 `(open, high, low, close, volume, amount)` 量化為粗/細雙層離散 Token (`s1_bits` + `s2_bits`) |
| `Kronos` 自回歸主幹 | `model/kronos.py:180-276` | Decoder-only Transformer 加上 `TemporalEmbedding` (`minute/hour/weekday/day/month`), 透過 `DependencyAwareLayer` 條件解碼 `s1` 與 `s2` |
| `KronosPredictor` | `model/kronos.py:482-662` | 封裝 Z-score 正規化 (`clip=5`), 核採樣 (`T`, `top_k`, `top_p`, `sample_count`), 單序列 `predict` 與批次 `predict_batch` |
| 微調與展示層 | `finetune/`, `finetune_csv/`, `webui/app.py` | 提供 Qlib A 股回測流程, 免 Qlib 的純 CSV 兩階段微調 (`config_ali09988_candle-5min.yaml`) 與 Flask + Plotly WebUI |

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 模型架構與推論介面 | 雙層 Token + `sample_count` 路徑平均原生支援機率預測, `CUDA`/`MPS`/`CPU` 自動切換 | `small`/`base` `max_context` 僅 `512`; `predict_batch` 強制所有序列等長 | 架構清晰輕量, 本機 Apple Silicon 也能跑研究原型 |
| 模型家族開放與維護度 | `mini` (4.1M), `small` (24.7M), `base` (102.3M) 全開源於 HF 且 MIT 授權 | 最強的 `Kronos-large` (`499.2M`) 不開源; 倉庫自 `2026-04-13` 後無更新且累積 `303` open issues | 開源版本尺寸夠實驗, 但後續社群維護已明顯放緩 |
| 微調流程與研究嚴謹度 | 附帶純 CSV 兩階段微調範例 (`finetune_csv/`) 與固定種子回歸測試 (`tests/test_kronos_regression.py`) | Qlib 回測未含交易成本與風險中性化; `finetune/` 註釋由 AI 生成且官方提醒可能不準 | 切勿直接把 Demo 回測曲線誤認為實盤可賺錢策略 |
| 依賴體積與部署成本 | 核心 `requirements.txt` 僅 9 項常見套件 (`torch>=2.0.0`, `pandas`, `huggingface_hub`, `safetensors`) | 執行 `webui/app.py` 需額外安裝 `flask`, `flask-cors`, `plotly`, 並非完全零額外設定 | 核心推論依賴乾淨, 易嵌入現有 PyTorch 研究管線 |

### 模型架構與推論介面

- 證據: `model/kronos.py:484-507` 自動偵測 `cuda:0` / `mps` / `cpu`, 並在 `predict` (`model/kronos.py:544-547`) 進行序列內 Z-score 正規化與 `[-5, 5]` 截斷; `auto_regressive_inference` (`model/kronos.py:389-469`) 重複展開 `sample_count` 條路徑採樣後取均值; `predict_batch` (`model/kronos.py:643-646`) 檢查所有序列歷史長度與 `pred_len` 必須一致; `README.md:79-82` 明列 `Kronos-mini` 上下文 `2048` (`4.1M`), 而 `small`/`base`/`large` 皆為 `512`.
- 優勢: 介面與模型代碼全集中在 `model/kronos.py` (`662` 行), 沒有過度抽象, 且 `volume`/`amount` 缺失時會自動補零或推算, 容易快速驗證假設.
- 劣勢: `512` 根 K 線對高頻 1 分線或 5 分線僅覆蓋數天歷史; 此外只吃價量與時間戳, 無法直接融入新聞, 資金流或總經因子 (`推論`).
- 結論: 適合作為單純價量序列的基準模型, 不適合長週期多因子交易.

### 模型家族開放與維護度

- 證據: `README.md:77-82` 表格顯示 `Kronos-large` (`499.2M`) 標記為 `❌` 未開源; GitHub API (`2026-12-14`) 顯示雖累計 `49,073` stars 與 `8,204` forks, 但 `pushed_at` 停在 `2026-04-13`, 無任何 GitHub Releases, 且累計 `303` 筆 `open_issues`.
- 優勢: `mini` 到 `base` (`4.1M`-`102.3M`) 權重可從 Hugging Face `NeoQuasar/*` 直接下載 (`MIT`), 商用或學術研究無授權障礙.
- 劣勢: 過去 8 個月無新 commit 推送, 屬於論文發表後進入靜止維護期的典型學術開源專案.
- 結論: `核心代碼穩定可用, 但別期待官方持續修 Bug 或更新權重`.

### 微調流程與研究嚴謹度

- 證據: `tests/test_kronos_regression.py:17-34` 鎖定 Hugging Face 特定 revision SHA 與 `SEED=123` 驗證預測數值與 MSE (`未實測`執行 pytest); `finetune_csv/README.md:1-29` 提供以港股阿里 5 分線 (`HK_ali_09988_kline_5min_all.csv`) 為例的純 CSV 訓練管線; `README.md:221, 304-308` 明確宣告回測為簡化教學且 `finetune/` 內部分註釋由 `Gemini 2.5 Pro` 生成, 可能與程式實際邏輯有落差.
- 優勢: 提供不依賴 Qlib 的 `finetune_csv/` 兩階段訓練腳本, 且願意在文件誠實揭露回測局限與 AI 生成註釋風險.
- 劣勢: 以歷史固定視窗做 MSE 回歸與簡化 top-K 回測, 缺乏前視偏差 (look-ahead bias) 防護與手續費/滑價/衝擊成本建模.
- 結論: `當研究工具箱很實用, 但上線前必須重寫回測與風控層`.

### 依賴體積與部署成本

- 證據: `requirements.txt:1-10` 僅列出 `numpy`, `pandas`, `torch>=2.0.0`, `einops==0.8.1`, `huggingface_hub==0.33.1`, `matplotlib==3.9.3`, `pandas==2.2.2`, `tqdm==4.67.1`, `safetensors==0.6.2`; `webui/app.py:5-8` 另外引入 `plotly`, `flask`, `flask-cors`.
- 優勢: 無 C++ 自訂 CUDA kernel 編譯需求, 標準 PyTorch 環境即可執行, 且 `requirements.txt` 體積可控.
- 劣勢: `requirements.txt` 同時鎖死 `pandas==2.2.2` 且未包含 `webui/app.py` 所需的 Flask/Plotly 套件 (`webui` 需自行補裝).
- 結論: 嵌入既有 Python 量化環境阻力低.

## 細節 (Details)

- **安裝與載入**:

  ```sh
  pip install -r requirements.txt
  ```

- **最小推論範例**: 使用 `KronosTokenizer.from_pretrained("NeoQuasar/Kronos-Tokenizer-base")` 與 `Kronos.from_pretrained("NeoQuasar/Kronos-small")`, 經 `KronosPredictor(model, tokenizer, max_context=512)` 呼叫 `.predict(...)` 或 `.predict_batch(...)`.
- **與同庫既有筆記差異**: 相較 [ocria-nano-1](ocria-nano-1.md) (專門解析文件圖片與表格的 ONNX OCR 管線), `Kronos` 專注於金融 OHLCV 時間序列預測; 相較同屬量化領域的 [tick-stock-panel](../service/tick-stock-panel.md) (A 股策略回測與自架研究看板), `Kronos` 僅提供底層價格預測模型而非完整交易工作台.
- **本機現況**: 尚未在本機環境安裝或執行模型推論 (`未實測` Hugging Face 權重下載與 `pytest`).

## 相關參考 (References)

- [ocria-nano-1](ocria-nano-1.md) — 同在 `model/` 下的專用領域輕量模型實測評估
- [tick-stock-panel](../service/tick-stock-panel.md) — 同屬量化研究領域的 A 股自架回測與數據工作台
- [GitHub Repository: shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos)
- [Paper: arXiv:2508.02739](https://arxiv.org/abs/2508.02739)
