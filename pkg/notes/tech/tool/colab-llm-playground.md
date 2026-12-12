# colab-llm-playground

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/zeroLR/colab-llm-playground> |
| Type | `project` |
| Author / License | `zeroLR` / 未知 (repo 無 `LICENSE` 檔, GitHub API 回傳 `null`) |
| Stats | 19 stars, 6 forks, last push 2026-12-07, latest release 無 (404 / 無 release tag) (`2026-12-07` via GitHub API) |
| Noted | 2026-12-07 |
| Brief | 以官方 `google-colab-cli` 驅動遠端 Google Colab GPU 的腳本與工作流套件, 整合無 symlink Google Drive 模型快取, 多模態推論/Unsloth QLoRA 微調, 無頭 ADC 雲端指引, 以及 Antigravity 原生 Colab GPU Monitor MCP App 外掛 |

## 摘要 (Summary)

- 它是什麼: 一套圍繞 `google-colab-cli` 建立的 Colab GPU 實戰腳本庫與 Antigravity 監控外掛, 涵蓋 LLM 推論 (`Qwen3-8B`), Unsloth QLoRA 微調, SDXL 生圖, `Qwen3-TTS` 語音合成, `Whisper` 逐字稿與 `colab-monitor` MCP App.
- 最大優勢: 用 "先下載至 `/tmp` 再 `copytree(..., symlinks=False)`" 解決 Google Drive FUSE 不支援 symlink 的 Hugging Face 快取損壞問題 (作者在 T4 實測熱載入 `33.1 s`, 較無快取 `269.4 s` 提速 `8.1x`), 並以 `colab-monitor` 直接在 Antigravity 面板顯示計費速率與孤兒 VM 一鍵關機.
- 最大限制: repo 未附 `LICENSE` 檔 (授權狀態不明); `colab-monitor` 的面板 UI 依賴 Antigravity 專有 metadata 且未內建 `COLAB_CLI_AUTH=adc` 開關 (需依文件手動修補); 閒置自動提醒/關機仍是報告中的待辦項目, 且多組腳本共享同一 Jupyter kernel 時有 `transformers` 版本衝突與殘留顯存未清風險.
- 與同類筆記差異: [llmfit](llmfit.md) 用於評估本機硬體能跑哪些開源模型與量化規格; 本專案則是把實際推論, 微調與多模態管線透過 CLI 搬上按時計費的遠端 Google Colab GPU, 並解決 Drive 持久化與算力計費監控.
- 建議 `採用 (作為 Colab CLI / Drive 快取 / MCP App 實作參考, 本機尚未安裝 google-colab-cli)`: 若需要從終端機或 Antigravity 遠端調度免費/Pro 配額的 Colab T4/L4/A100 跑開源模型或小規模 QLoRA, 它的無 symlink 快取策略與 `colab-monitor` 設計可直接拿來沿用或改寫.

## 它是什麼 (What is it)

解決的問題: 傳統在瀏覽器操作 Colab Notebook 難以整合本機編輯器與 AI Agent 工作流; 直接把 `HF_HOME` 掛在 Google Drive 會因 DriveFS (FUSE) 不支援 POSIX symlink 而讓 Hugging Face 快取失效; 開著 GPU 忘記關機則會持續消耗運算單位 (Compute Units, CU).

核心元件與架構:

1. **Google Drive 無 symlink 持久化快取 (`MyDrive/Colab-AI/`)**: `load_model.py`, `load_image_model.py`, `tts_speak.py`, `stt_transcribe.py` 統一將權重先下載至 `/tmp` 暫存, 移除 `.cache` 後以 `shutil.copytree(..., symlinks=False)` 寫入實體檔案目錄並標記 `.colab_ai_ready`, 同時將 LoRA 權重, 資料集與輸出圖音檔集中於 `Colab-AI/`.
2. **常駐 Jupyter Kernel 重用與微調管線**: 透過 `colab exec` 讓 `MODEL`, `IMAGE_PIPE`, `TTS_MODEL`, `STT_PIPE` 常駐遠端 kernel 記憶體, 單次執行後即可用 `chat.py` / `generate_image.py` 低延遲複用; `build_ticket_dataset.py` + `train_lora.py` + `eval_lora.py` 提供繁中 6 欄位工單 JSON 的 Unsloth QLoRA 訓練與前後對照評測.
3. **Antigravity 原生外掛 (`plugins/colab-monitor`)**: Python FastMCP (`mcp>=1.25.0`) + `google-colab-cli>=0.8.1` 後端與 `@modelcontextprotocol/ext-apps` 前端 (`esbuild` 打包單檔 `dist/app.html`), 透過 MCP App 在 Antigravity `aux_pane` / `global` 面板提供餘額, 每小時燒點率, 孤兒 VM 偵測, 開啟 Colab 網頁, 複製 SSH 指令與兩段式確認關機.
4. **無頭雲端環境整合 (`docs/antigravity-remote-cloud-colab-guide.md`)**: 針對無瀏覽器/無 OS Keyring 的 Linux 容器, 定義以個人 Google 帳號簽發 4 個必要 OAuth scope 的 ADC 憑證 (`--auth=adc`), 透過 `COLAB_ADC_JSON_B64` 還原並搭配 `colab skill` 輸出 `colab-operator` skill.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| Drive 無 symlink 快取策略 | 徹底避開 DriveFS symlink 損壞; SDXL 自動略過重複權重瘦身至 ~7 GB; T4 實測提速 `8.1x` | `drivemount` 屬一次性授權無法全自動無人值守; 語音腳本未實作 `LOCAL_FILES_ONLY` 且缺少檔案雜湊校驗 | 互動式 Colab 開發極具實用價值, 排程任務須改走 HF 直載或 GCS |
| 常駐 Kernel 與微調/多模態腳本 | 單次載入重複推論; `os.environ.pop` 防止旗標殘留; `train_lora.py` 自動適配 Qwen3 `<think>` 遮罩與 `trl` API 差異 | 跨腳本共用 session 時 `unload` 不一致且 `qwen-tts` 綁定 `transformers==4.57.3`; `FLUX.1-schnell` 設為預設卻未實測 | 各單一管線有實測數據支撐, 但務必按任務拆開獨立 session |
| Antigravity 監控與防漏關機 | 覆蓋孤兒 VM 偵測與兩段式全部關機; 攔截 `builtins.input` 避免 stdio 鎖死; 支援開啟網頁與 SSH 指令複製 | 閒置自動提醒/關機尚未實作; 外掛依賴 `google-colab-cli` 未公開內部 API; 未內建 `COLAB_CLI_AUTH=adc` 切換 | 能大幅降低手動操作忘記關機風險, 但無人值守仍缺自動止損 |
| 跨環境可攜性與授權邊界 | 完整提供無頭容器 ADC 憑證流程與 `trap ... EXIT` 自動清機範例 | Repo 無 `LICENSE` 檔 (`null`); UI 面板綁定 `com.google.antigravity/ui`; 預設提示詞與資料集偏繁中硬編碼 | 個人或 Antigravity 團隊可直接參考, 商業或公開二次分發前須先確認授權 |

### Drive 無 symlink 快取策略

- 證據: `load_model.py:28-102`, `load_image_model.py:56-120`, `tts_speak.py:59-89`, `stt_transcribe.py:40-73`, `reports/2026-12-06_colab-cli-gpu-llm-setup-report.md:50-63`, `docs/antigravity-remote-cloud-colab-guide.md:166-171`.
- 優勢: 四支載入腳本都先以 `snapshot_download(..., local_dir=...)` 拉進 `/tmp`, 刪除 `.cache` 後用 `shutil.copytree(..., symlinks=False)` 轉存實體檔案至 `MyDrive/Colab-AI/models/...` 並寫入 `.colab_ai_ready`, 解決 `HF_HOME` 設在 Drive 導致 `tokenizer.json` 軟連結失效報 `JSONDecodeError` 的問題; `load_image_model.py:57-77` 更透過 `IGNORE_PATTERNS` 排除單檔與 fp32 重複權重 (報告記錄 SDXL 從 ~27 GB 減至 ~7 GB); 報告實測 Qwen3-8B 在 T4 上從網路重載 `269.4 s` 降到 Drive 離線直讀 `33.1 s` (`8.1x`, `0 B` 網路流量).
- 劣勢: `docs/antigravity-remote-cloud-colab-guide.md:168-170` 指出 `colab drivemount` 使用 `dfs_ephemeral` 臨時授權, 每次新開 VM 都需人工點擊瀏覽器授權連結, 因此夜間排程或無人值守腳本無法依賴 Drive 快取; 此外 `tts_speak.py:64-88` 與 `stt_transcribe.py:45-72` 沒有讀取 `LOCAL_FILES_ONLY` 環境變數, 且所有腳本僅檢查 `.colab_ai_ready` 與 `config.json` 存在與否, 未做檔大小或雜湊檢查.
- 結論: 互動式實驗必採模式, 穩定度和速度明顯優於直接把 `HF_HOME` 指向 Drive; 若要做無人值守排程須改用 `HF_TOKEN` 直載或 GCS Bucket.

### 常駐 Kernel 與微調/多模態腳本

- 證據: `load_model.py:41-53`, `chat.py:12-62`, `train_lora.py:48-68, 103-141, 211-257, 285-336`, `eval_lora.py:53-55, 101-157, 335`, `load_image_model.py:34, 148-152`, `tts_speak.py:45-53, 91-95`, `stt_transcribe.py:34-107`, `reports/2026-12-06_colab-cli-gpu-llm-setup-report.md:36-44, 78-144`.
- 優勢: 針對 Colab persistent kernel 的狀態特性, 所有單次覆寫參數皆用 `os.environ.pop(...)` 讀取 (`load_model.py:41-42`, `train_lora.py:48-57`), 避免下一次 `colab exec` 被舊環境變數污染; `chat.py:31-38` 支援 Qwen3 `enable_thinking` 並在遇到不支援的模型時優雅降級; `train_lora.py:103-141, 211-257` 以 `detect_response_delimiters` 自動偵測 `<think>\n\n</think>\n\n` 做 response-only loss masking, 並以 `inspect.signature` 相容不同版本的 `trl`; `eval_lora.py:335` 改用 `device_map={"": 0}` 避開同 kernel 殘留顯存造成的 `accelerate` CPU offload 錯誤, 在報告中以 T4 實測 250 筆訓練 `287.6 s` (峰值 VRAM `12.05 / 14.6 GB`), 30 題未見評測集純 JSON 率由 `0.0%` 升至 `100.0%` (`schema_exact` `93.3%`).
- 劣勢: 全域變數清理邏輯在不同腳本間並不一致 — `load_model.py:47-53` 只清除 `MODEL`, `train_lora.py:61` 漏清 `IMAGE_PIPE`, `stt_transcribe.py:34-101` 更完全沒先釋放 `MODEL` / `IMAGE_PIPE` / `TTS_MODEL`, 混跑容易在 14.6 GB T4 上發生 OOM (推論); `README.md:147` 與報告第 5.3 節指出 `qwen-tts` 強制 pin `transformers==4.57.3`, 會與同 session 的 LLM 環境打架; `load_image_model.py:34` 將預設模型設為 `black-forest-labs/FLUX.1-schnell`, 但報告明確註記 FLUX 尚未實測, 目前只有 SDXL 1.0 有實測成果; `eval_lora.py:53-55` 硬編碼工單 6 欄位規則, 遷移到其他任務須改寫評分器.
- 結論: 單一任務管線工程品質高且踩坑解法務實, 實務使用時建議為 LLM/LoRA 與 TTS 分開不同 Colab session 並依需求調整 `eval_lora.py` schema.

### Antigravity 監控與防漏關機

- 證據: `plugins/colab-monitor/plugin.json:1-12`, `plugins/colab-monitor/server/pyproject.toml:1-8`, `plugins/colab-monitor/server/server.py:23-42, 80-191, 193-436, 477-577`, `plugins/colab-monitor/ui/package.json:1-15`, `plugins/colab-monitor/ui/src/app.ts:85-99, 178-350`, `docs/antigravity-remote-cloud-colab-guide.md:90-96`, `reports/2026-12-06_colab-cli-gpu-llm-setup-report.md:147-162, 258`.
- 優勢: 報告估算 T4 閒置 1 小時耗費 `1.32 CU` (約等於 12 次 LoRA 微調或 140 張 SDXL 圖), `colab-monitor` 直接把帳號餘額, `CU/hr`, 預估可用時數與包含本機未追蹤 `ORPHAN` 節點在內的所有活躍 VM 放進 Antigravity 面板; 提供單台/全部兩段式防誤按關機, 重啟 kernel 清 VRAM, 一鍵開啟 Colab 網頁與複製 SSH 指令; 後端 `_run_locked` (`server.py:477-494`) 暫時替換 `builtins.input`, 防止 `google-colab-cli` 在無 TTY 下因授權過期要求輸入而卡死 MCP stdio.
- 劣勢: 目前仍是 "人工點擊關機" 的被動防呆, 報告第 11.1 節列出的 "閒置 N 分鐘自動提醒或停機" 尚未實作; `server.py:38-42` 的 `_fresh_state()` 僅回傳預設 `State()` (OAuth2), 若要在無頭雲端容器使用監控外掛, 必須按 `docs/antigravity-remote-cloud-colab-guide.md:92-96` 手動加寫 `COLAB_CLI_AUTH=adc` 邏輯; `server.py:85, 103-104` 直接存取 `colab_cli.client` 的 `TUN_ENDPOINT` 與私有方法 `_issue_request`, 與 `google-colab-cli>=0.8.1` 強耦合; `plugins/colab-monitor/ui/package.json:10` 將 `@modelcontextprotocol/ext-apps` 設為 `"latest"` 且 repo 不收錄 `package-lock.json` 與 `uv.lock`, 重建時有上游版本漂移風險.
- 結論: 針對 Colab 帳號與孤兒節點的視覺化控管非常完整, 若能補上內建 `COLAB_CLI_AUTH=adc` 切換與閒置自動告警/關機, 可靠度會再上一層.

### 跨環境可攜性與授權邊界

- 證據: `gh api repos/zeroLR/colab-llm-playground` (`license: null`), `docs/antigravity-remote-cloud-colab-guide.md:11-180`, `plugins/colab-monitor/server/server.py:25-30`, `chat.py:16`, `build_ticket_dataset.py:18`.
- 優勢: `docs/antigravity-remote-cloud-colab-guide.md` 把本機 macOS (`--auth=oauth2` + Keychain) 與無頭 Linux 容器 (`--auth=adc` + `COLAB_ADC_JSON_B64` Base64 Secret) 的差異拆解得極清楚, 並明確警告必須用個人 Google 帳號 ADC (`authorized_user`) 而非 GCP Service Account, 搭配 `trap ... EXIT` 降低無人值守腳本漏關機率.
- 劣勢: 整個 repository 沒有 `LICENSE` 檔案, GitHub API 回傳 `license: null`, 對外引用或再製授權狀態不明; `plugins/colab-monitor` 的 `PANE_META` 使用 Antigravity 專有 `com.google.antigravity/ui` 欄位, 其 UI 無法直接掛進未實作該擴充的 MCP client (僅純文字 MCP tools 可共用); repo 內也沒有自動化單元測試或 CI workflow (`run_tests.py` 是遠端模型推理的 3 題測試腳本).
- 結論: 最適合個人或同樣使用 Antigravity + `google-colab-cli` 的環境直接取用設計模式與腳本, 納入團隊專案前需向原作者確認開源授權.

## 細節 (Details)

- **相依與重建 (`colab` CLI 與 `colab-monitor` 外掛)**:
  - Repo `.gitignore` 排除了 `plugins/colab-monitor/ui/dist/`, `.venv/`, `uv.lock` 與 `package-lock.json`, Clone 後須在本機建置外掛 (需 Python `>=3.12`, `uv`, Node.js):
    ```bash
    uv tool install --upgrade google-colab-cli
    cp -R plugins/colab-monitor ~/.gemini/config/plugins/colab-monitor
    uv sync --directory ~/.gemini/config/plugins/colab-monitor/server
    npm --prefix ~/.gemini/config/plugins/colab-monitor/ui install
    npm --prefix ~/.gemini/config/plugins/colab-monitor/ui run build
    mkdir -p ~/.gemini/config/plugins/colab-monitor/skills/colab-operator
    colab skill > ~/.gemini/config/plugins/colab-monitor/skills/colab-operator/SKILL.md
    ```
- **規模與成本基準 (來源: `reports/2026-12-06_colab-cli-gpu-llm-setup-report.md`, T4 `1.32 CU/hr`)**:
  - `Qwen3-8B` (4-bit): Drive 熱載入 `33.1 s` (`~0.012 CU/次`), 推論 `~10 tok/s` (`5.67-6.97 GB VRAM`).
  - Unsloth QLoRA (`250` 筆訓練 / `30` 筆評測, `r=16`, `epochs=3`): 純訓練 `287.6 s` (`~0.11 CU/次`, 峰值 VRAM `12.05 GB`), 產出 adapter `166.6 MB`.
  - `SDXL 1.0` (`fp16`, `1024x1024`, `30 steps`): `~25.6-27.1 s / 張` (`~0.0095 CU/張`, `~6.6 GB VRAM`).
  - `Qwen3-TTS-12Hz-0.6B-CustomVoice`: Drive 載入 `5.6 s`, 合成約 `0.43x` 即時速度; `whisper-large-v3-turbo`: 辨識約 `4.7x` 即時速度.
- **本機現況 (`2026-12-07` 檢查)**: 本機尚未安裝 `colab` CLI (`which colab` 無結果), `~/.gemini/config/plugins/` 內亦無 `colab-monitor`.
- **注意事項**: 依 `reports/2026-12-06_colab-cli-gpu-llm-setup-report.md:143`, `colab upload` 單次上傳過大權重檔 (如 `166.6 MB` LoRA) 可能觸發 Proxy `SSLEOFError`, 無掛載 Drive 時須 `split -b 40m` 分塊上傳再合併.

## 相關參考 (References)

- [llmfit](llmfit.md) — 本機硬體規格偵測與開源 LLM 選型工具
- [zeroLR/colab-llm-playground](https://github.com/zeroLR/colab-llm-playground)
- [實驗報告 (2026-12-06)](https://github.com/zeroLR/colab-llm-playground/blob/main/reports/2026-12-06_colab-cli-gpu-llm-setup-report.md)
- [Antigravity Remote Cloud Environment 配置指引](https://github.com/zeroLR/colab-llm-playground/blob/main/docs/antigravity-remote-cloud-colab-guide.md)
