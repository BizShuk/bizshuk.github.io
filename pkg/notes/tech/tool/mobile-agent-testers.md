# mobile-agent-testers

| 欄位 | 值 |
| --- | --- |
| Source | <https://github.com/pierridotite/mobile-agent-testers> |
| Type | `project` |
| Author / License | Pierre Raffalli (`pierridotite`) / MIT |
| Stats | 3,525 stars, 385 forks, last push 2026-12-05, latest release `v0.2.0` (2026-11-25) (`2026-12-05` via GitHub API) |
| Noted | 2026-12-05 |
| Brief | 用 GitHub Actions 平行啟動最多 20 台 iOS Simulator / Android emulator (含 4 個 web persona), 讓無腳本的 Claude Code agent 扮演不同語系, 字體, 輔助使用設定與性格的使用者探索 App 並回報含截圖的 bug |

## 摘要 (Summary)

- 它是什麼: 一套開源的 GitHub repository template, CI workflow 與 Claude Code plugin, 建置並安裝手機 App 後, 平行派發扮演不同真實使用者 persona 的 AI agent 在模擬器上自由探索, 輸出經公開金鑰加密的 bug report, 截圖, 錄影與本機互動地圖.
- 最大優勢: 不必預寫 E2E 腳本就能大規模覆蓋多語系 (14 種語言含阿拉伯語 RTL), 極端字體 (200% / iOS Accessibility XXXL), 平板排版, 深色模式, 色盲與弱網場景; 公開 repo 免費使用 GitHub runner, 實測 20 支手機跑 LocalSend 僅花費 $4.62 模型費用, 並能把 Android 探索路徑編譯為無需模型的 Maestro 回歸測試.
- 最大限制: 每次探索路徑具非決定性 (non-deterministic), 且 agent 會誤判模擬器環境問題 (例如英文鍵盤提示或過時 WebView), 每個發現都須人工核對截圖; 私人 repo 使用 macOS runner 會以 10 倍計費, 而高階功能 (視覺化地圖, 無模型爬蟲與 Explore-Compile-Replay 路徑重播) 目前標記為 experimental 且僅支援 Android.
- 與同類筆記差異: [agent-desktop-macos](../skill/agent-desktop-macos.md) 是本機 macOS 桌面 App 的即時操作 CLI/skill, 單次由本機 agent 操作單一桌面目標; 本專案則是 CI 批次多裝置平行探索式 QA 框架, 專攻行動裝置碎片化與多語系排版盲區.
- 建議 `採用 (於發版前做探索測試, 並搭配既有 Maestro / Appium 回歸測試)`: 若手上有 Flutter / React Native / 原生 iOS 與 Android App, 它是極低門檻抓出 "沒人想到要測" 的 i18n, RTL 與極端字體缺陷的互補工具; 若 App 為閉源專案, 需自備私人 repo runner 額度或本機 Mac.

## 它是什麼 (What is it)

解決的問題: 傳統 E2E 框架 (Maestro, Appium, Detox, Espresso, XCUITest) 只能驗證工程師寫死的 happy path 與斷言, 極少團隊會為 "iPhone SE + 瑞典文 + 最大輔助字體 + 深色模式" 單獨寫自動化腳本. 本專案把每個測試員變成擁有獨立虛擬手機與人格設定的 Claude Code agent, 模擬第一次下載 App 的路人從頭操作.

核心流程與元件 (`agent-testers.yml`, `scripts/`, `personas.json`):

1. **排程規劃 (`plan` job + `scripts/matrix.py`)**: 檢查公開金鑰 `results_public.pem` 是否已替換 (`agent-testers.yml:108-115`), 再依 `android_personas`, `ios_personas`, `web_personas` 展開矩陣.
2. **自動建置 (`build-android` / `build-ios`)**: `scripts/build/detect.sh` 自動辨識 Flutter, Expo, React Native, Capacitor/Ionic, KMP, NativeScript (beta), .NET MAUI (beta) 與原生 Kotlin/Swift, 亦可傳入自訂建置指令或預編譯 `.apk` / `.app` 下載連結; 建置產物以 `ARTIFACT_PASSPHRASE` 做 AES-256-CBC 加密後傳遞給測試 job (`agent-testers.yml:179-182, 232-235`).
3. **隔離與裝置設定 (`scripts/android/run_agent.sh`, `scripts/ios/run_agent.sh`)**:
   - 以 `dnsmasq` + `iptables` (Android) 或 `/etc/hosts` + `pfctl` (iOS) 阻斷 `block_hosts` 清單內的分析與廣告網域 (`agent-testers.yml:267-274, 411-421`), 避免測試流量汙染正式數據.
   - 套用 `personas.json` 內的語系, GPS 座標, 字體縮放, 深淺色主題, 高對比, 減少動態效果, 慢速/不穩定網路 (`network`), 以及透過 `scripts/color_filter.py` 模擬色盲截圖.
4. **感知-操作迴圈 (`AGENT_BRIEF.md`)**: Agent 僅被授權使用 4 個內建工具 (`Bash,Read,Write,Edit`) 與受限指令集, 透過 `screen.py` 取得縮小後截圖, 元件中心點座標與 `scripts/a11y.py` 的無障礙檢查 (未命名控制項, Android < 48 dp / iOS < 44 pt 點擊目標), 再呼叫 `adb` / `gesture.sh` / `type.py` 操作, 預算約 30 個動作後輸出 `report.md` 與 `findings.json`.
5. **加密回傳與本機整理 (`scripts/encrypt_results.sh`, `scripts/collect.sh`)**: 由於公開 repo 的 workflow log 公開, 所有截圖, 錄影, 建置 log 與報告都會先用隨機 AES 金鑰加密, 再以 `results_public.pem` (RSA-OAEP) 包裹金鑰; 開發者在本機執行 `bash scripts/collect.sh <run_id>` 解密並產生 `SUMMARY.md`, 亦可透過 `scripts/dashboard.py` 開啟互動地圖或轉成 GitHub draft issues.

## 視角評估 (Perspectives)

| 視角 | 優勢 (Advantage) | 劣勢 (Disadvantage) | 結論 |
| --- | --- | --- | --- |
| 跨裝置與真實場景覆蓋 | 內建 20 手機 + 4 Web persona, 含 14 語系, RTL, 200% 字體, 弱網與色盲模擬; 自動支援 8 種行動開發框架 | Free plan 下 macOS 同時最多 5 job 拉長執行時間; 舊版 Android emulator image 易引發系統 WebView 誤報; 無實體機支援 | 廣度遠超一般個人/小團隊手工測試能力 |
| 探索品質與錯報率 | LocalSend 20 機抓到 46 個獨立 bug (29 個僅單一裝置發現); 內建基礎無障礙體積與標籤檢查 | 探索路徑不可重現; agent 會誤報模擬器系統層元件或預期內權限彈窗; 每次僅跑 ~30 步無法覆蓋大型 App 所有深層路徑 | 需人工看過編號截圖才可開立 ticket, 不能無人值守自動提單 |
| 成本結構與計費最佳化 | 公開 repo runner 免費; 啟用 5 分鐘 prompt cache 與精簡工具後 Sonnet 單機降至 $0.14, Haiku 僅 $0.03; 支援相容 API | 私人 repo 的 macOS 分鐘數以 10 倍計算; Claude Pro/Max 訂閱在 20 機並發下約 15 分鐘耗盡 5 小時額度; Haiku 品質尚未對標實測 | 公開專案性價比極高; 訂閱制建議分批 6-10 機執行 |
| 安全與隱私邊界 | 結果全程 RSA-OAEP + AES 加密且 CI 阻擋未換金鑰執行; `collect.sh` 檢查 tar 路徑穿越與 symlink; 沙盒限縮工具與讀寫路徑 | App 內顯示的文字與 console error 會直接進 agent 上下文, 仍有間接 prompt injection 面; 用公開 repo 測閉源 App 屬 GitHub 條款灰色地帶 | 加密與沙盒設計嚴謹, 但須遵守公開/私人 repo 條款邊界 |
| 可重現性與回歸橋接 | Android 透過 `adb` shim 自動紀錄 `trace.json` 並可轉譯為 Maestro YAML; 支援 `map=robot` 與 `map=changes` 做低成本/無模型差異比對 | 地圖, 爬蟲與 ECR 重播目前全為 `experimental` 且僅限 Android; 複雜真實 App (如 Flutter) 仍有路徑重播中斷案例; dashboard 尚未在實機模擬器 run 實測 | 概念完整且具潛力, 但回歸自動化部分仍在早期驗證期 |

### 跨裝置與真實場景覆蓋

- 證據: `personas.json:1-218` 定義 10 個 Android (`anna` 至 `mehmet`, 涵蓋 Android 10-15, Nexus 5 至 Pixel Tablet, `font_scale` 最高 `2.0`, `ar-EG` RTL, `network: "flaky"`, `color_filter: "deuteranopia"`), 10 個 iOS (`clara` 至 `wei`, iPhone SE 至 iPad Pro 13-inch, `accessibility-extra-extra-extra-large`, `ar-SA`, `reduce_motion`, `increase_contrast`) 與 4 個 Web (`tom`, `amelie`, `lena`, `arjun`); 框架偵測見 `scripts/build/detect.sh:5-13`.
- 優勢: 除了語系與視窗尺寸, `scripts/android/run_agent.sh:45-62` 透過 `adb emu network speed/delay` 實作 EDGE 慢速與 0.5-3 秒延遲的 `flaky` 網路, `scripts/color_filter.py` 直接在截圖套用色盲矩陣 (註記因 SurfaceFlinger daltonizer 不影響 `screencap`), 使測試情境更貼近真實弱勢或受限使用者.
- 劣勢: GitHub Free plan 限制 macOS runner 同時最多 5 個 job (`.github/workflows/agent-testers.yml:389`), 導致 10 台 iOS + 10 台 Android 的 LocalSend 實測總耗時達 69 分鐘 (`docs/runs/localsend-20.md:11`); 在 AnkiDroid 實測中, Android 10/11 舊模擬器映像檔導致 3 台裝置同時回報過時 WebView 警告與空白統計畫面 (`docs/runs/ankidroid-10.md:50-51`); Web 平台在 iOS WebKit 上因 Playwright 觸控限制, scroll 與 swipe 改由腳本模擬 (`CHANGELOG.md:18`).
- 結論: 若目標是補齊小螢幕, 大字體, 多語系與 RTL 排版驗證, 本工具的裝置矩陣直接可用; 若需極高準確度的系統 WebView 或硬體感測器測試, 仍受模擬器限制.

### 探索品質與錯報率

- 證據:
  - LocalSend (Flutter, 100k stars) 20 機實測 (`docs/runs/localsend-20.md:9-11, 21, 82`): 產出 103 份報告, 人工合併為 46 個獨立 bug (含 1 個 blocker, 15 個 major), 其中 29 個 bug 只被 1 台裝置抓到, 包含瑞典文 iPhone SE 最大字體下傳訊對話框溢出 149px 導致按鈕不可點擊的 blocker; 另有 3 個 agent 誤將 iOS Simulator 的英文鍵盤提示當成 App bug (`docs/runs/localsend-20.md:111`).
  - AnkiDroid 10 機實測 (`docs/runs/ankidroid-10.md:9-12, 49-56`): 產出 83 份報告 -> 43 個問題, 其中 8 台回報的 "所有檔案存取權限阻擋" 屬於設計行為, 3 台為舊模擬器 WebView 問題 (`ankidroid-10.md:49-51`).
  - `scripts/a11y.py:14-168` 在每次 `screen.py` 呼叫時檢查無標籤控制項與小於 48 dp (Android) / 44 pt (iOS) / 24 px (Web) 的點擊區並請模型於截圖二次確認.
- 優勢: 不同 persona 的目標與語言設定確實能觸發單一測試腳本不會走的分支 (例如只有兩位阿拉伯語 persona 發現 RTL 與 Bidi 游標問題, 只有平板 persona 發現窄欄排版浪費).
- 劣勢: `AGENT_BRIEF.md:40-41` 將動作預算限制在約 30 次動作 (多數 agent 執行時間落在 1 至 18 分鐘), `docs/compare.md:40-42` 亦坦承兩次執行路徑不會相同, 且單次探索僅能涵蓋主路徑與設定頁, 深層功能需另寫針對性 brief.
- 結論: 探索品質高且能發現長尾真 bug, 但一定要搭配 `report.md` 的編號截圖做人工複核.

### 成本結構與計費最佳化

- 證據: `docs/runs/cost-2026-12.md:11-35` 實測拆解了 token 帳單結構 (20 次 LocalSend Sonnet 探索共 $4.24): 49% 來自寫入 prompt cache (每輪新增截圖與元件樹), 28% 來自重讀歷史, 23% 來自輸出. 自 commit `3d64a47` 起 `scripts/llm_env.sh:13-14` 強制開啟 `FORCE_PROMPT_CACHING_5M=1` (5 分鐘快取寫入費率為輸入價 1.25x, 取代預設 1 小時快取的 2x) 並透過 `--tools Bash,Read,Write,Edit` 省略其他內建工具描述. 在 2026-12-02 同批 10 台 Android LocalSend 對照跑中, Sonnet 單機平均費用由 $0.21 降至 $0.14 (降幅 31%, 總計 $1.42), Haiku 則為單機 $0.03 (總計 $0.27).
- 優勢: 支援直接接上 Claude Pro/Max OAuth token (`CLAUDE_CODE_OAUTH_TOKEN`), Anthropic API Key, 或任何相容 Anthropic Messages API 的端點 (`llm_base_url` 支援 OpenRouter, DeepSeek, Kimi, GLM, MiniMax, Qwen, 見 `docs/cheaper-models.md:30-37`).
- 劣勢: 依 `skills/mobile-agent-testers/SKILL.md:17-25`, 20 個並發 agent 約 15 分鐘就會耗盡 Claude Pro/Max 的 5 小時視窗額度; 私人 repo 使用 GitHub macOS runner 每分鐘扣 10 倍 Actions 額度; 此外 `docs/runs/cost-2026-12.md:38` 明確註記 Haiku 產出報告的真實性與有用度尚未在 demo app 植入 bug 上完成實測驗證, 若改用不支援視覺輸入的第三方模型則會直接失效 (`docs/cheaper-models.md:5`).
- 結論: 成本透明度與優化手段成熟, 建議用 Sonnet 做首次完整評估, 以 Haiku 或 `map=robot+haiku` 做低成本掃描.

### 安全與隱私邊界

- 證據:
  - `.github/workflows/agent-testers.yml:108-115` 內建防呆: 若使用者未執行 `./setup.sh` 更換範本內附的 `results_public.pem` (比對 SHA-256 `3852fd09...`), workflow 會直接 fail-closed 停止, 避免測試截圖被加密給原作者金鑰.
  - `.github/workflows/agent-testers.yml:257, 375, 394, 480` 設定 `persist-credentials: false` 移除 `.git/config` 內的 token, 並在跑完 agent 後強制 `git checkout -- scripts results_public.pem` 還原腳本避免被 agent 竄改; `scripts/android/run_agent.sh:121` 與 `scripts/ios/run_agent.sh:51` 用 `--allowedTools` 鎖死只允許讀寫 `results/**` 與指定腳本.
  - `scripts/android/run_agent.sh:26-30` 針對 APK 解析出的 `APP_ID` 做白名單字元驗證, 防止惡意套件名稱對 `adb shell` 做指令注入; `scripts/collect.sh:25-32` 解密前檢查 tar 清單拒絕 `..`, 絕對路徑與 symlink.
  - `CHANGELOG.md:19` 修正了 Android dump 原本放在共享儲存空間導致 agent 在檔案選擇器撿到自己截圖檔的問題, 改放至 `/data/local/tmp/`.
- 劣勢: 因為 agent 必須讀取 App UI 文字, console error 與網頁內容, 若測試對象包含第三方或惡意內容, 仍存在間接 prompt injection 風險 (`scripts/android/run_agent.sh:118` 註解亦承認此信任邊界); 此外 `build_args` input 在公開 repo 中為公開可見, 雖有 `BUILD_ARGS` secret 可放金鑰, 但受測 App 自身的建置腳本也能讀取該變數 (`docs/configuration.md:21`).
- 結論: 在 "用公開 runner 跑測試但要保護結果隱私" 的設計上已做足多層防護, 遠優於多數開源 CI 工具範本.

### 可重現性與回歸橋接

- 證據: Android agent 執行時透過 `scripts/android/shim/adb` 在每次 tap / swipe / key 前後攔截並儲存 `uiautomator` 樹與鍵盤狀態 (`scripts/android/shim/adb:1-44`), 結束後由 `scripts/ecr_trace.py` 轉為 Explore-Compile-Replay (`ECR`, `pierridotite/explore-compile-replay`) 的 `trace.json`, 搭配 `-f replay_path=true` 或 `-f replay_traces=<dir>` 可不呼叫 LLM 直接編譯並以 Maestro 重播; `scripts/dashboard.py` 在 `127.0.0.1:8765` 提供本機地圖, 熱區圖與兩步驟把發現轉成 `visible` / `notVisible` oracle check; `map=robot` / `robot+agent` / `robot+haiku` / `changes` 提供無模型 UI 爬蟲與版本差異比對 (`docs/dashboard.md:18-49`).
- 優勢: 把 "一次性 AI 探索" 與 "零模型成本的回歸測試" 接起來, 並實作了跨語系同畫面自動聚合 (LocalSend 10 語系 107 張截圖收斂為 20 張卡片, `docs/dashboard.md:53`) 與僅針對失敗步驟叫 agent 修補的 `repair` 機制 (`docs/replay.md:62-75`).
- 劣勢: `docs/replay.md:77-93` 與 `docs/dashboard.md:88-94` 明確標示此系統仍屬 **Experimental** 且 **僅支援 Android** (無 iOS trace/replay); 早期 LocalSend 實測因 Flutter 多行標籤與整頁 View ID 問題導致前幾步即中斷, 修正後 24 條 robot 路徑中仍有 4 條在無模型重播時失敗 (`docs/replay.md:85`); `docs/dashboard.md:94` 亦註明地圖介面尚未在真實模擬器跑出的完整 run 上驗證過, 僅在 demo 與離線測試確認.
- 結論: 短期內應把本工具定位為 "AI 探索與抓漏層", 回歸守門仍由人工把關鍵路徑寫進 Maestro / Appium, 待 ECR 與 iOS trace 穩定後再逐步接軌.

## 細節 (Details)

- **建立與初始化**:
  ```bash
  gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
  cd my-testers && ./setup.sh   # 產生 ~/.mobile-agent-testers/<repo>.pem 金鑰對, 設定 secrets 並推上公鑰
  gh workflow run agent-testers.yml     # 預設對內建 demo-app (Tiny Todo) 跑 2 Android + 2 iOS
  bash scripts/collect.sh <run_id>      # 下載加密 artifact 並解密至 runs/<run_id>/SUMMARY.md
  ```
- **安裝為 Claude Code plugin / skill**:
  - Plugin: `/plugin marketplace add pierridotite/mobile-agent-testers` -> `/plugin install mobile-agent-testers@mobile-agent-testers` (`README.md:55`).
  - Standalone Agent Skill: 位於 `skills/mobile-agent-testers/SKILL.md` (與 `plugins/mobile-agent-testers/skills/setup/SKILL.md` 同步, 有單元測試把關).
- **測試與品質**: 專案內附 28 個 Python 離線單元測試 (`tests/test_*.py`), 涵蓋 a11y 檢查, persona matrix, 加密解密防呆, summary 產出, ECR trace/replay 與 dashboard API, 在 `tests.yml` 每個 push 執行 (Python 3.9 與 3.13).
- **本機現況**: 未安裝, 本筆記依據 2026-12-05 shallow clone (`pierridotite/mobile-agent-testers`) 原始碼與實測文件整理.

## 相關參考 (References)

- 同類工具筆記: [agent-desktop-macos](../skill/agent-desktop-macos.md) (本機 macOS 桌面應用自動化), [web-design-guidelines](../skill/web-design-guidelines.md) (靜態 Web UI/a11y 規則檢查)
- 官方與實測文件: [README.md](https://github.com/pierridotite/mobile-agent-testers/blob/main/README.md), [docs/runs/localsend-20.md](https://github.com/pierridotite/mobile-agent-testers/blob/main/docs/runs/localsend-20.md), [docs/runs/ankidroid-10.md](https://github.com/pierridotite/mobile-agent-testers/blob/main/docs/runs/ankidroid-10.md), [docs/runs/cost-2026-12.md](https://github.com/pierridotite/mobile-agent-testers/blob/main/docs/runs/cost-2026-12.md), [docs/compare.md](https://github.com/pierridotite/mobile-agent-testers/blob/main/docs/compare.md), [docs/replay.md](https://github.com/pierridotite/mobile-agent-testers/blob/main/docs/replay.md)
- 上游與衍生專案: [Explore-Compile-Replay (ECR)](https://github.com/pierridotite/explore-compile-replay), [AXe (iOS Simulator control)](https://github.com/cameroncooke/axe), [Maestro](https://github.com/mobile-dev-inc/maestro)
