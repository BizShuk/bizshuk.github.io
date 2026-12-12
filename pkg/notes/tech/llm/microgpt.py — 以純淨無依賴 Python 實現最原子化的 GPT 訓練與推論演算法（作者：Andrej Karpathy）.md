# microgpt.py — 以純淨無依賴 Python 實現最原子化的 GPT 訓練與推論演算法（作者：Andrej Karpathy）

## Brief and link

- **完整連結**：https://gist.github.com/karpathy/8627fe009c40f57531cb18360106ce95
- **內容簡介**：這是 Andrej Karpathy 撰寫的極簡教學專案 `microgpt.py`，僅用約 200 行純 Python 標準函式庫（`os`、`math`、`random`），完全不依賴 PyTorch、NumPy 等任何外部套件，便從零實作出一套完整的 GPT 語言模型訓練與推論管線。作者在開頭註解寫道：「這是完整的演算法，其餘的一切都只是為了效率（Everything else is just efficiency）。」

## Keypoints

- **零外部依賴與資料集準備（Dataset & Tokenizer）**：
  - 僅使用 Python 內建模組，自動下載 `makemore` 專案中的英文人名資料集（`names.txt`）。
  - 建立字元級（Character-level）Tokenizer，將不重複字元映射為整數 Token ID，並加入特殊的序列起始／結束標記 `BOS`（Beginning of Sequence）。
- **純手工標量級自動微分引擎（Scalar Autograd Engine）**：
  - 定義 `Value` 類別（使用 `__slots__` 優化記憶體），支援加減乘除、次方、`log`、`exp`、`relu` 等基礎數學運算，並在每次前向傳播（Forward Pass）時動態建立計算圖（Computation Graph）與局部梯度（`_local_grads`）。
  - 透過 `backward()` 方法進行拓撲排序（Topological Sort）並套用連鎖律（Chain Rule），以遞迴反向傳播計算所有模型參數的梯度。
- **極簡版 GPT 模型架構（Transformer Architecture）**：
  - 預設超參數為 1 層 Transformer（`n_layer = 1`）、嵌入維度 `n_embd = 16`、上下文長度 `block_size = 16`、4 個注意力頭（`n_head = 4`）。
  - 整體架構沿襲 GPT-2 設計並融入現代簡化改良：使用 `RMSNorm` 取代 `LayerNorm`、移除線性層的 Bias 項、以 `ReLU` 取代 `GeLU`，並完整實作包含 KV 快取（`keys`, `values`）的多頭自注意力機制（Multi-Head Self-Attention）與前饋神經網路（MLP Block）。
- **完整訓練迴圈與 Adam 優化器（Training Loop & Adam Optimizer）**：
  - 手寫實作帶有偏差修正（Bias Correction `m_hat`、`v_hat`）與線性學習率衰減（Linear Learning Rate Decay）的 Adam 優化器。
  - 執行 1,000 步（`num_steps = 1000`）自回歸（Autoregressive）訓練，逐 Token 計算 Softmax 交叉熵損失（Cross-Entropy Loss）並更新所有權重參數。
- **自回歸推論與溫度採樣（Autoregressive Inference & Temperature Sampling）**：
  - 訓練完成後以 `BOS` 作為起始 Token 進行 20 次取樣生成（`temperature = 0.5`），透過調整 Logits 溫度控制生成結果的隨機性與創造力，逐字生成全新的合成人名直到再次遇到 `BOS` 或達到最大長度。

## References

- [原始程式碼 Gist — karpathy/microgpt.py (GitHub Gist)](https://gist.github.com/karpathy/8627fe009c40f57531cb18360106ce95)
- [程式碼內引用之訓練資料集 — Andrej Karpathy makemore names.txt (GitHub)](https://raw.githubusercontent.com/karpathy/makemore/988aa59/names.txt)
- [相關基礎自動微分教學專案 — karpathy/micrograd (GitHub)](https://github.com/karpathy/micrograd)
- [相關字元級語言模型系列專案 — karpathy/makemore (GitHub)](https://github.com/karpathy/makemore)
