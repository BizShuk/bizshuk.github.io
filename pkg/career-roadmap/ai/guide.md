# AI Engineer 深度技術, 架構與系統設計實戰指南

本指南為 [README.md](README.md) 的完整技術展開, 涵蓋 **LLM 推理與 GPU 排程、Hybrid RAG 與上下文工程、Multi-Provider Agent SDK 與 System 1/2 分流、自動化 Evals 與 AI 安全護欄**, 並附 **Go vs. Python** 核心實作範本、12 題跨職級系統設計與組織決策題庫, 以及對位 [Resume.md](../../resume/Resume.md) 的 6 題 Grill-Me 深挖題庫.

> 配合閱讀: [路線圖總覽與 JD 矩陣 (README.md)](README.md) · [互動式網頁版 (index.html)](index.html) · [621 題企業題庫 (docs/index.html)](docs/index.html)

---

## 目錄

1. [Inference, Serving & GPU 排程底層實戰](#1-inference-serving--gpu-排程底層實戰)
2. [RAG, Context Engineering 與語音/多模態架構](#2-rag-context-engineering-與語音多模態架構)
3. [Multi-Provider Agent SDK、System 1/2 分流與安全護欄](#3-multi-provider-agent-sdk-system-12-分流與安全護欄)
4. [Go vs. Python 生產級實作範本](#4-go-vs-python-生產級實作範本)
5. [跨職級 AI 系統設計與組織決策題庫 (Q1 – Q12, 含評分準則)](#5-跨職級-ai-系統設計與組織決策題庫-q1--q12-含評分準則)
6. [Resume 錨點「Grill-Me」自我深挖題庫 (G1 – G6)](#6-resume-錨點grill-me自我深挖題庫-g1--g6)

---

## 1. Inference, Serving & GPU 排程底層實戰

### 1.1 Prefill vs. Decode 兩階段瓶頸

| 階段 | 運算特性 | 核心瓶頸 | 關鍵指標 | 優化手段 |
| --- | --- | --- | --- | --- |
| **Prefill** (處理輸入 Prompt) | 所有 Input Token 平行矩陣乘法 | **Compute-bound** (Tensor Core FLOPS) | **TTFT** (Time to First Token) | Chunked Prefill (避免長 Prompt 卡住正在 Decode 的請求)、Prefix Caching (共用 System Prompt KV) |
| **Decode** (逐個 Token 生成) | 每步只算 1 個新 Token, 須讀取全歷史 KV-Cache | **Memory-Bandwidth-bound** (HBM 頻寬與容量) | **TPOT / ITL** (Time per Output Token) | Continuous Batching、PagedAttention (消除記憶體碎片)、Speculative Decoding、Quantization (`FP8`/`AWQ`) |

### 1.2 KV-Cache 記憶體估算與固定 GPU 池排程 (對位 TSMC MLOps)

- **KV-Cache 計算公式**:
  $$\text{KV Bytes per Token} = 2 \times n_{\text{layers}} \times n_{\text{kv\_heads}} \times d_{\text{head}} \times \text{bytes\_per\_elem}$$
  - 使用 GQA (Grouped-Query Attention) 可將 KV 體積大幅縮小 (`n_kv_heads << n_heads`).
- **固定預算下飽和排程 (TSMC `n` tasks -> `m` GPUs)**:
  - 當推理請求或離線批次任務佇列數 `n` 遠大於可用 GPU 卡數 `m` 時, 靜態批次會因「長尾任務 (Straggler)」導致其餘 GPU 空等閒置.
  - 解法: 採 **Work-Stealing / Immediate Admission Queue** — 每張 GPU 釋放槽位 (或單一推理任務完成) 的瞬間立即從優先佇列補入下一個就緒任務, 配合 VRAM 水位背壓 (防止 OOM 驅逐) 與 Preemption 降級保護高優線上流量.

### 1.3 自託管 Open-Weight vs. 商業 API TCO 邊界

- **低流量或波峰尖刺極高 (< 20-30% GPU 平均利用率)**: 買商業 API (按 Token 計費) 幾乎必勝, 因為無 GPU 閒置折舊與 On-call 維運成本.
- **高穩定基載流量 / 嚴格資料落地不出網 / 低延遲 SLA**: 自託管 `vLLM` / `SGLang` (Disaggregated Prefill/Decode + Prefix Cache + `FP8`), 在固定負載下單位百萬 Token 邊際成本顯著低於商業 API, 但必須計入多 AZ GPU 冗餘、模型滾動升級與 SRE 人力成本.

---

## 2. RAG, Context Engineering 與語音/多模態架構

### 2.1 Production Hybrid RAG 管線

1. **Ingestion & Chunking**:
   - 依文件結構 (Markdown/HTML 標題、程式碼 AST、表格邊界) 做語意切分而非死切固定字元; 每塊攜帶 `tenant_id`, `acl_groups`, `source_doc_id`, `updated_at` 供**檢索前權限過濾 (Pre-filtering)**, 嚴防跨租戶越權洩漏.
2. **雙路召回 + RRF + Rerank**:
   - **Dense Embedding** (語意相似) + **BM25 / Sparse** (專有名詞、錯誤碼、產品 SKU 精確匹配) 雙路並行召回 Top-50 -> **Reciprocal Rank Fusion (RRF)** 融合 -> 輕量 **Cross-Encoder Reranker** 精排取 Top-5~8 進 Context.
3. **指標切分 (Retrieval vs. Generation)**:
   - 永遠先測 Retrieval (`Recall@K`, `MRR`, `NDCG`), 再測 Generation (`Faithfulness / Groundedness`, `Answer Relevance`). 召回不到正確段落時, 再怎麼改寫 System Prompt 都是徒勞.

### 2.2 Voice & Real-Time Streaming Agent 架構 (對位雙語音原型經驗)

- **語音延遲預算 (`< 500-800 ms` 端到端體感門檻)**:
  - 串行鏈路: `VAD (語音端點偵測) -> Streaming ASR -> LLM First Token -> Streaming TTS -> WebRTC/WebSocket Audio Playback`.
  - 必須用 **Sentence-Boundary Chunking** 將 LLM 剛吐出的第一個完整短句立即送入 Streaming TTS (如 ElevenLabs / Cartesia), 不可等整段文字生成完才轉語音.
  - 支援 **Barge-in (打斷機制)**: 當 VAD 偵測到用戶在系統說話期間插話, 立即透過 Context Cancel 切斷當前 TTS 音訊流與未完成生成, 保持對話自然.

---

## 3. Multi-Provider Agent SDK、System 1/2 分流與安全護欄

### 3.1 統一 Multi-Provider Agent SDK 與 Gateway 設計

- **單一介面隔離多供應商差異**: 統一抽象 `Complete` / `Stream` / `ToolCall` 契約接管 Gemini, Claude, GPT, Grok, MiniMax, DeepSeek, Qwen 等模型, 在底層轉譯各家差異 (System Role 位置、Tool Schema 限制、Thinking/Reasoning 參數、Rate Limit Header).
- **韌性與成本治理**:
  - 每個 Provider 配獨立 **Circuit Breaker** 與 Token Bucket 限流; 遇 `429`/`529` 依 `Retry-After` 退避或安全降級至備援等價模型.
  - **Semantic / Prefix Cache**: 穩定系統提示與高重複問題命中快取, 同時為多租戶設定每日 Token / USD 硬上限防止失控迴圈帳單爆炸.

### 3.2 System 1 / System 2 混合分流架構

| 層級 | 適用任務 | 技術載體 | 成本與延遲 |
| --- | --- | --- | --- |
| **System 0 (確定性程式碼)** | 格式驗證、權限檢查、路由查表、數學計算 | Go / Python 規則引擎, Regex, JSON Schema | `< 1 ms`, `$0` |
| **System 1 (快思小模型/分類器)** | 意圖分類、安全/合規 Yes-No Guardrail、工單分派、評分 | 輕量微調分類器 / 小型模型 (如 Laya / Qwen-7B) | `10–80 ms`, 極低 |
| **System 2 (慢想大模型)** | 開放式複雜推理、多步驟 Tool Planning、長文綜合生成 | Frontier LLM (Claude / GPT / Gemini) | `1–15 s`, 高 |

### 3.3 自動化 Evals 與 AI 安全防線

1. **三層 Eval 金字塔**:
   - **確定性斷言 (CI 每次必跑)**: JSON Schema 合法、必含關鍵引用、禁止關鍵字、Tool 參數型別正確.
   - **LLM-as-a-Judge (校準一致性)**: 以領域專家標註的黃金子集計算 Judge 與人類一致率 (`Cohen's Kappa` / F1), 避免 Judge 偏愛長文 (Length Bias) 或偏袒同家族模型 (Self-Preference).
   - **線上 Shadow / Canary A/B**: 監測用戶再生率 (Regeneration Rate)、Thumb-down 率、Tool 失敗率與 TTFT P95.
2. **AI 安全四條紅線**:
   - **Prompt Injection 邊界**: 嚴格隔離 `System Instructions` 與不可信的外部文件/網頁/Tool 回傳 (`Untrusted Data`), 不讓模型直接依外部文件文字執行無授權寫入 Tool.
   - **Least Privilege Tool Execution**: 高風險 Tool (刪資料、轉帳、發外部信) 必須走服務端權限校驗 + 確定性參數檢查 + Human-in-the-Loop 二次確認.
   - **PII Redaction**: 請求送往外部 LLM API 前於閘道層脫敏 PII (`email`, `phone`, `PAN`, `token`), 回應後再局部還原, 守住資料合規底線.

---

## 4. Go vs. Python 生產級實作範本

### 4.1 Golang: Multi-Provider AI Gateway 統一介面 + Circuit Breaker Fallback

```go
package aisdk

import (
	"context"
	"errors"
	"time"
)

type Message struct {
	Role    string `json:"role"`
	Content string `json:"content"`
}

type CompletionReq struct {
	Model       string
	Messages    []Message
	MaxTokens   int
	Temperature float64
	Timeout     time.Duration
}

type CompletionResp struct {
	Provider     string
	Model        string
	Content      string
	InputTokens  int
	OutputTokens int
}

type Provider interface {
	Name() string
	Complete(ctx context.Context, req CompletionReq) (CompletionResp, error)
}

type Router struct {
	primary  Provider
	fallback Provider
	breaker  Breaker // 追蹤滑動視窗 5xx / 429 錯誤率
}

func (r *Router) CompleteWithFallback(ctx context.Context, req CompletionReq) (CompletionResp, error) {
	if req.Timeout <= 0 {
		req.Timeout = 15 * time.Second
	}
	if r.breaker.Allow(r.primary.Name()) {
		cctx, cancel := context.WithTimeout(ctx, req.Timeout)
		resp, err := r.primary.Complete(cctx, req)
		cancel()
		if err == nil {
			r.breaker.RecordSuccess(r.primary.Name())
			return resp, nil
		}
		r.breaker.RecordFailure(r.primary.Name())
		if errors.Is(err, context.Canceled) {
			return CompletionResp{}, err // 用戶主動取消 (如語音 Barge-in) 不應重試備援
		}
	}
	if r.fallback != nil && r.breaker.Allow(r.fallback.Name()) {
		cctx, cancel := context.WithTimeout(ctx, req.Timeout)
		defer cancel()
		return r.fallback.Complete(cctx, req)
	}
	return CompletionResp{}, errors.New("all AI providers unavailable")
}
```

### 4.2 Python: GPU Inference Pool 飽和排程器 (對位 TSMC MLOps)

```python
from __future__ import annotations
import heapq
import threading
from dataclasses import dataclass, field


@dataclass(order=True)
class InferenceJob:
    priority: int
    seq: int
    job_id: str = field(compare=False)
    est_kv_mb: int = field(compare=False)


class GpuPoolScheduler:
    """固定 m 張 GPU 預算下, n 個排隊推理任務採立即遞補 + VRAM 水位準入控制."""

    def __init__(self, gpu_free_mb: dict[int, int]) -> None:
        self._lock = threading.Lock()
        self._gpu_free_mb = dict(gpu_free_mb)
        self._queue: list[InferenceJob] = []
        self._seq = 0

    def submit(self, job_id: str, priority: int, est_kv_mb: int) -> list[tuple[str, int]]:
        with self._lock:
            self._seq += 1
            heapq.heappush(self._queue, InferenceJob(priority, self._seq, job_id, est_kv_mb))
            return self._admit_locked()

    def release(self, gpu_id: int, freed_mb: int) -> list[tuple[str, int]]:
        with self._lock:
            self._gpu_free_mb[gpu_id] += freed_mb
            return self._admit_locked()

    def _admit_locked(self) -> list[tuple[str, int]]:
        dispatched: list[tuple[str, int]] = []
        deferred: list[InferenceJob] = []
        while self._queue:
            job = heapq.heappop(self._queue)
            # Best-fit 挑選剩餘 VRAM 足夠且浪費最少的 GPU, 保持整個池飽和
            candidates = [(free, gid) for gid, free in self._gpu_free_mb.items() if free >= job.est_kv_mb]
            if not candidates:
                deferred.append(job)
                continue
            _, best_gid = min(candidates)
            self._gpu_free_mb[best_gid] -= job.est_kv_mb
            dispatched.append((job.job_id, best_gid))
        for j in deferred:
            heapq.heappush(self._queue, j)
        return dispatched
```

---

## 5. 跨職級 AI 系統設計與組織決策題庫 (Q1 – Q12, 含評分準則)

### Q1 [Junior] Structured Output 失敗、Streaming 逾時與 Token 預算控制
**問題**: 生產環境呼叫 LLM 要求回傳 JSON 卻偶發 Markdown 包裹或欄位型別錯誤, 且 SSE 串流偶爾卡死 60 秒. 怎麼工程化根治?
- **參考答案**: 啟用原生 Structured Outputs / JSON Schema 嚴格模式 + 後端反序列化驗證, 失敗僅允許帶入精確錯誤訊息有限重試 1-2 次; SSE 必須同時設 **TTFT Timeout (如 5s)** 與 **Total Stream Timeout**, 並以 Tokenizer 預先計算 Input + `max_tokens` 總預算截斷超長上下文.
- **評分準則**: **Strong Hire**: 區分 TTFT 與 Total Timeout, 用 Schema 強制約束而非事後 regex 硬切. **Red Flag**: 無限重試或完全不設 Token 上限.

### Q2 [Mid] Hybrid RAG 召回率低落與跨租戶權限隔離
**問題**: 企業知識庫問答常常找不到包含精確錯誤碼 `ERR_4092` 的文件, 且擔心 B 公司用戶問出 A 公司機密. 怎麼設計檢索管線?
- **參考答案**: 向量嵌入對精確 ID/錯誤碼弱, 須改用 **Dense Embedding + BM25 Hybrid Search** 搭配 RRF 融合與 Cross-Encoder Reranker. 權限隔離必須在向量/倒排檢索層執行 **Pre-filtering (`WHERE tenant_id = ? AND acl_group IN (...)`)**, 不可查出 Top-50 後才在應用層過濾 (Post-filtering 會造成該租戶可用文件被排擠歸零).
- **評分準則**: **Strong Hire**: 講明 Pre-filtering 權限與 Hybrid 召回原因. **Red Flag**: 只用純向量或 Post-filtering 權限.

### Q3 [Mid] Agent Tool Calling 失控迴圈與寫入操作安全性
**問題**: ReAct Agent 遇到工具連續報錯時不斷重試燒掉 $200 Token, 或被網頁內容誘導誤觸發 `delete_record` Tool. 如何防禦?
- **參考答案**: 設定硬性 `max_steps` (如 8 步) 與單次請求 Token 預算上限, 連續相同參數失敗直接終止迴圈並降級回應. 將 Tool 嚴格分級為 Read-Only vs Mutating; Mutating Tool 須通過服務端使用者權限校驗、確定性白名單參數驗證及 Human-in-the-Loop 確認, 隔離外部不可信資料中的指令文字.
- **評分準則**: **Strong Hire**: 同時解決預算上限與越權/Injection 寫入風險. **Red Flag**: 讓 LLM 自由決定迴圈次數或無權限校驗直通 DB.

### Q4 [Senior] KV-Cache 爆炸與 Prefill/Decode 干擾造成的尾延遲尖峰
**問題**: 自託管 `vLLM` 服務在同時出現幾個 32k 長文摘要請求時, 短問答請求的 TTFT 與 TPOT 全部飆升甚至 OOM. 怎麼系統性治理?
- **參考答案**: 長 Prompt 的 Prefill 屬於 Compute-bound, 會佔住整個 Batch 讓 Decode 請求餓死. 解法: (1) 啟用 **Chunked Prefill** 將長輸入切片與 Decode 交錯執行; (2) 啟用 **PagedAttention + Prefix Caching** 重用共用 System Prompt KV 消滅重複計算; (3) 高規模場景導入 **Prefill-Decode Disaggregation**, 分離算力型 Prefill 池與頻寬型 Decode 池, 並依估算 KV 容量做準入背壓.
- **評分準則**: **Strong Hire**: 精準剖析 Prefill Compute-bound vs Decode Memory-bandwidth-bound 衝突與 Chunked Prefill / Disaggregation 解法. **Red Flag**: 只會盲目加大 `max_num_seqs`.

### Q5 [Senior] 設計 Multi-Provider AI Gateway (OpenAI / Anthropic / Gemini / Self-hosted)
**問題**: 產品需要同時串接多家 LLM Provider, 並要求單一供應商發生 429/529 宕機時無感切換且能對多租戶精準計費限流. 如何架構?
- **參考答案**: 建置統一 AI Gateway (ACL 層轉換 Messages/Tools/Streaming 格式), 每個 Provider 配獨立 Circuit Breaker 與 Token Bucket; 注意 **Streaming 一旦已吐出首字給前端不可中途切換不同模型拼接**, 僅限首字前失敗執行 Fallback. 計費層從最終 Usage Chunk 記錄 `(tenant_id, model, input_tokens, output_tokens)` 並搭配 Redis 配額預扣與非同步帳務彙總.
- **評分準則**: **Strong Hire**: 點出 Streaming 中斷不可無感縫合他家模型, 以及精準的 Token 計費歸因. **Red Flag**: 吐到一半換模型接續輸出.

### Q6 [Senior] 建置可阻斷上線的自動化 LLM Eval 管線
**問題**: 團隊每次改一行 System Prompt 都靠「試問 3 題覺得不錯」就部署, 結果上線後別的場景大退化. 如何打造工程化 Eval 系統?
- **參考答案**: 建立分層黃金資料集 (涵蓋常見流、邊界對抗與歷史線上事故個案): (1) CI 跑確定性結構與必含工具呼叫檢查; (2) 用經過與人類專家校準 (算過 Kappa/Recall) 的 LLM-as-a-Judge 評分 Groundedness 與準確率 (採 Pairwise swap 防 Position Bias); (3) 設相對基準線的退化門檻 (Regression Gate) 阻斷不合格 PR.
- **評分準則**: **Strong Hire**: 解決 Judge 自身偏差校準與明確把事故案例沉澱進回歸集. **Red Flag**: 只用單一 LLM 隨意打 1-5 分或無確定性斷言.

### Q7 [Staff] System 1 / System 2 分流架構將 AI 推理成本壓降一個數量級
**問題**: 客服與風控分類全面呼叫高階大模型導致月帳單暴漲且延遲過高, 身為 Staff Engineer 如何重構架構?
- **參考答案**: 依任務難度做三層分流: 先以確定性規則與快取 (System 0) 處理 20-30% 固定流程; 再將高頻有界決策 (意圖路由、Policy Guardrail、情感/緊急度打分) 蒸餾或訓練為低延遲的輕量分類器/小模型 (System 1, `<50 ms`) 並設 **Confidence Calibration (信心度校準)**; 只有低信心度或開放式複雜生成才升級送進大模型 (System 2).
- **評分準則**: **Strong Hire**: 提出基於校準信心度的 Abstention / Escalation 門檻, 不只硬切規則. **Red Flag**: 把所有簡單分類全部交給大模型, 或無信心度兜底直接放行小模型錯誤.

### Q8 [Staff] 企業 AI 平台的 PII 合規、Data SDLC 與 Prompt Injection 防禦縱深
**問題**: 金融/醫療企業要求接入 LLM 輔助內部與客戶工作流, 但嚴禁客戶 PII 流出與模型越權讀取文件. 如何設計平台級防線?
- **參考答案**: 結合 **Data SDLC** 與護欄網關: 入口閘道執行 PII 識別與可逆假名化 (`email`/`phone`/`PAN` 替換為佔位符), 嚴禁模型端訓練留存 (Zero Data Retention 合約); 檢索強制租戶 ACL Pre-filtering; 外部內容進 Context 明確標記不可信區段; 執行層由確定性權限系統把關而非相信模型的自我約束.
- **評分準則**: **Strong Hire**: 權限與合規全部落在確定性平台層, 不依賴模型「乖乖聽話」. **Red Flag**: 在 System Prompt 寫「請不要洩漏機密」當作安全機制.

### Q9 [Staff] 設計低延遲即時語音 AI Agent (< 600 ms 端到端與打斷處理)
**問題**: 語音客服或家教 Agent 若延遲超過 1.5 秒體驗即崩潰, 且用戶常在系統講到一半時打斷. 架構上怎麼實現流暢對話?
- **參考答案**: 全鏈路串流化 (WebRTC/WebSocket + Streaming ASR + LLM Stream + Sentence-level Chunked Streaming TTS), 消除整段等待; 同時在音訊流加入本地/邊緣 **VAD (語音活動偵測)**, 一旦偵測用戶發聲立即發送 Cancel Signal 清空下游 TTS 播放佇列並截斷當前 Turn 上下文 (標記已被打斷位置), 確保模型狀態與用戶實際聽到的進度一致.
- **評分準則**: **Strong Hire**: 考慮句級切分送 TTS 與 Barge-in 後上下文狀態同步. **Red Flag**: 等 LLM 全部生成完才送 TTS, 或打斷後上下文仍以為整段都唸完了.

### Q10 [Principal] Build vs. Fine-Tune vs. RAG vs. Commercial API 技術賭注
**問題**: 業務希望模型「學會公司十年專業領域知識且說話像資深顧問」, 團隊有人主張馬上做全參數 Pre-training/SFT, 有人主張只做 RAG. 你如何拍板?
- **參考答案**: 依**問題本質**切分: 「記住動態事實與私有知識」永遠交給 **RAG** (更新只需幾秒, 成本低且可追溯引用來源); 「改變輸出格式、語氣風格、領域工具使用準確率或把 System 2 蒸餾成 System 1 小模型」才用 **Fine-Tuning (LoRA/SFT/DPO)**. 絕大多數應用公司應禁止從零 Pre-training, 保留 Model Portability 隨上游基礎模型每季迭代免費升級.
- **評分準則**: **Strong Hire**: 精準切分知識注入 (RAG) vs 行為/格式/蒸餾塑形 (Fine-tuning), 避免重資產鎖死舊基座模型. **Red Flag**: 用 Fine-tuning 灌靜態事實知識或盲目啟動 Pre-training.

### Q11 [Engineering Manager] 管理高不確定性 AI 研發團隊而不淪為 Demo 工廠
**問題**: AI 團隊常出現「PM 看見漂亮 Demo 就要下週上線, 但邊界案例失敗率高達 30%」的衝突. 身為 EM 如何建立交付節奏?
- **參考答案**: 將 AI 開發明確拆為兩階段門檻: **Phase 1 Timeboxed Spike (1-2 週)**: 驗證可行性並同時產出最低可測的 Golden Dataset 與失敗分類矩陣; **Phase 2 Productionization Gate**: 通過 Eval 準確率/安全紅線、P95 延遲與單次成本預算後才放行灰度發布 (Canary + Feature Flag + Human Fallback), 透明化讓 PM 參與定義「可接受品質門檻」而非各自憑感覺吵架.
- **評分準則**: **Strong Hire**: 用客觀 Eval 門檻與灰度機制把「技術品質」轉化為 PM 看得懂的風險契約. **Red Flag**: 屈服壓力把無監控 POC 直接推給全量用戶.

### Q12 [Director] 制定公司級 AI 單位經濟 (Token COGS) 與組織拓撲藍圖
**問題**: AI 功能上線後雖拉高使用率, 但大模型 API 費用吃掉 40% 毛利, 且 4 個產品線都在重複造自己的 RAG 與 Prompt 管線. 如何從組織與資本配置出手?
- **參考答案**: (1) **財務與算力治理**: 建立每個產品功能的 Token COGS / Gross Margin 儀表板, 推動 System 1/2 分流、Prefix Cache 與高基載場景切向自託管開源模型壓低毛利侵蝕; (2) **Team Topologies 重構**: 設單一精實的 **AI Platform Team** 提供自助式 Model Gateway、Eval Harness、RAG 元件與 PII Guardrail (Golden Path), 讓 4 條 Stream-aligned 產品隊專注業務場景與領域 Eval 資料集, 消滅重複造輪子.
- **評分準則**: **Strong Hire**: 連結 Token COGS 與產品毛利, 並明確 AI Platform Team 只做賦能自助平台不變審批瓶頸. **Red Flag**: 只會喊叫工程師省著用或各隊繼續各自採購 API.

---

## 6. Resume 錨點「Grill-Me」自我深挖題庫 (G1 – G6)

### G1. [MLOps GPU 排程] TSMC GPU 推理排程器在固定資源下的飽和調度
- **追問**: "你在 TSMC 做了一個把 `n` 個推理任務排到 `m` 個 GPU 的排程器. 當時為什麼不直接用現成 K8s 預設排程或靜態 Batch? 遇到長尾任務或 OOM 怎麼處理?"
- **強答結構**:
  - 背景是固定有限的 GPU 預算下要最大化吞吐與排空佇列: 靜態批次會被最慢的單一長尾任務拖住整組 GPU 閒置; 我們的設計是在任一 GPU 釋放槽位時立即準入下一個就緒任務, 並配合顯存水位檢查與任務拆解, 搭配 GitOps (Argo CD / Terraform) 確保環境可重現.
  - 誠實補充: 屬於 5 個月 MLOps 推理排程實戰, 不誇大為手寫 CUDA 核心.

### G2. [AI Agent SDK] 同時支援 8 家 AI 模型與 2 款語音 Agent 原型的抽象邊界
- **追問**: "你自建了一個支援 Gemini, Claude, GPT, Grok, MiniMax, DeepSeek, Qwen 與 ElevenLabs 的 Agent SDK. 各家 API 語意與 Tool Calling 差那麼多, 你怎麼抽象才不會變成最低公倍數?"
- **強答結構**:
  - 核心介面守住共同骨架: 統一 Message/Role、Tool Definition (JSON Schema)、Streaming Event (`TextDelta` / `ToolCallDelta` / `Usage` / `Done`) 與統一錯誤分類 (`RetryableRateLimit` vs `InvalidRequest` vs `Canceled`), 把 Provider 專屬調優參數留在可選 `ExtraOptions` 逃生門, 維持薄抽象.
  - 實戰驗證: 直接支撐了家教與客服兩款語音 Agent 原型、多款 iOS 工具與產品服務的快速切換驗證.

### G3. [語音 Agent] 雙語音原型 (Tutor / Customer Service) 的延遲與狀態一致性難點
- **追問**: "做語音 Agent 時, 真實對話最容易壞掉的地方是什麼? 你怎麼處理模型延遲與對話狀態?"
- **強答結構**:
  - 兩大核心難點: 第一是延遲 (必須串流化 ASR -> LLM 句級切分 -> Streaming TTS, 壓縮體感首字時間); 第二是打斷 (Barge-in) 與工具調用期間的狀態同步 — 透過 Context Cancel 立即止音, 並把實際已播放部分而非未說完的全文寫回對話歷史.

### G4. [工程品質移植] 傳統軟體的 `<30` 行函式與 `>90%` 測試覆蓋率, 如何用在充滿不確定性的 AI 系統?
- **追問**: "LLM 輸出本身是非確定性的, 你在 TSMC 要求 `>90%` 測試覆蓋率與嚴格 Code Review 的紀律怎麼搬到 AI 系統?"
- **強答結構**:
  - AI 系統裡只有約 20% 是模型生成本身, 其餘 80% (Gateway 路由、Tool Schema 驗證、權限 Pre-filtering、配額扣減、Retry/Circuit Breaker、Streaming 取消) 都是**100% 確定性軟體工程**, 完全適用單元/整合測試與 `>90%` 覆蓋率護欄; 而那 20% 的模型輸出則透過黃金資料集自動化 Evals 補齊確定性回歸門檻.

### G5. [高併發與 Data SDLC 遷移] ByteDance `~5M QPS` 與 Data SDLC 經驗對大型企業 AI 平台的價值
- **追問**: "我們在找 Staff AI Platform Engineer, 你過去大廠主要是錢包資料層, 這段經驗對企業 AI 平台有什麼不可替代的價值?"
- **強答結構**:
  - 企業從 AI POC 走向全公司生產上線時, 真正卡關的往往不是 Prompt 怎麼寫, 而是**多租戶限流與 Noisy Neighbor 隔離、高併發非同步任務與背壓、PII 合規與 Data SDLC 治理, 以及讓跨業務線自願採用共用平台的技術說服力** — 這正是我在 ByteDance 透過 6 階段跨區路線圖與 Change Healthcare 共用框架已反覆驗證的 Staff IC 核心能力.

### G6. [誠實邊界] 面試 AI 職缺時, 如何應對「是否做過大語言模型預訓練或大規模企業 RAG」追問?
- **追問**: "你有沒有從零訓練過 LLM, 或是維護過千萬文件級的企業級 RAG 與大型 Eval 平台?"
- **強答結構 (誠實不誇大)**:
  - 正面坦承邊界: 沒有從零預訓練千億參數模型 (Megatron/DeepSpeed 千卡叢集) 的經驗, 且企業級 AI 平台經驗主要來自我自建的多 Provider Agent SDK、語音原型與 TSMC GPU 推理排程器, 因此不捏造未掌握的企業級 RAG 指標數字.
  - 清楚展示強項落點: 在 AI Infra (GPU 排程、K8s/GitOps、高併發 Gateway、多模型 SDK 抽象、安全合規 Data SDLC 與 Go/Java/Python 多棧交付) 能立即貢獻 Senior / Staff 級生產工程戰力.
