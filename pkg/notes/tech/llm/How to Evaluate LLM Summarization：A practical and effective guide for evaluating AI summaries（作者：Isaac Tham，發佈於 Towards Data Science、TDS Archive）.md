# How to Evaluate LLM Summarization: A practical and effective guide for evaluating AI summaries（作者：Isaac Tham，發佈於 Towards Data Science / TDS Archive）

## Brief and link

- **完整連結**：https://medium.com/data-science/how-to-evaluate-llm-summarization-18a040c3905d
- **內容簡介**：本文針對生成式摘要（Abstractive Summarization）難以客觀量化的痛點，提出一套結合開源評估框架 DeepEval、非 LLM 統計指標與 LLM-as-a-Judge（GEval）的可落地量化評估框架。作者以一篇約 2,500 字的科技政策長文與其 500 字摘要為實測案例，剖析原生 DeepEval `SummarizationMetric` 的三大缺陷並提出具體改良方案，涵蓋相關性（Relevance）、忠實度（Faithfulness）、精簡度（Conciseness）與連貫性（Coherence）四大維度。

## Keypoints

- **為何 LLM 摘要難以評估**：
  - **開放式輸出與主觀性**：不同於分類或實體抽取，摘要品質取決於流暢度、連貫性與情境相關性，難以直接套用單一標準答案。
  - **缺乏客製化黃金標準資料集（Gold-labelled Datasets）**：公開學術資料集無法貼合特定業務場景，而人工撰寫標準摘要成本極高。
  - **傳統與神經網路指標的侷限**：傳統重疊率指標（如 BLEU、ROUGE）僅適合抽取式摘要（Extractive），無法正確評估 LLM 的同義改寫（Paraphrasing）；而學術界訓練的專用評估模型（如 Seahorse、SummaC）體積龐大、部署門檻高。
- **好摘要的四大核心指標與 Precision / Recall 框架**：
  - 摘要品質可拆解為四個核心特質：**Relevant（相關性）**、**Concise（精簡度）**、**Coherent（連貫性）** 與 **Faithful（忠實度／無幻覺）**。
  - 作者將其轉化為機器學習常見的 **Precision（精確率）** 與 **Recall（召回率）** 問題：摘要中有多少事實獲得原文支持（對應忠實度，理想值需接近 100%），以及原文中有多少關鍵資訊被保留在摘要中（對應涵蓋率，需在固定摘要長度下最大化）。
- **DeepEval 原生 SummarizationMetric 的運作與三大缺陷改良**：
  - **運作原理**：屬於 Reference-free（無需人工標準摘要）指標，內部計算 Alignment（摘要陳述是否符合原文事實）與 Coverage（根據原文生成問題，測試僅靠摘要能否回答），最終取兩者最小值 `min(alignment, coverage)`。
  - **缺陷 1 — Yes/No 評估問題過於簡化且易誘發幻覺**：原生問題強制為誘導式的二元是非題（如 `"Does China employ..."`），模型容易靠猜測或幻覺回答 yes 而誤判高分。**改良方案**：改由 LLM 生成開放式複雜問題（complex questions）並標註 1–5 分重要性權重，再由 LLM 對比「原文答案」與「摘要答案」給予 0–5 分評級。
  - **缺陷 2 — 先從原文抽取 truths 再比對導致誤殺與不穩定**：原生流程會先限制數量抽取原文事實列表（`truths_extraction_limit`），導致部分原文細節遺漏，使摘要中的真實細節被誤判為幻覺，且每次抽取結果不具確定性。**改良方案**：取消中介的 truths 抽取步驟，直接將完整原文連同摘要主張（Claims）一次送入 LLM 進行事實驗證。
  - **缺陷 3 — 取 `min(alignment, coverage)` 掩蓋單項表現**：直接取最小值會隱藏模型究竟是「漏掉重點」還是「產生幻覺」，實務上應分開追蹤各項指標以利針對性優化。
- **精簡度（Conciseness）與連貫性（Coherence）的補充評估**：
  - **Conciseness Metrics（精簡度）**：採用低成本的非 LLM 統計指標（如壓縮率與實體密度 Entity Density），確保摘要在有限字數內具備高資訊密度、避免車軲轆話與重複論述。
  - **Coherence Metric（連貫性）**：利用 DeepEval 內建的 Chain-of-Thought 裁判工具 GEval 自訂評分標準，評估摘要的結構邏輯與閱讀流暢度，避免摘要淪為零散事實的堆砌。

## References

- [原文出處 — How to Evaluate LLM Summarization (Isaac Tham / Towards Data Science)](https://medium.com/data-science/how-to-evaluate-llm-summarization-18a040c3905d)
- [評估框架官方文件 — DeepEval Summarization Metric (Confident AI)](https://docs.confident-ai.com/docs/metrics-summarization)
- [評估框架自訂指標文件 — DeepEval G-Eval Metric (Confident AI)](https://docs.confident-ai.com/docs/metrics-llm-evals)
- [延伸閱讀（文中引用之摘要評估方法論）— Evaluating Summaries (Eugene Yan)](https://eugeneyan.com/writing/abstractive-summarization/)
- [學術參考模型（文中提及之神經摘要評估器）— SEAHORSE: A Multilingual, Multifaceted Dataset for Summarization Evaluation (Google Research)](https://arxiv.org/abs/2305.13194)
- [學術參考模型（文中提及之事實一致性評估器）— SummaC: Re-Visiting NLI-based Models for Inconsistency Detection in Summarization](https://arxiv.org/abs/2111.09525)
