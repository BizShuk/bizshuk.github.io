---
name: skincare
description: >
    Use when recording, comparing, or recommending skincare products,
    makeup, medical aesthetic procedures, and ingredients for shuk — mainly
    face care (cleanser, toner, serum, moisturizer, sunscreen, exfoliant,
    mask, eye, lip, spot treatment), makeup (foundation, concealer, brow,
    lip color), and medical aesthetics (laser, subcision, injectables,
    peels). Keeps one HTML file per product, procedure, ingredient,
    concept, or treatment plan under pkg/skincare/ (products/<category>/,
    makeup/, medical-aesthetics/, ingredients/, concepts/, plans/) with an overall
    summary + comparison in pkg/skincare/index.html and searchable index
    in pkg/skincare/index.html. Triggers on: "skincare", "makeup", "medical
    aesthetics", "保養品", "護膚", "彩妝", "化妝品", "醫美", "雷射", "皮秒",
    "洗面乳", "精華液", "防曬", "乳液", "成分", "ingredient", "推薦保養品",
    "這瓶可以跟那瓶一起用嗎", "記一下這個產品", "記一下這次療程".
---

# 保養, 彩妝, 醫美 (Skincare, Makeup, Medical Aesthetics)

> **共用規範**：所有 `pkg/*/` 頁面的靜態 HTML、CSS tokens、圖片政策、索引同步與逐行雙語切換格式，一律參照 [pkg/SKILL.md](../pkg/SKILL.md)。

記住 shuk 用過與正在用的保養品, 彩妝 (makeup), 醫美療程 (medical aesthetic procedures) 和成分, 並依膚況與現有庫存給建議. 以臉部為主, 身體與頭皮只在使用者明確提到時才記錄.

## 資料結構 (Data Layout)

```tree
.agents/skills/pkg-skincare/
├── SKILL.md                         # 本檔: 流程與規則
└── assets/template/
    ├── product.html                 # 單一產品檔 HTML 模板 (保養品, 彩妝)
    └── procedure.html               # 單一醫美療程檔 HTML 模板

pkg/skincare/
├── index.html                       # 分類索引與搜尋篩選首頁 (含 inline docs JSON 與計數)
├── index.html                       # 膚況檔案, routine, 產品總覽, 類別比較, 成分對照, 衝突規則與搜尋索引
├── assets/
│   ├── products/                    # 產品實拍圖 (產品頁以 ../../assets/products/ 引用)
│   └── <plan>/                      # 診所諮詢/報價圖 (計劃頁以 ../assets/<plan>/ 引用)
├── concepts/
│   ├── routine.html                 # 保養流程框架: 每日步驟, 一週輪替, 防踩雷規則 (不指定產品)
│   ├── skin-questionnaire.html      # 膚況問卷: 選項題, 答案寫回 README 膚況檔案
│   └── <concept>.html               # 皮膚與醫美觀念: 代謝週期, UV 與防曬, 凹疤處理, 皮質醇
├── makeup/
│   └── <guide>.html                 # 彩妝與眼妝教學: 部位畫法, 臉型/眼型微調, 防暈補救, 選購與工具
├── ingredients/
│   └── <ingredient>.html            # 成分百科 (INCI 小寫 kebab-case, 同家族合併)
├── plans/
│   └── <plan>.html                  # 醫美診所治療計畫與交叉驗證
├── products/
│   └── <product_category>/
│       └── <brand>_<product_name>.html
└── medical-aesthetics/
    └── <procedure>.html             # 一種療程一檔, 每次施打記在檔內療程紀錄
```

資料根目錄位於 `/Users/shuk/projects/product/bizshuk.github.io/pkg/skincare/` (`pkg/skincare/`).

- `<product_category>` 只能用下表的值, 有第一個產品時才建立資料夾.
- 療程檔名用英文療程名, 例如 `subcision.html`, `co2-fractional-laser.html`, `pico-laser.html`; 同療程換診所仍共用一檔, 診所記在療程紀錄.
- 檔名全小寫, 單字以 `-` 連接, 品牌與品名以 `_` 分隔, 例如 `cerave_hydrating-facial-cleanser.html`, `la-roche-posay_anthelios-uvmune-400.html`. 同品名不同規格 (容量, 色號) 共用一檔, 在檔內記錄規格.

| category | 內容 |
| :--- | :--- |
| `cleanser` | 洗面乳, 卸妝油, 潔顏泡 |
| `toner` | 化妝水, 精華水, 濕敷水 |
| `serum` | 精華液, 安瓶, 肌底液 (essence) |
| `face-oil` | 臉部油, 精華油 |
| `mist` | 保濕噴霧 (非定妝); 定妝噴霧歸 `makeup/setting-spray` |
| `moisturizer` | 乳液, 乳霜, 凝膠 |
| `sunscreen` | 防曬 |
| `exfoliant` | 酸類 (AHA/BHA/PHA), 去角質, A 醇類 (retinoid) |
| `mask` | 面膜, 泥膜, 睡眠面膜 |
| `eye-care` | 眼霜, 眼周精華 |
| `lip-care` | 護唇膏, 唇膜 |
| `treatment` | 痘痘貼, 點擦, 醫美術後修護, 處方藥 (含 Adapalene, Tretinoin) |
| `makeup` | 彩妝, 子類別見下方 `makeup 子類別`; 卸妝產品歸 `cleanser` |
| `medical-aesthetics` | 醫美療程 (procedure, 非產品), 類型見下方 `medical-aesthetics 療程類型`; 術後用的保養品歸 `treatment` |
| `body` | 身體保養 (只在使用者明確提到時記錄) |

### makeup 子類別 (Makeup Subcategories)

`makeup/` 不再分子資料夾, 產品檔的 `類別` 欄填 `makeup/<subcategory>`, 例如 `makeup/concealer`. 一個產品兼具多種角色時填主要角色, 其餘寫在括號 `(兼 <subcategory>)`.

| subcategory | 內容 |
| :--- | :--- |
| `base` | 隔離霜, 素顏提亮霜 (tone-up cream): 防曬或潤色為主, 可單獨上臉 |
| `primer` | 妝前乳, 控油妝前, 毛孔隱形: 為後續底妝服務 |
| `tinted-moisturizer` | 潤色保濕, 素顏霜 |
| `bb-cc-cream` | BB cream, CC cream |
| `foundation` | 粉底液, 粉底霜, 氣墊粉餅 (cushion) |
| `concealer` | 遮瑕膏, 遮瑕液 |
| `color-corrector` | 修色 (綠色修泛紅, 橘色修黑眼圈) |
| `setting-powder` | 蜜粉, 粉餅 (控油定妝) |
| `setting-spray` | 定妝噴霧 |
| `contour` | 修容, 陰影 |
| `bronzer` | 古銅修飾 |
| `blush` | 腮紅 |
| `highlighter` | 打亮 |
| `brow` | 眉筆, 眉粉, 眉膠 (brow gel) |
| `eyeliner` | 眼線 |
| `eyeshadow` | 眼影 |
| `mascara` | 睫毛膏 |
| `lip-color` | 口紅, 唇釉, 有色護唇 (tinted lip balm); 無色護唇歸 `lip-care` |

### medical-aesthetics 療程類型 (Procedure Types)

療程檔的 `類型` 欄填下表 `type`; `代表療程` 是常見的檔名候選.

| type | 原理 | 代表療程 (檔名) | 常見適應症 |
| :--- | :--- | :--- | :--- |
| `ablative-laser` | 汽化表皮與部分真皮, 刺激膠原重建 | `co2-fractional-laser`, `erbium-yag-laser` | 凹疤, 細紋, 肌理 |
| `non-ablative-laser` | 不破壞表皮, 加熱真皮 | `fraxel`, `nd-yag-laser` | 淺凹疤, 毛孔, 肌理 |
| `pico-laser` | 皮秒脈衝震碎色素 | `pico-laser`, `pico-fractional` | 色斑, 痘印, 淺疤 |
| `pigment-laser` | 奈秒脈衝針對黑色素 | `q-switched-laser` | 斑點, 刺青 |
| `vascular-laser` | 針對血紅素 | `pulsed-dye-laser` (Vbeam) | 紅色痘印, 泛紅, 微血管擴張 |
| `light-based` | 寬頻光, 非雷射 | `ipl` | 泛紅, 色斑, 膚色不均 |
| `radiofrequency` | 電波加熱真皮 | `rf-microneedling`, `thermage` | 凹疤, 毛孔, 緊緻 |
| `ultrasound` | 聚焦超音波加熱深層 | `hifu` | 拉提, 緊緻 |
| `subcision` | 針頭切斷真皮纖維沾黏 | `subcision` | Rolling Scars |
| `scar-revision` | 針對單一疤痕的點狀處理 | `tca-cross`, `punch-excision` | 冰錐型疤 (Ice Pick), 箱型疤 (Boxcar) |
| `microneedling` | 微針創傷刺激修復 | `microneedling`, `prp-microneedling` | 凹疤, 毛孔 |
| `chemical-peel` | 酸類換膚 | `salicylic-acid-peel`, `glycolic-acid-peel`, `tca-peel` | 痘痘, 痘印, 暗沉 |
| `neuromodulator` | 肉毒桿菌素放鬆肌肉 | `botox` | 動態紋, 咬肌, 控油 (micro-botox) |
| `dermal-filler` | 玻尿酸填補 | `ha-filler` | 凹陷, 深層凹疤 |
| `skin-booster` | 注射保濕或修復成分 | `profhilo`, `rejuran` | 肌理, 保濕, 細紋 |
| `biostimulator` | 刺激自體膠原 | `sculptra` | 凹陷, 膚質 |
| `other` | 上表以外 | 依療程英文名 | - |

類型與適應症是通則摘要, 個人療程選擇與參數以醫師評估為準.

## 單一事實來源 (Single Source of Truth)

| 資訊 | 擁有者 |
| :--- | :--- |
| 產品成分, 功能, 用法, 使用心得 | `pkg/skincare/products/<category>/<brand>_<product_name>.html` |
| 療程原理, 適應症, 恢復期, 術前術後禁忌, 每次療程紀錄 | `pkg/skincare/medical-aesthetics/<procedure>.html` |
| 成分定義, 作用, 濃度, 注意事項 | `pkg/skincare/ingredients/<ingredient>.html` (檔名為 INCI 小寫 kebab-case, 同家族合併, 例如 `retinoids.html`) |
| 機制與知識 (皮膚生理, 光生物學, 療程邏輯) | `pkg/skincare/concepts/<concept>.html` |
| 彩妝與眼妝教學 (部位畫法, 臉型/眼型微調, 防暈補救, 選購與上妝手法) | `pkg/skincare/makeup/<guide>.html` |
| 診所治療計劃, 報價對照與交叉驗證 | `pkg/skincare/plans/<plan>.html` |
| 保養流程框架 (步驟類型, 一週輪替) | `pkg/skincare/concepts/routine.html` |
| 膚況, 現行 routine 的具體產品, 跨產品比較, 成分對照, 衝突規則 | `pkg/skincare/index.html` |
| 分類索引, 搜尋篩選與數量統計 | `pkg/skincare/index.html` |

README 只放摘要與連結, 細節一律寫在產品檔; 產品檔改了, 同一輪更新 README 對應的列與 `index.html`.

### HTML 版型與索引慣例 (HTML Format & Index Conventions)

- 所有頁面皆為獨立靜態 HTML (`lang="zh-Hant"`, `<meta name="referrer" content="no-referrer">`), 使用相同的 warm-paper editorial CSS 與圖片燈箱 (`lightbox`) 腳本; 非 `index.html` 子頁的 `<footer>` 標註 `created time: YYYY-MM-DD`.
- `products/<category>/` 使用 [assets/template/product.html](assets/template/product.html); `medical-aesthetics/` 使用 [assets/template/procedure.html](assets/template/procedure.html).
- `ingredients/`, `concepts/`, `makeup/`, `plans/` 沿用同套 HTML 外殼 (層級較 `products/` 少一層, favicon 與 `Portfolio` 連結為 `../../../`, `Skincare` 連結為 `../index.html`, 頂列只放 breadcrumb 不放右側 pill 連結, `.doc-meta` badge 分別為 `Ingredients (成分百科)`, `Concepts (皮膚與實戰觀念)`, `Makeup Guides (彩妝與眼妝教學)`, `Plans (診所治療計劃)`).
- 更新 `pkg/skincare/index.html` 時同步維護（各區依建立日期由新到舊排序，不在 `index.html` 頁面上顯示日期）:
  - 產品 / 成分 / 療程: inline `<script>` 內的 `docs` JSON 陣列 (`rel_html`, `cat`, `title`, `status`, `summary`, `thumb`, `created`), `#cat-filters` 按鈕數量, `#status-filters` 按鈕數量, 以及 `<footer>` 總數.
  - 彩妝教學 (`makeup/`): `Makeup Guides` 的 `.doc-grid` 卡片（附 `data-created="YYYY-MM-DD"`）與標題徽章數量, 以及 `<footer>`.
  - 觀念 (`concepts/`): `Concepts & Guides` 的 `.doc-grid` 卡片（附 `data-created="YYYY-MM-DD"`）與標題徽章數量, 以及 `<footer>`.
  - 治療計劃 (`plans/`): `Treatment Plans` 表格列（附 `data-created="YYYY-MM-DD"`）與標題徽章數量, 以及 `<footer>`.

## 個人資訊檢查 (Profile Gate)

每次叫用, 進入比較, 推薦或醫美建議前先執行:

1. 讀 README 的 `膚況檔案`, 找出本次需要但仍是 `待補`, 或距來源日期超過 6 個月 (或使用者提到季節, 居住地, 用藥改變) 的欄位.
2. 有缺就用 [pkg/skincare/concepts/skin-questionnaire.html](../../../pkg/skincare/concepts/skin-questionnaire.html) 做 grill-me 式追問: 只問缺的題目, 一輪最多 4 題, 用 `AskUserQuestion` 出選項 (沒有就列編號請使用者回覆), 逐輪問到沒有缺漏. `grill-me` 設了 `disable-model-invocation`, 不能由模型叫用, 所以照它的精神直接問.
3. 答案寫回 `膚況檔案`, 標 `來源: YYYY-MM-DD 膚況問卷`; 使用者答 `建議` 時, 給出的建議標 `推論`.
4. 同一輪把 3-5 行摘要寫進 [p-shuk agent](/Users/shuk/projects/default/.agents/agents/p-shuk.md) 的 `膚況摘要`, 只寫結論並連回 README.

## 模式 (Modes)

### A. 記錄產品 (Record)

1. 從使用者給的資訊 (品名, 照片, 成分表, 購買連結) 整理產品. 缺少的欄位留 `待補`, 不自行猜測.
2. 使用者只給品名時, 可用 `WebSearch` 查官方成分表與宣稱功能; 查到的內容在產品檔標註 `來源: <URL> (<查詢日期>)`. 查不到就留 `待補`.
3. 先用 `ls pkg/skincare/products/<category>/` 確認沒有同產品檔; 已存在就更新, 不另建.
4. 以 [assets/template/product.html](assets/template/product.html) 建立或更新產品 HTML 檔; 若有實拍照片, 存進 `pkg/skincare/assets/products/` 並取消註解 `.photo-grid` (`../../assets/products/<filename>`).
5. 更新 [pkg/skincare/index.html](../../../pkg/skincare/index.html) (產品總覽列, 類別比較表, 成分對照表, `docs` 陣列, 篩選計數與 `<footer>`; 若使用狀態為 `使用中`, 同步調整 routine).

### B. 記錄使用心得 (Log Experience)

- 在產品檔的 `使用紀錄` 追加一列 `YYYY-MM-DD | 觀察 | 判斷`, 例如出現刺痛, 爆痘, 改善.
- 狀態改變 (用完, 停用, 回購) 時更新產品檔的 `狀態`, README 總覽與 `index.html` (`docs` 狀態與 `#status-filters` 計數).
- 出現不良反應時, 把疑似成分寫進 README 的 `膚況檔案 > 不耐受成分`, 並註明是 `確認` 或 `疑似`.

### B1. 記錄醫美療程 (Record Procedure)

1. 以 [assets/template/procedure.html](assets/template/procedure.html) 建立或更新療程 HTML 檔; 每做一次在 `療程紀錄` 追加一列 (日期, 診所, 醫師, 參數, 價格, 恢復狀況).
2. 術前術後禁忌 (例如停用 Retinoids 或酸類的天數) 以醫師或診所指示為準, 寫在療程檔並註明出處; 使用者沒給就留 `待補`, 不自行填天數.
3. 更新 [pkg/skincare/index.html](../../../pkg/skincare/index.html) 的 `醫美紀錄` 表, `docs` 陣列, 篩選計數與 `<footer>`; 療程期間需要暫停的產品同步標在 `現行 Routine` 下方.

### B2. 記錄成分知識 (Record Ingredient)

- 使用者提供成分說明時, 寫入或合併到 `pkg/skincare/ingredients/<ingredient>.html`, 結構固定為 `一句話定義`, `核心作用`, `搭配`, `注意事項`, `來源 (Sources)`.
- 成分之間的搭配結論同步到 README 的 `成分衝突規則`, 成分檔只連結過去.
- 新增成分檔時同步更新 `pkg/skincare/index.html` (`docs` 陣列設 `cat: "ingredients"`, `status: ""`, 並更新 `Ingredients` 與 `知識 / 框架` 計數).

### B3. 記錄概念知識 (Record Concept)

- 不屬於單一成分或單一產品的知識 (皮膚生理, 光生物學, 療程邏輯, 彩妝選購, 上妝手法) 寫入 `pkg/skincare/concepts/<concept>.html`, 結構為 `一句話定義`, `機制`, `對保養的意義` 或 `實戰策略`, `來源 (Sources)`.
- 概念推導出的操作規則 (評估週期, 防曬標準) 同步到 README 的 `保養原則`, 概念檔只連結過去.
- 新增概念檔時同步更新 `pkg/skincare/index.html` 的 `Concepts & Guides` 區塊與 `<footer>` 計數.

### B4. 記錄診所治療計劃 (Record Plan)

- 診所諮詢方案, 分期計畫, 報價單與交叉驗證寫入 `pkg/skincare/plans/<plan>.html` (若有獨立驗證檔可設 `<plan>-verification.html`).
- 諮詢筆記或報價單圖片存進 `pkg/skincare/assets/<plan>/`, 在計劃頁以 `../assets/<plan>/<filename>` (`.single-photo` 或 `.photo-grid`) 引用.
- 同步更新 `pkg/skincare/index.html` 的 `Treatment Plans` 表格, `醫美紀錄` 表 (標註 `consultation-plan`) 與 `<footer>` 計數.

### C. 比較與查詢 (Compare)

- 回答"哪瓶比較適合 X", "這兩瓶差在哪" 時, 只讀 README 與相關產品檔, 以表格比較: 主要成分, 質地, 功能, 價格每 ml, 使用心得.
- 彩妝比較加上色號 (shade), 妝效 (finish: matte / dewy / satin), 持妝度, 是否致痘 (non-comedogenic).
- 成分搭配問題 ("A 跟 B 可以一起用嗎") 依 README 的 `成分衝突規則` 判斷, 規則沒涵蓋就標 `推論` 並說明依據.

### D. 推薦 (Recommend)

依序執行, 每一步的結論都寫進輸出:

1. `釐清需求`: 目標膚況問題 (乾燥, 出油, 痘痘, 毛孔, 暗沉, 細紋, 敏感), 使用時段 (AM/PM), 預算. 需求不明時先問, 有 `AskUserQuestion` 就用它出選項; 膚況缺漏已由 `個人資訊檢查` 處理.
2. `先用現有庫存`: 從 README 找出已擁有且能處理這個需求的產品, 能解決就不推薦新品.
3. `找出缺口`: 現有 routine 缺哪個步驟或哪類成分.
4. `建議成分`: 列出對應的有效成分與建議濃度範圍, 排除 README 中的不耐受成分, 並檢查與現行 routine 的衝突.
5. `具體產品候選`: 需要新品時才用 `WebSearch` 查 2-3 個候選, 每個附來源 URL, 查詢日期與價格; 價格與上市狀態無法確認就直說.
6. `導入方式`: 新品先做局部測試 (patch test, 耳後或下顎連續 3 天), 一次只導入一個新品, 間隔至少 2 週再加下一個, 才能辨別誰造成反應.

醫美推薦只列適應症相符的療程選項, 原理, 恢復期與價格區間 (附來源); 療程選擇與參數一律建議與醫師討論, 不給療程參數.

推薦輸出格式:

```markdown
需求: <膚況問題> / <時段> / <預算>
現有可用: <產品檔連結, 或 "無">
缺口: <步驟或成分>
建議成分: <成分 (濃度)>, ...
候選產品: | 產品 | 主要成分 | 價格 | 來源 |
衝突檢查: <與現行 routine 的衝突, 或 "無">
導入方式: <patch test 與時程>
```

## 規則 (Rules)

- 只依產品檔, README 與查到的來源陳述事實; 個人膚況推論標 `推論`.
- 醫美療程的適應症, 療程數與參數以醫師評估為準; 本技能只記錄與整理資訊.
- 醫療問題 (持續紅腫, 化膿, 處方藥副作用, 疑似過敏) 建議就醫, 不以保養品取代診斷; 皮膚以外的就診, 用藥與檢驗記錄交給 [medical](/Users/shuk/projects/default/.agents/skills/medical/SKILL.md).
- 成分以 INCI 名稱記錄, 首次出現附中文俗名, 例如 `Niacinamide (菸鹼醯胺)`.
- 個人膚況, 產品與療程紀錄屬私人資料, 不發布為 artifact 或外部連結.
