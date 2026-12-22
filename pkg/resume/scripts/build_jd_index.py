#!/usr/bin/env python3
"""Generate pkg/resume/jd/index.html: JD library table with filters and status picker."""
import html
import json
import re
from pathlib import Path

JD = Path(__file__).resolve().parent.parent / "jd"
ICON = {
    "not_applied": "⬜",
    "shortlisted": "⭐",
    "applied": "📤",
    "screening": "🔎",
    "interviewing": "🗣️",
    "offer": "🎉",
    "rejected": "❌",
    "withdrawn": "↩️",
    "closed": "🔒",
}
STATUS_LABEL = {
    "not_applied": "未投遞",
    "shortlisted": "候選",
    "applied": "已投遞",
    "screening": "履歷篩選",
    "interviewing": "面試中",
    "offer": "錄取",
    "rejected": "婉拒",
    "withdrawn": "撤回",
    "closed": "已關閉",
}

COMPANY_CATEGORY = {
    "apple": "科技巨頭 / 雲端與平台",
    "amazon": "科技巨頭 / 雲端與平台",
    "bytedance": "科技巨頭 / 雲端與平台",
    "google": "科技巨頭 / 雲端與平台",
    "meta": "科技巨頭 / 雲端與平台",
    "microsoft": "科技巨頭 / 雲端與平台",
    "rakuten": "科技巨頭 / 雲端與平台",
    "sea": "科技巨頭 / 雲端與平台",
    "tencent": "科技巨頭 / 雲端與平台",
    "tiktok": "科技巨頭 / 雲端與平台",
    "anthropic": "AI / 資料平台與企業 SaaS",
    "autodesk": "AI / 資料平台與企業 SaaS",
    "databricks": "AI / 資料平台與企業 SaaS",
    "cloudera": "AI / 資料平台與企業 SaaS",
    "openai": "AI / 資料平台與企業 SaaS",
    "redhat": "AI / 資料平台與企業 SaaS",
    "revenuecat": "AI / 資料平台與企業 SaaS",
    "shield": "AI / 資料平台與企業 SaaS",
    "snowflake": "AI / 資料平台與企業 SaaS",
    "supabase": "AI / 資料平台與企業 SaaS",
    "workato": "AI / 資料平台與企業 SaaS",
    "zscaler": "AI / 資料平台與企業 SaaS",
    "adyen": "金融科技與跨境支付",
    "airwallex": "金融科技與跨境支付",
    "mastercard": "金融科技與跨境支付",
    "payermax": "金融科技與跨境支付",
    "straitsx": "金融科技與跨境支付",
    "stripe": "金融科技與跨境支付",
    "thunes": "金融科技與跨境支付",
    "visa": "金融科技與跨境支付",
    "wise": "金融科技與跨境支付",
    "youtrip": "金融科技與跨境支付",
    "citibank": "商業與投資銀行 / 券商",
    "dbs": "商業與投資銀行 / 券商",
    "jpmorgan_chase": "商業與投資銀行 / 券商",
    "longbridge": "商業與投資銀行 / 券商",
    "societe_generale": "商業與投資銀行 / 券商",
    "standard_chartered": "商業與投資銀行 / 券商",
    "drw": "量化與高頻交易",
    "jump_trading": "量化與高頻交易",
    "squarepoint_capital": "量化與高頻交易",
    "tower_research": "量化與高頻交易",
    "balyasny": "量化與高頻交易",
    "citadel": "量化與高頻交易",
    "citadel_securities": "量化與高頻交易",
    "hudson_river_trading": "量化與高頻交易",
    "jane_street": "量化與高頻交易",
    "millennium": "量化與高頻交易",
    "optiver": "量化與高頻交易",
    "point72": "量化與高頻交易",
    "qrt": "量化與高頻交易",
    "virtu_financial": "量化與高頻交易",
    "worldquant": "量化與高頻交易",
    "binance": "Web3 與加密貨幣",
    "carharbor": "Web3 與加密貨幣",
    "coinbase": "Web3 與加密貨幣",
    "okx": "Web3 與加密貨幣",
    "agoda": "電商 / 旅遊與超級應用",
    "cettire": "電商 / 旅遊與超級應用",
    "coupang": "電商 / 旅遊與超級應用",
    "foodpanda": "電商 / 旅遊與超級應用",
    "grab": "電商 / 旅遊與超級應用",
    "shopify": "電商 / 旅遊與超級應用",
    "ambiq": "半導體 / 硬體 / 交通與能源",
    "dell": "半導體 / 硬體 / 交通與能源",
    "flo_energy": "半導體 / 硬體 / 交通與能源",
    "keysight": "半導體 / 硬體 / 交通與能源",
    "motional": "半導體 / 硬體 / 交通與能源",
    "nvidia": "半導體 / 硬體 / 交通與能源",
    "singapore_airlines": "半導體 / 硬體 / 交通與能源",
    "st_engineering": "半導體 / 硬體 / 交通與能源",
    "tsmc": "半導體 / 硬體 / 交通與能源",
    "govtech": "政府 / 學術與技術顧問",
    "monetary_authority_of_singapore": "政府 / 學術與技術顧問",
    "nus": "政府 / 學術與技術顧問",
    "ogp": "政府 / 學術與技術顧問",
    "ntt": "政府 / 學術與技術顧問",
    "thoughtworks": "政府 / 學術與技術顧問",
    "airtasker": "電商 / 旅遊與超級應用",
    "block": "金融科技與跨境支付",
    "bright_data": "AI / 資料平台與企業 SaaS",
    "canva": "AI / 資料平台與企業 SaaS",
    "commonwealth_bank": "商業與投資銀行 / 券商",
    "eatclub": "電商 / 旅遊與超級應用",
    "elastic": "AI / 資料平台與企業 SaaS",
    "immutable": "Web3 與加密貨幣",
    "macquarie": "商業與投資銀行 / 券商",
    "megaport": "AI / 資料平台與企業 SaaS",
    "medallion": "AI / 資料平台與企業 SaaS",
    "mitti": "AI / 資料平台與企業 SaaS",
    "mongodb": "AI / 資料平台與企業 SaaS",
    "oracle": "科技巨頭 / 雲端與平台",
    "rea_group": "電商 / 旅遊與超級應用",
    "ripple": "Web3 與加密貨幣",
    "tyro": "金融科技與跨境支付",
    "westpac": "商業與投資銀行 / 券商",
    "xero": "金融科技與跨境支付",
    "zip": "金融科技與跨境支付",
}

COMPANY_INFO = {
    "adyen": "【商業邏輯】Adyen 是全球企業級單一支付基礎設施，主打不做拼裝收購、以一套自建全棧系統貫穿前端閘道 (Gateway)、風險控管、當地收單行牌照與資金結算，向商戶收取交易額抽成 (Take Rate) 與處理費，客戶規模越大、跨國通道越多則邊際毛利越高。【目前主力】目前核心聚焦全球全通路支付 (Unified Commerce, 整合線上電商與線下 POS 終端機)、平台型客戶嵌入式金融 (Adyen for Platforms, 含發卡與商戶融資)、即時風控模型 (RevenueProtect) 以及高可用分散式交易帳本架構，工程重點在極低延遲、零停機升級與多區域合規。【市場定位】主要服務 Uber、Spotify、Microsoft、SHEIN 等跨國大型企業，市場橫跨歐洲、北美、拉美與亞太；新加坡是 APAC 區域技術與商務樞紐，負責東南亞與亞太本地支付通道擴展與企業交付。",
    "agoda": "【商業邏輯】Agoda 為 Booking Holdings 旗下線上旅遊平台 (OTA)，採代理抽佣 (Agency) 與預付價差 (Merchant) 雙軌模式，連結全球飯店、民宿與機票供應商，透過龐大搜尋流量與轉換率最佳化賺取訂房佣金，並以數據驅動的會員回購降低獲客成本。【目前主力】技術主力在於超高併發搜尋比價引擎、動態定價與庫存快取、個人化排序模型、即時多語系客服與 GenAI 旅遊規劃應用，以及支撐全球數十個資料中心與微服務的內部雲平台與基礎設施自動化。【市場定位】市場以亞太 (東南亞、日韓、台灣) 為核心大本營並覆蓋歐美全球，在亞太 OTA 市佔居領先地位；曼谷與新加坡為主要研發重心，新加坡團隊特別聚焦核心平台架構、資料科學與 AI 工程。",
    "airwallex": "【商業邏輯】Airwallex 建置跨國企業數位金融基礎設施，商業模式結合外匯換匯點差 (FX Spread)、全球跨境收單抽成、企業卡發卡清算分潤 (Interchange) 與費用管理 SaaS 訂閱費，靠自建各國本地銀行清算網路繞過傳統 SWIFT 高成本與延遲。【目前主力】目前主力產品線包括多幣別全球帳戶 (Global Accounts)、Global Payments 與 Payouts 網路、Spend 企業卡與費用/帳單自動化、Billing 訂閱計費引擎，以及近期重點投入的財務 AI 助手 (Kai) 與發卡核心平台 (Issuing Platform)。【市場定位】目標客群涵蓋跨境電商、SaaS 與跨國新創，市場橫跨亞太、歐洲與北美；新加坡是公司全球金融牌照核心與重點研發基地之一，工程職缺多集中於高併發 Java/Kotlin/Go 分散式交易系統與雲端基建。",
    "amazon": "【商業邏輯】AWS (Amazon Web Services) 是全球公有雲龍頭，透過運算 (EC2)、儲存 (S3)、資料庫與 AI/ML 算力的按量計費 (Pay-as-you-go) 與企業長期承諾合約 (EDP) 變現，藉由規模經濟持續壓低單位硬體成本並以高黏著度生態鎖定企業客戶。【目前主力】目前主力除了核心雲原生與無伺服器基建，更全力推進生成式 AI 堆疊 (Amazon Bedrock、SageMaker、自研晶片 Trainium/Inferentia) 與 Forward Deployed Engineering，派駐架構師深入企業現場協助 AI 代理與混合雲現代化落地。【市場定位】服務從新創到 Fortune 500 與公部門的全球客戶；新加坡為 AWS 東南亞與 ASEAN 區域總部及重要資料中心樞紐，大量承接區域銀行、電信與政府雲端轉型及 AI 導入專案。",
    "ambiq": "【商業邏輯】Ambiq 是專注超低功耗運算的無晶圓廠 (Fabless) 半導體設計公司，透過獨特的 SPOT (Sub-threshold Power Optimized Technology) 專利技術讓晶片在極低電壓下運行，靠銷售高能效微控制器 (MCU) 與系統單晶片 (SoC) 給終端品牌商獲利。【目前主力】目前主力為 Apollo 系列超低功耗 SoC，結合邊緣人工智慧 (Edge AI) 推論加速，讓智慧手錶、健康追蹤器、助聽器與工業感測器能在極小電池容量下長時間執行語音與感測器融合演算法。【市場定位】市場面向全球穿戴式裝置、醫療感測與智慧家庭製造商，與傳統高功耗處理器形成差異化護城河；新加坡設有關鍵研發與類比/數位 IC 設計團隊，連結亞洲半導體供應鏈。",
    "anthropic": "【商業邏輯】Anthropic 是以 AI 安全與對齊 (Constitutional AI) 為核心的基礎模型公司，透過 Claude API 按 token 用量計費、Claude Pro/Team/Enterprise 訂閱授權，以及與 AWS Bedrock、Google Cloud Vertex AI 深度雲端分銷合作變現。【目前主力】目前全力推進 Claude 系列前沿模型的推理、程式開發 (Claude Code) 與長上下文代理 (Agentic Workflows) 能力，同時建置 Applied AI / Technical Success 團隊，協助大型企業克服資料安全、評估基準與生產系統整合門檻。【市場定位】主要客戶為北美、歐洲與亞太的高合規需求企業 (金融、軟體、生醫、電信)；亞太區域正以新加坡與東京為橋頭堡加速企業客戶拓展。",
    "apple": "【商業邏輯】Apple 以垂直整合的軟硬體與服務生態系為核心，透過高毛利消費性硬體 (iPhone、Mac、穿戴裝置) 作為入口，再透過 App Store 抽成、Apple Pay、iCloud 與媒體訂閱等高利潤服務營收放大終身價值。【目前主力】軟體與企業端主力涵蓋 Apple Store Online 全球電商與零售系統、IS&T 企業內部與財會自動化平台、B2B 供應鏈夥伴整合與高可用 SRE，以及 Apple Intelligence / Core Intelligence 等裝置端與雲端 AI 基礎設施。【市場定位】定位全球高階消費科技與企業生態領導者；新加坡為 Apple 在亞太最重要的營運、電商、供應鏈整合與工程基地之一，同時承接大量東南亞與大中華區技術營運。",
    "autodesk": "【商業邏輯】Autodesk 是全球工程、建築與媒體設計軟體 (CAD/BIM) 領導者，已全面轉型 SaaS 訂閱制，透過 AutoCAD、Revit、Maya 與 Fusion 等專業軟體年約與雲端協作平台 (Autodesk Construction Cloud) 創造高續約率經常性收入。【目前主力】目前核心方向為將桌面端重型 3D/CAD 工具雲端化與串流化 (Streaming Platform)、打造統一資料平台 (Autodesk Platform Services) 及導入生成式設計與 AI 輔助建模，對高吞吐即時串流與低延遲雲端渲染需求高。【市場定位】市場涵蓋全球建築營造 (AEC)、製造業與影視特效產業；新加坡為亞太區技術與串流平台研發據點之一。",
    "binance": "【商業邏輯】Binance 是全球交易量最大的加密貨幣交易所，商業模式主要來自現貨與永續合約的交易手續費 (Maker/Taker Fee)、法幣出入金、質押與機構託管服務，靠極高流動性與深度買賣盤形成雙邊網路效應。【目前主力】工程主力集中於極高併發撮合引擎、多鏈錢包與冷熱分離託管架構、即時風控與反洗錢監控，以及近年大幅強化的開發者體驗 (Developer Experience)、供應鏈安全 (Supply Chain Security) 與零信任基礎設施合規。【市場定位】服務全球散戶與機構量化交易者 (排除特定受限司法管轄區)，近年積極在各地取得合規牌照，新加坡與亞太保有重要資安、基礎設施與產品研發人才。",
    "bytedance": "【商業邏輯】ByteDance 以演算法推薦與雙邊內容生態為核心，透過短影音平台 (TikTok / 抖音) 的數位廣告精準投放與直播/電商抽成變現，並將內部的推薦、影音處理與大規模基礎設施能力產品化對外輸出 (BytePlus / 火山引擎)。【目前主力】工程主力包含超大規模推薦系統、分散式資料儲存與跨區域合規遷移、高併發支付與錢包系統 (支援萬至百萬級 QPS)、多雲基礎設施與信任安全 (Trust & Safety) 風控架構，強調極致的容量規劃與 99.99% 可用性。【市場定位】產品遍及全球 150 餘國，在數位內容與社群電商與 Meta、Google 正面競爭；新加坡是 ByteDance 最重要的國際研發雙總部之一，承擔全球架構、資安與支付核心開發。",
    "carharbor": "【商業邏輯】CarHarbor 結合汽車交易市場與 Web3 數位資產機制，透過線上車輛買賣撮合抽成、金融與保險導流，以及基於區塊鏈的車籍/交易憑證與代幣化服務變現，試圖提升二手車與跨境車市的交易透明度。【目前主力】目前核心研發為跨前端、後端與 Web3 智能合約整合的全棧交易平台，需要兼顧一般用戶順暢的 Web2 體驗與鏈上資產結算的一致性。【市場定位】屬於垂直領域新創平台，主要面向東南亞數位化程度高的汽車與 Web3 交集客群，團隊規模精簡、偏重多面手 Technical Lead 主導交付。",
    "cettire": "【商業邏輯】Cettire 是澳洲起家的全球線上精品時尚電商，採用無實體庫存的直運 (Drop-shipping) 與供應鏈聚合模式，直接對接全球數百家精品買手店與品牌庫存，賺取商品價差並大幅降低倉儲與折舊風險。【目前主力】技術核心在於即時同步數百萬級 SKU 庫存與價格、高轉換率電商結帳與多幣別支付路由、自動化物流履約追蹤，以及防詐欺與個人化搜尋推薦。【市場定位】主打歐美、亞太與中東的高消費力精品網購客群，近年快速擴張新加坡與亞太工程團隊以支撐國際訂單成長與系統重構。",
    "citibank": "【商業邏輯】Citibank 為全球覆蓋最廣的跨國商業與投資銀行之一，核心利潤來自跨國企業資金管理 (TTS, Treasury and Trade Solutions)、外匯與固定收益交易、財富管理與消費金融利差及手續費。【目前主力】目前技術投資集中在機構級跨境即時清算平台、核心銀行微服務現代化、資料湖與監理合規自動化，以及高可用交易系統的雲原生遷移與資安強化。【市場定位】以服務跨國 500 大企業、金融機構與高資產客戶為最強護城河，網路遍及近百個國家；新加坡是 Citi 在亞太最重要的數位銀行與機構金融科技研發中心。",
    "coinbase": "【商業邏輯】Coinbase 是美國上市的加密貨幣交易所與金融服務平台，商業模式來自交易手續費、穩定幣與訂閱等服務收入。【目前主力】提供現貨與衍生品交易、託管、穩定幣 (USDC 生態)、Base 鏈與開發者平台，近年擴展股票、衍生品與預測市場。【市場定位】受監管的主流加密金融平台，工程採 remote-first，在新加坡等地設有遠端職缺。",
    "coupang": "【商業邏輯】Coupang 是韓國最大電商平台，模仿並強化 Amazon 模式，結合自營零售買斷價差、第三方平台抽成、Rocket Wow 付費會員與站內廣告變現，以自建端到端冷鏈與隔日達物流網路建立極高履約壁壘。【目前主力】技術主力涵蓋高併發電商搜尋與推薦、動態定價與庫存預測、自動化倉儲調度系統，以及 Coupang Pay / Eats 等金融與外送延伸生態，高度重視系統彈性與成本效率。【市場定位】在韓國電商市佔穩居第一，近年積極擴張台灣「火箭速配」市場並於新加坡、台北、西雅圖與首爾建立跨國研發據點。",
    "databricks": "【商業邏輯】Databricks 開創「湖倉一體 (Data Lakehouse)」架構，商業模式以雲端平台運算與儲存用量 (DBU) 計費為主，協助企業把分散的資料倉儲與資料湖整合在同一套開放格式上進行 BI 與 AI 訓練，降低重複搬運成本。【目前主力】目前核心產品為 Unity Catalog 資料治理、Delta Lake、Serverless Spark/SQL 引擎以及 Mosaic AI 企業級模型微調與 RAG 代理平台，全力搶攻企業資料與 GenAI 基礎設施預算。【市場定位】市場面向全球中大型企業資料與 ML 團隊，在雲端資料平台與 Snowflake 形成雙強競爭；新加坡為 APAC 商業擴張與企業解決方案架構 (SA) 重鎮。",
    "cloudera": "【商業邏輯】Cloudera 是企業級資料平台公司，商業模式來自 Cloudera Data Platform 的訂閱與支援服務。【目前主力】以開源 Hadoop 生態為基礎的混合雲資料平台，涵蓋資料工程、資料倉儲、機器學習與資料治理。【市場定位】大型企業與地端 / 混合雲資料平台供應商，在新加坡設有遠端職缺。",
    "dbs": "【商業邏輯】DBS (星展銀行) 為東南亞資產規模最大商業銀行，透過企業與個人存放款利差、財富管理佣金、信用卡與跨境匯款手續費獲利，並因領先同業完成核心系統數位化而擁有極佳的成本收入比。【目前主力】目前技術重心在雲原生微服務與 Kubernetes 平台、即時支付網路 (PayNow / 跨境連結)、AI 驅動的個人化理財與反洗錢偵測，以及高可用數位銀行 App 體驗。【市場定位】深耕新加坡、香港、台灣、印度與印尼六大核心市場，在新加坡零售與企業數位金融具壓倒性優勢；總部與主體工程團隊設於新加坡。",
    "dell": "【商業邏輯】Dell Technologies 是全球企業級 IT 基礎設施與個人電腦巨頭，商業模式結合伺服器 (PowerEdge)、儲存設備 (PowerStore)、網路設備銷售，以及高毛利的專業部署與長期維運支援合約 (APEX 訂閱制)。【目前主力】目前最大成長引擎來自超大規模 AI 資料中心與 GPU 叢集基礎設施 (AI Factory)，包含高密度液冷伺服器架構、高速網路互連與企業級私有 AI 雲解決方案設計與交付。【市場定位】服務全球雲端服務商 (CSP)、電信商與大型企業；亞太與新加坡團隊主責大型資料中心方案架構師與企業級系統整合。",
    "drw": "【商業邏輯】DRW 成立於芝加哥，是全球頂尖的多元化自營交易與做市商 (Proprietary Trading)，不使用外部客戶資金，純粹透過自有資本在全球期貨、選擇權、固定收益、外匯與加密資產市場提供流動性與捕捉定價偏差獲利。【目前主力】工程主力集中於微秒至奈秒級的超低延遲交易系統、FPGA 硬體加速、高效能市場資料派發 (Market Data Feed) 與即時部位風控基礎設施，極度重視確定性效能與系統穩定度。【市場定位】在芝加哥、倫敦、新加坡與蒙特婁設有核心交易與工程辦公室；新加坡是亞太期貨、商品與數位資產交易的關鍵研發基地。",
    "flo_energy": "【商業邏輯】Flo Energy 是科技驅動的再生能源零售商，商業模式為向再生能源發電廠採購綠電與憑證，再透過數位化平台以更優價格與靈活合約轉售給商業與家庭用戶，靠批發與零售電價管理及能源最佳化賺取利差。【目前主力】技術主力在於智慧電錶數據即時處理、自動化電力需求預測與競價交易系統、多方案計費與帳務引擎，以及面向 B2B/B2C 用戶的用電分析平台。【市場定位】屬於新興綠色能源科技 (CleanTech) 業者，以新加坡為總部並逐步拓展澳洲與亞太開放電力市場。",
    "foodpanda": "【商業邏輯】foodpanda 為 Delivery Hero 旗下亞太即時外送平台，採三邊市場模式 (消費者、餐廳/生鮮商戶、外送員)，主要透過餐廳訂單佣金、外送服務費、站內廣告排名與 pandapro 訂閱會員變現，核心指標在訂單密度與單均配送成本。【目前主力】技術主力集中在即時地理空間派單與路徑最佳化、動態定價與預計送達時間 (ETA) 模型、生鮮雜貨 (pandamart) 庫存與高併發結帳系統。【市場定位】服務新加坡、台灣、香港、泰國、馬來西亞等亞太十餘個市場；新加坡是其區域總部與主要產品工程中心。",
    "google": "【商業邏輯】Google 以全球搜尋與 YouTube 數位廣告生態系為現金牛，同時透過 Google Cloud 企業訂閱與算力計費、Google Play 抽成、Google Pay 金融生態與硬體產品構建多元護城河。【目前主力】目前技術與招募主力集中在 Google Cloud AI/ML 與 TPU/GPU 基礎設施、GKE 企業雲現代化、Forward Deployed GenAI 顧問工程，以及 Google Pay 支付成長、卡片代碼化與消費金融基礎系統。【市場定位】服務全球消費與企業市場；新加坡是 APAC 總部與 Google Pay、Cloud 研發樞紐，台灣則擁有全球規模數一數二的硬體、系統軟體與 Cloud Diagnostics 工程中心。",
    "govtech": "【商業邏輯】GovTech (新加坡政府科技局) 是直屬總理公署的法定機構，不以商業營利為目的，經費來自政府預算與跨部會數位轉型專案，核心價值在於以標準化數位基建降低全政府營運成本並提升公民服務效率。【目前主力】目前維運並持續演進新加坡國家級數位基礎設施，包括 Singpass 數位身分認證、Corppass、MyInfo 資料授權、政府商業雲 (GCC) 與網路安全偵測防禦平台，極度重視資安合規與全國級高可用性。【市場定位】專注服務新加坡 500 多萬居民、數十萬企業與上百個政府機關，是全球數位政府工程水準的標竿組織之一。",
    "grab": "【商業邏輯】Grab 是東南亞最大超級應用 (SuperApp)，透過叫車與外送交易抽成建立高頻流量入口，再導流至高毛利的金融服務 (GrabPay、GXS 數位銀行、小額信貸與保險) 與企業端廣告，形成跨業務的雙邊網路飛輪。【目前主力】技術主力分為兩大支柱: 一是支撐數百萬即時訂單的核心交易平台 (Transaction Platform)、FundsCore 帳務清算與對帳平台；二是反濫用 (Anti-Abuse)、資安工程與共享底層框架 (FLIP)，強調高併發與資金零差錯。【市場定位】深耕新加坡、印尼、馬來西亞、泰國、越南、菲律賓等東南亞八國；新加坡為全球總部與最高階核心系統研發基地。",
    "jpmorgan_chase": "【商業邏輯】JPMorganChase 是全球資產與市值最大的跨國銀行，透過投資銀行承銷併購、機構市場交易做市、商業銀行企業金流 (Payments) 與資產財富管理賺取利差與手續費，每年投入逾百億美元於科技研發。【目前主力】技術主力集中於大型機構交易後清算 (Post-Trade Technology)、財富管理系統、雲原生企業基礎設施與生產自動化平台 (EPAS)，以及大規模資安與合規控制軟體。【市場定位】服務全球主權基金、跨國企業與高淨值客戶，在歐美與亞太皆具領導地位；新加坡為其在東南亞與亞太最重要的銀行科技與基礎設施研發中心之一。",
    "jump_trading": "【商業邏輯】Jump Trading Group 是全球極具神祕感與技術實力的高頻交易與量化研究公司，純以自有資金進行自動化做市與統計套利，利潤直接取決於策略預測準確度與系統執行的極致速度。【目前主力】工程主力包含超低延遲核心開發 (Core Development, 極致最佳化的 C++/網路堆疊)、跨洲際微波與光纖交易基礎設施，以及高穩定度的即時交易 SRE 與海量歷史 tick 資料運算平台。【市場定位】總部設於芝加哥，於紐約、倫敦、新加坡、阿姆斯特丹與上海設有據點；新加坡是亞太期貨、外匯與數位資產交易技術的核心基地。",
    "keysight": "【商業邏輯】Keysight Technologies (是德科技) 為電子設計與量測儀器全球龍頭，透過高精密硬體示波器、網路分析儀與高毛利的 EDA 設計模擬軟體授權、校準維修服務獲利，是通訊與半導體研發的上游「賣鏟人」。【目前主力】目前技術投資聚焦 5G/6G 通訊協定測試、資料中心 800G/1.6T 高速光電互連、電動車電源測試以及自動化測試軟體平台與雲端化測試管理。【市場定位】客戶遍及全球半導體大廠、雲端資料中心業者、航太國防與車廠；在新加坡與馬來西亞設有重要的亞太研發與製造營運據點。",
    "longbridge": "【商業邏輯】Longbridge (長橋證券) 是新一代社交型跨境網路券商，透過港美股與新加坡股交易佣金、融資融券利息收入、IPO 認購費與財富管理產品分銷獲利，靠更現代化的產品體驗與資訊社群吸引用戶並降低獲客成本。【目前主力】技術主力為高併發低延遲證券交易核心、跨交易所即時行情與深度盤口分發、清結算與帳務對帳系統，以及整合財報圖譜與投資社群的行動與桌面端平台。【市場定位】聚焦新加坡、香港與亞太區華人及全球零售投資人，正面與富途、老虎證券及傳統銀行競爭；新加坡為其國際合規牌照與重要產品工程基地。",
    "mastercard": "【商業邏輯】Mastercard 是全球雙邊支付清算網路組織 (不直接發卡或放貸)，靠全球發卡行與收單行之間的跨行交易路由、授權與清算收取極低比例但總量龐大的網路處理費 (Assessment & Processing Fees)，並延伸至數據與資安增值服務。【目前主力】目前技術重心在 99.999% 可用性的全球支付網路 SRE、即時 AI 反詐欺與風險評分引擎 (AI Foundations)、開放銀行 (Open Banking) 與跨國帳戶對帳戶即時支付網路整合。【市場定位】業務覆蓋全球逾 200 個國家與地區，與 Visa 形成全球雙寡頭；新加坡是亞太區營運總部及支付網路 AI/SRE 核心研發中心。",
    "meta": "【商業邏輯】Meta 經營全球最大社群產品矩陣 (Facebook、Instagram、WhatsApp、Threads)，商業模式超過九成營收來自高度精準的數位廣告競價系統，近年積極透過 WhatsApp Business 商業訊息與 AI 代理開拓企業服務變現。【目前主力】目前最高優先級投資在於超大規模 AI 資料中心與自研算力基建、次世代廣告投放系統 (AdTech)、企業 AI 客服與商業代理 (Meta Business Agents)，以及全球基礎設施與產品隱私合規 (RCP)。【市場定位】服務全球數十億日活躍用戶與數百萬中小企業及品牌廣告主；新加坡是 Meta 亞太總部所在地，聚集大量區域基礎設施、商業工程與資料中心開發團隊。",
    "microsoft": "【商業邏輯】Microsoft 擁有跨企業軟體 (Microsoft 365)、雲端基礎設施 (Azure)、開發者生態 (GitHub)、商業社交 (LinkedIn) 與遊戲的綜合護城河，主要靠企業多年度雲端承諾與高黏著度 SaaS 席次訂閱創造穩定現金流。【目前主力】目前全力圍繞 Azure AI 基礎設施、全線產品 Copilot AI 化、企業級雲端安全與開發者生產力平台推進，透過強大的企業銷售通路快速將 AI 納入既有 IT 預算。【市場定位】服務全球絕大多數大型企業、政府與中小企業；新加坡為亞太區核心樞紐，設有雲端工程、AI 解決方案架構與企業技術服務團隊。",
    "monetary_authority_of_singapore": "【商業邏輯】MAS (新加坡金融管理局) 兼任新加坡中央銀行與單一金融監理機關，不以營利為目的，職責在於維持貨幣穩定、監管銀行/保險/資本市場，並透過政策沙盒與公共金融基建推動新加坡成為全球金融科技中心。【目前主力】目前科技研發主力聚焦 Project Orchid (代幣化存款與央行數位貨幣實驗)、跨國即時支付連線 (PayNow-PromptPay 等)、綠色金融科技數據平台與監理科技 (SupTech / RegTech) 自動化系統。【市場定位】服務並監理新加坡整個金融與資本市場生態系，在亞太乃至全球央行數位金融創新領域處於最前線。",
    "motional": "【商業邏輯】Motional 為 Hyundai Motor Group 與 Aptiv 合資的自駕車技術企業，商業模式鎖定與叫車平台 (如 Uber、Lyft) 合作部署 L4 級無人駕駛計程車隊 (Robotaxi)，透過無人載客里程收費與自駕軟體技術授權變現。【目前主力】工程主力包含多感測器融合感知、行為預測與路徑規劃演算法、高精地圖與模擬驗證平台，以及車隊遠端監控與雲端調度系統，安全冗餘與即時性要求極高。【市場定位】核心工程團隊分布於波士頓、拉斯維加斯、匹茲堡與新加坡；新加坡是其在亞太進行熱帶氣候與右駕複雜路況測試與研發的重要據點。",
    "ntt": "【商業邏輯】NTT 集團是日本最大電信與全球前五大 IT 服務巨頭 (含 NTT DATA 與 Global Data Centers)，透過全球骨幹網路、企業資料中心託管、雲端系統整合 (SI) 與資安託管服務 (MSSP) 長約獲利。【目前主力】目前主力在於跨國企業混合雲與私有 5G 網路建置、超大規模資料中心營運、SAP/企業應用現代化以及全天候資安監控中心 (SOC) 服務。【市場定位】服務全球跨國企業與日本大型集團，在亞太與東南亞擁有龐大資料中心與海底電纜網路；新加坡是區域系統整合、網路工程與資安交付重心。",
    "nus": "【商業邏輯】NUS (新加坡國立大學) 是亞洲頂尖研究型大學，經費來自政府高教撥款、校友捐贈基金與產學研究計畫，透過基礎科研突破、專利授權與衍生深度科技 (DeepTech) 新創創造長期社會與經濟影響力。【目前主力】科技與工程研究主力涵蓋國家級 AI 研究、分散式系統與雲端安全、量子計算、生醫工程與永續科技平台，常設專職研究工程師將學術原型轉化為可落地系統。【市場定位】立足新加坡並與全球頂尖學府及跨國企業實驗室合作，在東南亞 AI 與工程人才培育及前沿應用研發扮演關鍵樞紐。",
    "ogp": "【商業邏輯】OGP (Open Government Products) 是新加坡 GovTech 內部的獨立實驗型產品工程團隊，不收取商業費用，以矽谷科技公司方式運作，快速辨識公共痛點並打造開源且可擴展的數位公共產品，大幅減少政府外包成本。【目前主力】代表產品包括 FormSG (政府表單)、RedeemSG (全國補助發放)、Postman (官方通知)、ScamShield 與醫療排程系統，團隊編制精實、高度強調全棧工程師的產品自主權與快速迭代。【市場定位】直接服務新加坡全體公民與數十個政府部會，是全球公部門少數以純現代化軟體工程文化運作的明星團隊。",
    "nvidia": "【商業邏輯】NVIDIA 是 GPU 與加速運算平台龍頭，以資料中心 GPU / 網路 (InfiniBand、NVLink) / 整機 (DGX、MGX) 與 CUDA、NIM 等軟體堆疊組成垂直整合的 AI 基礎設施，採無晶圓廠模式設計晶片後交由代工與 ODM / OEM 夥伴製造，營收來自晶片與系統銷售及軟體授權。【目前主力】台灣團隊集中在晶片設計與驗證、封裝與共封裝光學、板卡與伺服器產品工程、量產測試，以及 GPU / SoC 的韌體與系統軟體；新加坡則以解決方案架構師、NVIDIA Infrastructure Services (NVIS) 的 AI 工廠交付、開發者關係與 NVIDIA Research 為主。【市場定位】掌握全球 AI 訓練與推論算力的主導地位；台灣 (台北、新竹) 是除美國外最大的研發與供應鏈協作據點之一，新加坡是東南亞客戶、雲端夥伴與資料中心交付的區域樞紐。",
    "okx": "【商業邏輯】OKX 是全球領先的加密貨幣交易所與 Web3 生態平台，商業模式來自現貨、期貨與選擇權交易手續費，以及機構級流動性、質押與去中心化錢包生態內的聚合交易服務，近年積極強化全球合規佈局。【目前主力】技術主力涵蓋極高併發與低延遲交易撮合引擎、高可用 Kubernetes 雲原生平台與自動化維運、Java/Go 核心應用架構，以及近年大幅投資的 AI Agent 開發與記憶架構基礎設施。【市場定位】服務全球零售交易者、量化機構與 Web3 開發者；新加坡為 OKX 取得主要支付機構牌照 (MPI) 與建立核心技術架構研發團隊的關鍵樞紐。",
    "openai": "【商業邏輯】OpenAI 是生成式 AI 領域開創者，透過 ChatGPT 消費與企業訂閱 (Plus/Team/Enterprise)、API token 用量計費，以及與 Microsoft Azure 深度合作的雲端分銷體系變現，追求前沿模型能力與商業規模的同步飛輪。【目前主力】目前主力除了持續訓練推理模型與多模態能力，企業端正大舉擴編 Forward Deployed Engineering 與 Applied AI Architect 團隊，協助大型企業與政府機構將模型整合進核心工作流與資安邊界。【市場定位】服務全球數億週活躍用戶與 Fortune 500 企業；新加坡作為亞太首波設立辦公室的據點，主導東南亞與 APAC 企業級 AI 落地與合作夥伴生態。",
    "payermax": "【商業邏輯】PayerMax 是專注新興市場的全球跨境支付解決方案商，透過聚合各國本地電子錢包、銀行轉帳、電信代扣與卡組織通道，為出海數位企業提供單一 API 收單與全球出款服務，賺取交易手續費與外匯結算利潤。【目前主力】目前技術核心在於高複雜度多通道智慧路由、多幣別清結算與對帳系統、本地合規 KYC/AML 風控引擎，以及針對高併發遊戲與娛樂發佈活動的穩定支付閘道。【市場定位】在傳統卡組織覆蓋率低的中東 (MENA)、東南亞與拉美新興市場建立深厚本地支付護城河，主要服務全球遊戲、直播與數位娛樂商戶，總部設於新加坡。",
    "rakuten": "【商業邏輯】Rakuten (樂天) 打造「樂天生態圈」，透過電商平台抽成、信用卡與數位銀行、行動通訊與數位內容相互導流，利用共通「樂天點數 (Rakuten Points)」提升用戶跨服務留存與終身價值。【目前主力】技術主力在於高流量電商核心平台、點數與支付帳務系統、資料平台與廣告投放技術，並透過全球分散式研發中心降低單一地區人力瓶頸。【市場定位】以日本為核心大本營並佈局北美與歐洲 (Rakuten Viber / Kobo)；新加坡設有多個區域工程與產品技術團隊。",
    "redhat": "【商業邏輯】Red Hat (IBM 旗下) 是全球最大企業級開源軟體公司，採「開源免費、企業訂閱收費」模式，透過 Red Hat Enterprise Linux (RHEL)、OpenShift 容器平台與 Ansible 自動化的年度訂閱、安全修補與技術支援獲利。【目前主力】目前主力集中在企業混合雲 Kubernetes 平台 (OpenShift)、AI 模型推論與微調平台 (OpenShift AI)、企業 IT 自動化與虛擬化替代方案，強調跨公私有雲的一致性部署。【市場定位】客戶遍及全球銀行、電信、政府與大型製造業；亞太與新加坡團隊主要負責企業解決方案架構、技術銷售支援與區域交付。",
    "revenuecat": "【商業邏輯】RevenueCat 提供行動 App 訂閱與內購基礎設施 SaaS，商業模式依客戶追蹤的月營收 (MTR) 階梯收費或訂閱制計價，幫開發者省去自行維護 Apple/Google/Web 複雜收據驗證與續訂狀態機的工程成本。【目前主力】技術主力在於高可靠性跨平台計費與 Webhook 引擎、即時訂閱生命週期數據分析、實驗定價 (Paywall Experiments) 以及高吞吐 API 與 SDK 生態。【市場定位】服務全球數萬款行動 App (含大量獨立開發者與知名消費級 App)，公司採全遠端 (Remote-first) 文化並涵蓋 APAC 時區工程招募。",
    "sea": "【商業邏輯】Sea Limited 是東南亞最大網路集團，旗下三大事業分別為數位娛樂 Garena (遊戲內購)、電商 Shopee (商戶抽成、廣告與物流)、以及數位金融 Monee/SeaMoney (支付、消費信貸與數位銀行)，以遊戲與電商現金流支撐金融生態擴張。【目前主力】技術主力圍繞超高併發電商促銷系統、東南亞自建物流調度、多國數位銀行核心帳務與信貸風控引擎，以及大規模分散式基礎設施與搜尋推薦演算法。【市場定位】稱霸東南亞與台灣電商及數位金融市場並擴及拉美 (巴西)；集團總部與最高階核心系統研發團隊皆駐紮於新加坡。",
    "shield": "【商業邏輯】SHIELD 是一家專注數位風險情報與反詐欺的 B2B SaaS 公司，透過向超級應用、電商與金融科技平台收取訂閱與 API 呼叫費用獲利，協助客戶即時識別假帳號、多開裝置、促銷濫用與交易詐欺。【目前主力】技術核心為獨創的裝置指紋 (Device Fingerprinting) 識別引擎、高併發低延遲即時風險評估管線，以及結合無監督機器學習的詐欺模式偵測平台，要求極低誤判率與毫秒級回應。【市場定位】總部位於新加坡，在東南亞、印度、拉美與歐洲的超級應用與金融科技防詐欺市場具高度知名度。",
    "shopify": "【商業邏輯】Shopify 是全球電商基礎設施 SaaS 龍頭，商業模式雙引擎驅動: 一是商家訂閱方案與企業版 Shopify Plus 月費；二是結合 Shopify Payments 交易抽成、物流標籤與商家融資的 Merchant Solutions 營收，規模效應極強。【目前主力】工程主力在應對「黑色星期五」等全球峰值流量的極致高併發結帳系統、模組化單體與分散式資料架構、商戶 AI 助手 (Sidekick) 以及全遠端 (Digital by Design) 開發工具鏈。【市場定位】賦能全球數百萬中小品牌至大型消費品企業，是 Amazon 以外最強大的獨立電商生態；採全遠端工程文化並開放亞太區資深人才申請。",
    "singapore_airlines": "【商業邏輯】Singapore Airlines (新航) 是全球屢獲殊榮的旗艦航空公司，透過客運機票、商務艙與頭等艙高收益率、航空貨運以及 KrisFlyer 哩程忠誠度生態變現，將里程點數延伸至日常消費與金融合作。【目前主力】數位與技術團隊主力涵蓋全球訂位與動態收益管理系統、數位 App 旅客體驗、航空營運調度最佳化、雲端現代化以及 AI 客服與個人化推薦。【市場定位】以樟宜機場為樞紐連結全球主要航點，定位高服務品質國際航空領導者；核心 IT 與數位創新團隊位於新加坡總部。",
    "snowflake": "【商業邏輯】Snowflake 打造多雲架構的 AI 資料雲 (AI Data Cloud)，採運算與儲存徹底分離的按秒用量計費模式，讓企業在 AWS、Azure、GCP 上無縫儲存、查詢並安全共享海量結構化與非結構化資料，越多人共享資料則平台黏著度越高。【目前主力】目前全力從傳統雲端資料倉儲轉型為全功能資料與 AI 平台，包括 Snowpark 容器運算、Iceberg 開放表格支援、Native Apps 生態與 Cortex AI 企業推論服務。【市場定位】服務全球數千家企業與大型機構，在雲端資料分析市場與 Databricks 展開激烈競爭；新加坡為亞太銷售與企業技術支援樞紐。",
    "supabase": "【商業邏輯】Supabase 是以開源 PostgreSQL 為核心的後端開發平台 (BaaS), 以雲端託管專案的用量分級訂閱與企業方案變現, 並透過開源專案與開發者生態帶動採用.【目前主力】主力是託管 Postgres, Auth, Storage, Edge Functions, Realtime, Vector (pgvector), 面向 AI 應用與 coding agent 的 MCP / AI tooling, 以及 Multigres, OrioleDB, Turso 等資料庫技術.【市場定位】服務全球開發者與新創, AI app builder 與企業客戶; 全遠端公司, 約 400 人分布於 60+ 國家, 工程職缺多為 Remote, Global 或 APAC.",
    "societe_generale": "【商業邏輯】Societe Generale (法國興業銀行) 是歐洲大型跨國投資與商業銀行，在全球結構性金融衍生品、固定收益與外匯 (FIC) 交易具深厚技術傳統，透過機構做市、風險對沖與企業融資手續費獲利。【目前主力】新加坡科技團隊主力之一是 Front Office 交易系統與固定收益/外匯自動化電子交易 (e-Trading) 平台，著重低延遲報價引擎、演算法執行與即時風險計算。【市場定位】總部位於巴黎，在倫敦、紐約、香港與新加坡設有主要資本市場交易廳與 Front Office 工程團隊。",
    "squarepoint_capital": "【商業邏輯】Squarepoint Capital 是全球成長最快的系統化多策略量化對沖基金之一，透過管理機構投資人資金並在全球各資產類別執行量化演算法交易，依管理費與績效分潤 (Performance Fee) 獲利。【目前主力】工程團隊是研究與交易的核心支柱，主力包含大規模研究資料平台 (Data Platform / Products / Reliability)、高效能分散式運算排程 (Platform Compute)、低延遲交易執行核心，以及全球 TIS 交易基礎設施支援。【市場定位】採全球分散式跨辦公室協作，在倫敦、紐約、巴黎、蒙特婁與新加坡皆設有大型研發中心；新加坡近年大量招募資料工程、分散式運算與低延遲研發人才。",
    "st_engineering": "【商業邏輯】ST Engineering (新科工程) 是新加坡具國防背景的大型科技工程集團，業務橫跨航太、國防公共安全與智慧城市，透過政府長期系統建置合約、基礎設施維運與衛星/航空維修服務獲利。【目前主力】軟體與數位系統主力集中在智慧交通管理、關鍵基礎設施網路安全 (Cybersecurity)、感測物聯網平台與大型國防/政府系統整合工程。【市場定位】立足新加坡公部門與關鍵基建市場，同時將智慧城市交通收費與資安解決方案輸出至亞太、中東與歐美市場。",
    "standard_chartered": "【商業邏輯】Standard Chartered (渣打銀行) 專注連結亞洲、非洲與中東高成長新興市場，商業模式依托跨國貿易融資、企業現金管理、外匯與財富管理利差及手續費，在跨新興市場走廊金流具獨特優勢。【目前主力】目前技術轉型重心在於全球企業金融與支付核心現代化、即時跨境結算、數位銀行平台 (含 Mox / Trust Bank 等數位銀行佈局) 以及雲原生基礎設施與合規自動化。【市場定位】總部位於倫敦，但絕大多數營收與營運位於亞太與中東；新加坡是其全球數位金融創新與核心系統開發的最重要基地之一。",
    "straitsx": "【商業邏輯】StraitsX 是獲得新加坡 MAS 主要支付機構 (MPI) 牌照的穩定幣與數位資產基礎設施公司，發行與新幣 1:1 錨定的 XSGD 與美金錨定的 XUSD，透過法幣出入金通道、穩定幣鑄造贖回與企業結算手續費獲利。【目前主力】目前主力建置連結傳統銀行清算系統與多條公鏈的合規支付閘道、即時流動性與對帳系統，以及支援 Web3 錢包與跨境 B2B 結算的高安全託管架構。【市場定位】定位東南亞合規穩定幣與鏈上法幣通道的領航者，總部與核心工程團隊位於新加坡。",
    "stripe": "【商業邏輯】Stripe 是全球線上支付與網路金融基礎設施指標公司，透過 API 幫企業處理信用卡與本地支付抽成獲利，並藉由 Billing、Connect (多邊平台分帳)、Tax 與 Issuing 等企業級 SaaS 產品大幅拉高每位商戶的營收貢獻與轉換成本。【目前主力】目前工程與業務主力聚焦 Money as a Service (MaaS)、亞太及歐洲多國卡組織與本地支付整合、企業級高可用帳務系統 (Ledger) 與防詐欺雷達 (Radar)，對 API 設計品味、可靠性與系統規模要求極高。【市場定位】服務從 AI 新創 (如 OpenAI) 到 Amazon、Shopify 等大型企業；新加坡為 Stripe 亞太區域總部與支付核心研發重鎮。",
    "tencent": "【商業邏輯】Tencent (騰訊) 以中國最大社群網路 (微信/QQ) 與全球最大遊戲業務為根基，透過遊戲內購、數位廣告、雲端服務 (Tencent Cloud) 與金融科技支付形成龐大護城河，近年積極加速海外遊戲發行與國際雲端業務擴張。【目前主力】新加坡與海外技術團隊主力包含全球遊戲伺服器架構與引擎工具、高併發即時通訊與音視訊、騰訊雲亞太節點與遊戲安全對抗系統。【市場定位】在中國具統治級地位，海外則透過 Level Infinite 與投資全球工作室居世界遊戲發行前列；新加坡是騰訊國際業務 (遊戲、雲端與東南亞投資) 的核心總部。",
    "thoughtworks": "【商業邏輯】Thoughtworks 是全球知名的軟體技術顧問與數位轉型服務商，採按人天與專案價值計費的顧問模式，以高品質敏捷交付、演化式架構與工程文化協助大型企業克服遺留系統現代化難題。【目前主力】目前技術交付主力集中在企業微服務與事件驅動架構轉型、資料網格 (Data Mesh)、開發者平台工程以及企業級 GenAI 應用落地。【市場定位】客戶遍及全球金融、零售、電信與政府機構；新加坡是東南亞與亞太區高階顧問交付 (Delivery Engineering) 與區域專案基地。",
    "thunes": "【商業邏輯】Thunes 建置全球 B2B 跨境即時支付超級網路，商業模式透過單一 API 串接全球數十億個銀行帳戶與行動錢包，向匯款業者、銀行、超級應用與金融科技公司收取跨國即時出款 (Payout) 與匯兌清算手續費。【目前主力】工程主力在於全球異質支付通道整合、即時合規與制裁名單篩查 (AML/Sanctions)、多幣別資金池管理與高可用路由引擎，讓發達國家與新興市場間的金流能秒級到帳。【市場定位】定位全球支付網路的「連接器」，總部設於新加坡並獲全球多家大型金融機構與支付平台採用。",
    "tiktok": "【商業邏輯】TikTok 結合短影音演算法分發與社群電商 (TikTok Shop)，透過品牌與效果廣告競價、直播禮物抽成及電商交易佣金變現，以極高用戶黏著度與內容消費時長帶動商業轉換。【目前主力】工程主力涵蓋全球電商與支付基礎設施、超大規模推薦與搜尋系統、跨區域資料治理與隱私合規 (Project Texas / Clover)，以及對抗不實資訊與保護內容生態的信任安全 (Trust & Safety) 平台。【市場定位】為全球最具影響力的短影音與社群電商平台之一，國際化雙總部位於新加坡與洛杉磯，新加坡聚集大量全球研發與產品工程團隊。",
    "tower_research": "【商業邏輯】Tower Research Capital 是全球成立最早且規模頂尖的高頻自營交易公司之一，透過旗下多個獨立量化交易團隊使用共同的超低延遲基礎設施在全球交易所進行自動化做市與套利，賺取高勝率微利複利。【目前主力】核心工程團隊 (Core Engineering) 專注於極致效能的 C++ 交易基礎設施、超低延遲網路協議、統一市場資料與訂單執行平台，為全球交易團隊提供軍火庫級別的技術底座。【市場定位】總部位於紐約，於倫敦、新加坡與古爾岡設有主要技術中心；新加坡是其在亞太衍生品、外匯與股市高頻交易的核心開發據點。",
    "balyasny": "【商業邏輯】Balyasny Asset Management (BAM) 是全球多策略對沖基金，管理機構與高淨值投資人資金，由多個投資組合經理團隊在股票、宏觀、商品與系統化策略上各自運作，收入來自管理費與績效分潤。【目前主力】工程團隊為各投資團隊建置研究、定價、風控與交易工具，例如宏觀團隊 (Macro Technology) 正從頭設計核心元件，並把平台 API 開放給 AI agent 使用。【市場定位】總部設於芝加哥，在紐約、倫敦、香港與新加坡等地設有辦公室；新加坡有宏觀科技團隊的職缺。",
    "citadel": "【商業邏輯】Citadel 是全球頂尖的多策略對沖基金，由 Ken Griffin 創辦，管理外部投資人資金並由股票、固定收益、商品、量化等多個投資策略團隊運作，收入來自管理費與績效分潤。【目前主力】工程團隊建置驅動整個投資流程的系統，涵蓋研究分析、交易、風控、資金與結算，並有 APAC 交易桌平台與法規申報工程團隊。【市場定位】總部設於邁阿密，在紐約、芝加哥、倫敦、香港與新加坡等地設有辦公室；新加坡招募軟體工程師與 APAC 交易平台、法規申報方向人才。",
    "citadel_securities": "【商業邏輯】Citadel Securities 是全球領先的做市商，為散戶券商、機構與交易所提供股票、選擇權、固定收益與外匯的流動性，收入來自買賣價差與交易量。【目前主力】工程團隊分為交易系統 (分散式交易與交易所連線、風控系統)、研究與資料、核心平台 (訊息與 Web UI)，以及站點可靠性工程 (SRE)；亞太另有交易桌平台與法規申報工程。【市場定位】與 Citadel 同源但獨立營運，在邁阿密、紐約、倫敦、香港與新加坡等地設有辦公室；新加坡職缺多為長期人才庫型，需先確認實際名額。",
    "hudson_river_trading": "【商業邏輯】Hudson River Trading (HRT) 是全球量化自營交易與做市公司，以自有資本在股票、期貨、選擇權與加密資產等市場運行自動化交易策略，利潤取決於研究品質與系統速度。【目前主力】工程以 C++ (延遲敏感的關鍵交易路徑) 與 Python (監控、工具、部署與資料) 兩條線為主，並有研究環境的分散式運算、交易系統營運與新設的 AI 應用團隊。【市場定位】總部設於紐約，在芝加哥、奧斯汀、倫敦、都柏林、新加坡與孟買等地設有辦公室；新加坡為亞太交易技術據點。",
    "jane_street": "【商業邏輯】Jane Street 是全球量化交易公司與做市商，以自有資本在全球交易所與場外市場提供流動性，並服務機構客戶，利潤來自價差與自營交易。【目前主力】工程師涵蓋交易桌到會計團隊的各類系統，主力語言為 OCaml (函數式程式語言)，並以 Python 支援研究與資料分析，另有 Production Engineering、Linux 與網路基礎設施團隊。【市場定位】總部設於紐約，在倫敦、香港與新加坡設有辦公室；新加坡為亞太據點，通用軟體工程師職缺屬常設招募。",
    "millennium": "【商業邏輯】Millennium Management 是全球多策略對沖基金，採多位投資組合經理各自管理獨立團隊的模式，由公司集中提供資金、風控與技術基礎設施，收入來自管理費與績效分潤。【目前主力】資訊科技團隊支援多策略模式，包含交易擷取、盤前風控、系統化策略的生產支援與測試平台，使用 Java、C++、Python 與 C# 等語言。【市場定位】總部設於紐約，在倫敦、香港、新加坡等地設有辦公室；新加坡有交易科技、風控與系統化策略相關的工程職缺。",
    "optiver": "【商業邏輯】Optiver 是 1986 年成立於阿姆斯特丹的全球做市商，以自有資本與風險在上市衍生品、現貨、商品與外匯等產品上提供流動性，利潤來自報價價差。【目前主力】科技團隊建置定價、報價與執行系統，並服務研究與回測基礎設施，主力語言為 C++；新加坡是亞太選擇權與商品交易技術的重要據點。【市場定位】在歐洲、美洲與亞太設有辦公室，約 2,000 名員工；亞太有新加坡與台北等據點，台北辦公室於 2005 年成立, 是其第四個海外據點。",
    "point72": "【商業邏輯】Point72 是全球多策略對沖基金，管理外部投資人資金，並在股票、宏觀與系統化策略上由多個投資團隊運作，收入來自管理費與績效分潤。【目前主力】系統化策略部門 Cubist Systematic Strategies 在股票、期貨與外匯上部署電腦驅動的策略，工程團隊建置研究基礎設施與回測框架。【市場定位】總部設於美國康乃狄克州，在紐約、倫敦、香港、新加坡與台北等地設有辦公室；台北有 Cubist 研究基礎設施方向的軟體工程職缺。",
    "qrt": "【商業邏輯】Qube Research & Technologies (QRT) 是全球量化與系統化投資管理公司，以資料與技術驅動投資，覆蓋所有流動性資產類別，收入來自管理費與績效分潤。【目前主力】技術團隊涵蓋資料中心與網路基礎設施、AI / LLM 平台與內部開發者工具，並在新加坡等地擴編網路 SRE 與 AI 平台支援。【市場定位】總部在倫敦，在巴黎、紐約、香港與新加坡等地設有辦公室；新加坡有基礎設施與 AI 平台營運職缺。",
    "virtu_financial": "【商業邏輯】Virtu Financial 是全球做市商與電子交易公司，提供做市、客戶執行服務與交易場所，收入來自價差與執行服務費。【目前主力】軟體開發團隊建置高效能交易系統，包含核心低延遲開發 (C++ / Java)，以及零售股票訂單路由的風控與路由框架。【市場定位】總部設於紐約，在美洲、歐洲與亞太設有辦公室；新加坡負責亞太與中國市場相關的交易科技。",
    "worldquant": "【商業邏輯】WorldQuant 是全球量化投資管理公司，透過大規模研究生成預測訊號 (alphas)，並在多資產類別部署系統化策略，收入來自管理費與績效分潤。【目前主力】技術部門建置資料管線、計算與模擬框架、研究平台 (MetaTech) 與 AI 工具整合，使用 Python 與 C++。【市場定位】總部設於美國康乃狄克州，在紐約、倫敦、新加坡等地設有辦公室；新加坡有資料與平台工程、量化開發與 C++ 職缺。",
    "tsmc": "【商業邏輯】TSMC (台積電) 是全球絕對領先的純晶圓代工龍頭，不與客戶競爭產品設計，憑藉先進製程 (3nm/2nm) 與先進封裝 (CoWoS) 技術領先，透過晶圓製造代工費與極高良率、產能利用率創造全球半導體產業最高毛利結構。【目前主力】IT 與資訊安全組織主力在於支撐全球晶圓廠 24x7 運作的智慧製造與 AI/HPC 排程平台、企業 eBusiness 供應鏈系統、雲端 DevOps 工具鏈，以及半導體機密保護與資安架構。【市場定位】掌握全球絕大多數先進製程與 AI 晶片製造命脈；總部與絕大多數研發與 IT 工程團隊位於台灣 (新竹、台中、台南)，並積極擴張美日歐海外廠區系統支援。",
    "visa": "【商業邏輯】Visa 是全球規模最大的支付網路清算組織，串聯全球超過兩百個國家的發卡行、收單行與商戶，透過每筆刷卡與跨境交易的網路授權、清算處理費及數據安全增值服務獲取極高營業利潤率。【目前主力】目前技術創新主力包含全球卡組織網路代幣化 (Global Token Service / Network Token)、爭議處理自動化系統 (VROL)、即時帳戶支付與 AI 反詐欺基礎設施。【市場定位】在全球信用卡與簽帳卡清算具領導地位；新加坡為 Visa 亞太區總部，並設有全球技術中心負責代幣化與核心支付平台研發。",
    "wise": "【商業邏輯】Wise (原 TransferWise) 打破傳統跨國電匯高昂隱性匯差，採極透明小額手續費搭配中間市場匯率 (Mid-market Rate) 變現，透過在各國持牌並直接串接當地央行即時支付系統達成資金「本地收、本地付」與極低營運成本。【目前主力】技術主力在於全球即時支付軌道 (Rails) 串接、多幣別帳戶與 Wise Platform (B2B 銀行嵌入手續費輸出)、高可用微服務帳務系統以及即時金融犯罪合規自動化。【市場定位】服務全球數千萬個人、中小企業與合作銀行 (如 Monzo、N26、Shinhan)；新加坡是 Wise 亞太區業務樞紐與重要產品工程據點。",
    "workato": "【商業邏輯】Workato 是企業級自動化與 iPaaS (整合平台即服務) 領導廠商，採 SaaS 訂閱制並依工作流執行量 (Tasks) 與連接器計費，協助企業無需大量客製程式碼即可串接 Salesforce、SAP、Slack 與內部資料庫。【目前主力】目前研發重心在於高吞吐分散式工作流編排引擎、低程式碼企業整合連接器生態，以及轉型為具備企業權限治理與安全邊界的 Enterprise AI Agents / Orchestration 平台。【市場定位】在 Gartner iPaaS 魔力象限居領導者地位，服務全球逾萬家企業客戶；核心工程主力大量分佈於矽谷與新加坡研發中心。",
    "youtrip": "【商業邏輯】YouTrip 是新加坡領先的多幣別旅遊電子錢包與企業卡金融科技平台，對個人用戶主打免外匯手續費吸引高頻使用，主要透過批發外匯換匯點差與 Mastercard 商戶交換手續費 (Interchange) 以及 B2B 企業卡方案 YouBiz 獲利。【目前主力】技術主力集中在高可用多幣別錢包帳務與即時換匯引擎、與卡組織對接的發卡處理系統、KYC/反洗錢風控以及高併發旅遊消費峰值承載。【市場定位】在新加坡旅遊錢包市場市佔領先並拓展至泰國與東南亞，核心產品與工程團隊駐紮於新加坡。",
    "zscaler": "【商業邏輯】Zscaler 是全球雲原生零信任網路安全 (SSE / Zero Trust Exchange) 領導者，採企業級 SaaS 年約訂閱制，依用戶席次與流量模組收費，取代傳統企業機房 VPN 與硬體防火牆，將所有上網與內網存取導流至雲端邊緣節點檢查。【目前主力】目前主力包括 ZIA (上網安全)、ZPA (零信任私有存取)、ZDX (數位體驗監控) 與雲端資料外洩防護 (DLP / AI 安全)，對全球分散式資料平面延遲與可用性要求極高。【市場定位】服務超過四成 Fortune 500 企業與各國政府；新加坡為亞太銷售、資安架構支援與區域雲端節點營運重鎮。",
    "airtasker": "【商業邏輯】Airtasker 是澳洲零工媒合市集, 向發案者與接案者收取服務費與保險費, 靠供需網路效應與重複訂單獲利.【目前主力】核心是任務發佈與出價, 付款託管, 評價與信任安全, 以及資料平台與搜尋推薦.【市場定位】主要市場是澳洲與紐西蘭, 總部在雪梨.",
    "block": "【商業邏輯】Block 是 Jack Dorsey 創辦的金融科技集團, 旗下 Square 向商家收取刷卡處理費與軟體訂閱, Cash App 以轉帳, 卡片與先買後付變現.【目前主力】主力包括 Square 商家收單與 POS, Cash App, Afterpay (先買後付), TIDAL 與 Bitcoin 相關產品, 發卡與金融平台是共用基礎設施.【市場定位】市場橫跨美國, 澳洲, 英國與日本; 墨爾本是 Afterpay 所在地, 也是澳洲金融平台工程據點.",
    "bright_data": "【商業邏輯】Bright Data 提供公開網路資料蒐集的代理網路與資料產品, 依流量與產品訂閱收費.【目前主力】主力包括住宅與資料中心代理, Web Unlocker 反封鎖服務, 爬蟲 API 與現成資料集.【市場定位】總部在以色列, 客戶遍及全球, 工程團隊分散遠端.",
    "canva": "【商業邏輯】Canva 是線上視覺設計與協作平台, 以免費增值 (Freemium) 加 Pro 與團隊訂閱變現, 並向企業銷售品牌與協作功能.【目前主力】主力是編輯器與範本生態, 協作, 品牌套件, 影片與文件, 以及 AI 設計功能與 Affinity 產品線.【市場定位】全球數億月活用戶, 總部在雪梨, 在雪梨與墨爾本有大型工程團隊.",
    "commonwealth_bank": "【商業邏輯】澳洲聯邦銀行 (CommBank) 是澳洲最大零售銀行之一, 以存放款利差, 手續費與資產管理收入為主.【目前主力】科技主力包括數位銀行 App 與 API, 支付 (Payments) 平台, 雲遷移與 AI 應用, 工程以小隊 (Squad) 與章節 (Chapter) 組織.【市場定位】主要服務澳洲與紐西蘭的個人, 企業與機構客戶, 雪梨與墨爾本為主要科技據點.",
    "eatclub": "【商業邏輯】EatClub 是餐廳即時折扣訂位平台, 向餐廳收取成交佣金與服務費, 向用戶提供折扣優惠.【目前主力】主力是用戶 App, 餐廳端工具, 優惠與支付, 以及用 Java 與 AWS serverless 建置的後端.【市場定位】主要市場是澳洲, 辦公室在墨爾本與雪梨.",
    "elastic": "【商業邏輯】Elastic 是 Elasticsearch 的開發公司, 靠 Elastic Cloud 託管服務與企業訂閱授權變現.【目前主力】主力是搜尋, 可觀測 (Observability) 與安全 (Security) 三大解決方案, 以及向量搜尋與 GenAI 應用.【市場定位】全球分散式遠端公司, 客戶涵蓋大型企業與公部門.",
    "immutable": "【商業邏輯】Immutable 是區塊鏈遊戲基礎設施公司, 靠 Immutable X / zkEVM 的交易費, 市集費用與資產發行服務變現.【目前主力】主力是 Immutable zkEVM, Passport 錢包與身分, 遊戲資產發行與市集 SDK.【市場定位】總部在雪梨, 市場面向全球 Web3 遊戲開發者.",
    "macquarie": "【商業邏輯】麥格理集團是澳洲跨國投資銀行與資產管理集團, 收入來自資產管理, 銀行與金融服務 (BFS), 大宗商品與全球市場, 以及投資銀行業務.【目前主力】科技主力包括銀行與金融服務的數位平台, 支付與 API, 財富管理平台, 大宗商品與全球市場交易科技, 並大量使用 Java, Go 與 Google Cloud / AWS.【市場定位】總部在雪梨, 業務遍及亞太, 歐美, 雪梨與墨爾本是主要科技據點.",
    "megaport": "【商業邏輯】Megaport 提供隨選軟體定義網路 (SDN) 互連服務, 依連線埠與頻寬按月訂閱計費.【目前主力】主力是 Port, VXC 虛擬跨連線, Megaport Cloud Router 與 MCR / MVE 網路邊緣, 並連接雲端與資料中心.【市場定位】總部在布里斯本, 在全球數百個資料中心有節點, 澳洲遠端與辦公室並行.",
    "medallion": "【商業邏輯】Medallion (aka First Layer AI) 是美國醫療科技 SaaS 公司，商業模式來自醫療機構與健康計畫的訂閱服務。【目前主力】AI-native 的醫療 credentialing 與 enrollment 平台，處理執照、credentialing、付款方 enrollment 與持續監控，近 400 家機構使用。【市場定位】美國醫療營運自動化新創，累計募資約 $130M，職缺多標示 Remote。",
    "mitti": "【商業邏輯】SafetyCulture (Mitti) 是澳洲工作場所安全與品質檢查 SaaS 的公司, 以按席次訂閱收費.【目前主力】主力是 iAuditor 檢查表, 行動 App, 感測器與 AI 驅動的工作流程.【市場定位】總部在雪梨, 客戶遍及全球現場作業行業.",
    "mongodb": "【商業邏輯】MongoDB 是文件資料庫公司, 靠 Atlas 雲端託管與企業授權訂閱變現.【目前主力】主力是 Atlas, 向量搜尋, Queryable Encryption 與開發者資料平台.【市場定位】全球公司, 在雪梨設有工程據點.",
    "oracle": "【商業邏輯】Oracle 是企業資料庫與雲端軟體公司, 收入來自授權與支援, 雲端基礎設施 (OCI) 與 SaaS 應用.【目前主力】主力是 OCI 雲端, 資料庫與 AI 基礎設施, 企業應用 (Fusion, NetSuite).【市場定位】全球企業客戶, 雪梨與墨爾本設有雲端工程團隊.",
    "rea_group": "【商業邏輯】REA Group 經營澳洲 realestate.com.au 房產入口網站, 向房仲收取刊登費與廣告費, 並延伸到房貸與金融服務.【目前主力】主力是房產搜尋與刊登平台, 房貸與金融服務, 資料與 AI 產品.【市場定位】主要市場是澳洲, 並有亞洲與印度的投資, 總部在墨爾本.",
    "ripple": "【商業邏輯】Ripple 是跨境支付與數位資產基礎設施公司, 靠 RippleNet 支付產品, XRP Ledger 生態與託管服務變現.【目前主力】主力是跨境支付, 穩定幣 RLUSD, 數位資產託管與 XRP Ledger.【市場定位】全球辦公室, 雪梨有工程據點.",
    "tyro": "【商業邏輯】Tyro 是澳洲本地銀行等級的支付收單機構, 以商家刷卡手續費, 終端機服務與銀行服務 (商業帳戶, 貸款) 收費.【目前主力】主力是 EFTPOS 終端, 線上支付, 整合 POS 與銀行產品.【市場定位】市場是澳洲中小型商家, 總部在雪梨.",
    "westpac": "【商業邏輯】Westpac 是澳洲四大銀行之一, 收入來自存放款利差, 手續費與財富管理.【目前主力】科技主力包括核心銀行現代化, 雲平台, 支付與商家收單, 可觀測性與資料平台.【市場定位】主要市場是澳洲與紐西蘭, 雪梨為主要科技據點.",
    "xero": "【商業邏輯】Xero 是雲端會計 SaaS 公司, 依訂閱方案收費, 並從支付與金融服務分潤.【目前主力】主力是會計與記帳平台, 支付 (Xero Payments), 薪資與生態 API, 以及 AI 助理 JAX.【市場定位】主要市場是澳洲, 紐西蘭與英國, 在墨爾本與雪梨有大型工程團隊.",
    "zip": "【商業邏輯】Zip 是澳洲先買後付 (BNPL) 與消費金融公司, 靠商家手續費與消費者費用變現.【目前主力】主力是 Zip Pay, Zip Money, 發卡與支付, 以及信用風控與收款平台.【市場定位】主要市場是澳洲與美國, 總部在雪梨.",
}

# 官方招募頁 (Official careers page) per company folder.
# 有穩定的新加坡篩選網址時優先使用; 找不到官方招募頁的公司留空字串, 頁面上不顯示連結.
COMPANY_CAREERS = {
    "adyen": "https://careers.adyen.com/",
    "agoda": "https://careersatagoda.com/",
    "airwallex": "https://careers.airwallex.com/",
    "amazon": "https://www.amazon.jobs/en/search?loc_query=Singapore&country=SGP",
    "ambiq": "https://ambiq.com/careers/",
    "anthropic": "https://www.anthropic.com/careers/jobs",
    "apple": "https://jobs.apple.com/en-sg/search?location=singapore-SGP",
    "autodesk": "https://jobs.autodesk.com/careers",
    "balyasny": "https://www.bamfunds.com/careers",
    "binance": "https://job-boards.eu.greenhouse.io/binance",
    "bytedance": "https://joinbytedance.com/",
    "carharbor": "",
    "cettire": "",
    "citadel": "https://www.citadel.com/careers/open-opportunities/",
    "citadel_securities": "https://www.citadelsecurities.com/careers/open-opportunities/",
    "citibank": "https://jobs.citi.com/",
    "coinbase": "https://www.coinbase.com/careers/positions",
    "coupang": "https://www.coupang.jobs/en/",
    "databricks": "https://www.databricks.com/company/careers/open-positions",
    "cloudera": "https://cloudera.wd5.myworkdayjobs.com/External_Career",
    "dbs": "https://www.dbs.com/careers/default.page",
    "dell": "https://jobs.dell.com/",
    "drw": "https://www.drw.com/work-at-drw/listings",
    "flo_energy": "https://ats.rippling.com/flo-energy/jobs",
    "foodpanda": "https://careers.foodpanda.com/singapore",
    "gic": "https://careers.gic.com.sg/",
    "google": "https://www.google.com/about/careers/applications/jobs/results/?location=Singapore",
    "govtech": "https://jobs.careers.gov.sg/",
    "grab": "https://www.grab.careers/en/jobs/",
    "hudson_river_trading": "https://www.hudsonrivertrading.com/careers/",
    "jane_street": "https://www.janestreet.com/join-jane-street/open-roles/",
    "jpmorgan_chase": "https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/jobs",
    "jump_trading": "https://www.jumptrading.com/careers",
    "keysight": "https://jobs.keysight.com/",
    "longbridge": "https://longbridge.com/jobs/search",
    "mastercard": "https://careers.mastercard.com/us/en",
    "meta": "https://www.metacareers.com/jobs?offices%5B0%5D=Singapore",
    "microsoft": "https://apply.careers.microsoft.com/careers?lc=Singapore",
    "millennium": "https://career.mlp.com/careers",
    "monetary_authority_of_singapore": "https://www.mas.gov.sg/careers",
    "motional": "https://motional.com/open-positions",
    "nvidia": "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite?locationHierarchy1=2fcb99c455831013ea52df1adb7432a8",
    "ntt": "https://ntt-data-singapore.careers-page.com/",
    "nus": "https://careers.nus.edu.sg/",
    "ogp": "https://careers.open.gov.sg/",
    "okx": "https://www.okx.com/en-sg/join-us",
    "openai": "https://openai.com/careers/",
    "optiver": "https://www.optiver.com/join-us/jobs/",
    "payermax": "https://payermax.jobs.feishu.cn/958616",
    "point72": "https://careers.point72.com/",
    "qrt": "https://job-boards.greenhouse.io/quberesearchandtechnologies",
    "rakuten": "https://rakuten.wd1.myworkdayjobs.com/en-US/RakutenAsia",
    "redhat": "https://www.redhat.com/en/jobs",
    "revenuecat": "https://jobs.ashbyhq.com/revenuecat",
    "sea": "https://career.sea.com/",
    "shield": "https://shield.com/careers",
    "shopify": "https://www.shopify.com/careers",
    "singapore_airlines": "https://careers.singaporeair.com/",
    "snowflake": "https://careers.snowflake.com/us/en",
    "supabase": "https://supabase.com/careers#positions",
    "societe_generale": "https://careers.societegenerale.com/",
    "squarepoint_capital": "https://www.squarepoint-capital.com/open-opportunities",
    "st_engineering": "https://www.stengg.com/en/careers/",
    "standard_chartered": "https://jobs.standardchartered.com/",
    "straitsx": "https://job-boards.greenhouse.io/straitsx",
    "stripe": "https://stripe.com/careers/search",
    "temasek": "https://jobs.temasek.com.sg/",
    "tencent": "https://tencent.wd1.myworkdayjobs.com/en-US/Tencent_Careers",
    "thoughtworks": "https://www.thoughtworks.com/careers/jobs",
    "thunes": "https://www.thunes.com/jobs",
    "tiktok": "https://lifeattiktok.com/",
    "tower_research": "https://tower-research.com/open-positions/",
    "tsmc": "https://careers.tsmc.com/en_US/careers",
    "virtu_financial": "https://www.virtu.com/careers/",
    "visa": "https://corporate.visa.com/en/careers.html",
    "wintermute": "https://jobs.lever.co/wintermute-trading",
    "wise": "https://wise.jobs/",
    "workato": "https://www.workato.com/careers",
    "worldquant": "https://www.worldquant.com/career-listing/",
    "xingyun": "https://xingyun.jobs.feishu.cn/index",
    "youtrip": "https://apply.workable.com/youtrip/",
    "zscaler": "https://www.zscaler.com/careers",
    "xtx_markets": "https://www.xtxmarkets.com/careers/",
    "auros": "https://www.auros.global/careers",
    "akuna_capital": "https://akunacapital.com/careers/",
    "graviton": "https://job-boards.greenhouse.io/gravitonresearchcapital",
    "flowdesk": "https://www.flowdesk.co/careers",
    "schonfeld": "https://www.schonfeld.com/careers/opportunities/",
    "qcp_capital": "https://www.qcpgroup.com/careers/",
    "de_shaw": "https://www.deshaw.com/careers",
    "headlands": "https://www.headlandstech.com/careers/",
    "airtasker": "https://www.airtasker.com/careers/",
    "block": "https://block.xyz/careers",
    "bright_data": "https://brightdata.com/careers",
    "canva": "https://www.canva.com/careers/",
    "commonwealth_bank": "https://www.commbank.com.au/about-us/careers.html",
    "eatclub": "https://eatclub.com.au/careers",
    "elastic": "https://www.elastic.co/careers",
    "immutable": "https://www.immutable.com/careers",
    "macquarie": "https://www.macquarie.com/au/en/careers.html",
    "megaport": "https://www.megaport.com/company/careers/",
    "medallion": "https://job-boards.greenhouse.io/medallionakafirstlayerai",
    "mitti": "https://safetyculture.com/careers/",
    "mongodb": "https://www.mongodb.com/company/careers",
    "oracle": "https://careers.oracle.com/",
    "rea_group": "https://www.rea-group.com/careers/",
    "ripple": "https://ripple.com/careers/",
    "tyro": "https://www.tyro.com/careers/",
    "westpac": "https://www.westpac.com.au/about-westpac/careers/",
    "xero": "https://www.xero.com/about/careers/",
    "zip": "https://zip.co/careers",
}


def careers_link_html(d_name: str) -> str:
    url = COMPANY_CAREERS.get(d_name, "")
    if not url:
        return ""
    href = html.escape(url, quote=True)
    return f'<a class="careers-link" href="{href}" target="_blank" rel="noopener noreferrer">官方招募頁 ↗</a>'



def jd_text(p: Path) -> str:
    # 2026-12-17: JD sources were converted from .md to .html (commit cad9188).
    # Rebuild a markdown-equivalent text: front matter from the Metadata block, body via markdownify.
    raw = p.read_text(encoding="utf-8")
    if p.suffix != ".html":
        return raw
    import html as _html
    from markdownify import markdownify as _md
    m = re.search(
        r'<details class="frontmatter">\s*<summary>Metadata</summary>\s*<pre><code>(.*?)</code></pre>\s*</details>(.*)</main>',
        raw,
        re.S,
    )
    if not m:
        return ""
    fm = _html.unescape(m.group(1)).strip("\n")
    body = _md(m.group(2), heading_style="ATX", bullets="-", escape_underscores=False, escape_asterisks=False)
    return "---\n" + fm + "\n---\n" + body.strip() + "\n"


def front(p: Path) -> dict:
    m = re.match(r"---\n(.*?)\n---", jd_text(p), re.S)
    d = {}
    for line in (m.group(1).splitlines() if m else []):
        k, _, v = line.partition(":")
        if v.strip():
            d[k.strip()] = v.strip().strip('"')
    return d


def level_of(d: dict) -> str:
    # 職級階梯: junior -> senior -> staff (Staff / Lead / Manager, 含 Senior Manager) -> principal (Principal / Director / VP)
    t = d["title"].lower()
    rt = d.get("role_type", "").lower()
    # Program/Product/Project Manager 是 IC 職, 不算帶人的 Manager.
    t_people = re.sub(r"\b(program|product|project)\s+manag\w*", " ", t)
    if rt == "director" or re.search(r"\b(principal|director|vp|vice president|head|distinguished|fellow)\b", t):
        return "principal"
    if rt in ("staff_ic", "lead", "architect", "strategy_lead", "manager") or re.search(
        r"\b(staff|lead|architect)\b", t
    ) or re.search(r"\bmanager\b", t_people):
        return "staff"
    if re.search(r"\b(senior|sr\.?)\b", t):
        return "senior"
    # 職稱沒寫職級時, 要求 5 年以上經驗預設為 senior.
    try:
        if int(float(str(d.get("min_years", "")).strip())) >= 5:
            return "senior"
    except ValueError:
        pass
    return "junior"


PEOPLE_MGMT_RE = re.compile(
    r"\bdirect reports?\b|performance (reviews?|appraisals?)|people manage(ment|r)|\bline manage(ment|r)|"
    r"hire,? (develop|grow) and (retain|manage)|career (development|growth) of (your|the) team",
    re.I,
)
# 否定或加分語境 (not people management / 沒有寫 direct report / is a plus) 不算要做考核.
NOT_MGMT_RE = re.compile(r"(\bnot\b|\bwithout\b|\bno\b|沒有|不是|非)[^.\n]{0,20}$", re.I)
PLUS_RE = re.compile(r"^[^.\n]{0,40}(is a plus|nice to have|preferred|加分)", re.I)


def needs_people_mgmt(body: str) -> bool:
    for m in PEOPLE_MGMT_RE.finditer(body):
        # 只看 JD 原文: 含中文的行是分析筆記, 不算.
        line = body[body.rfind("\n", 0, m.start()) + 1:body.find("\n", m.end()) if body.find("\n", m.end()) != -1 else len(body)]
        if re.search(r"[\u4e00-\u9fff]", line):
            continue
        if NOT_MGMT_RE.search(body[max(0, m.start() - 40):m.start()]) or PLUS_RE.search(body[m.end():m.end() + 60]):
            continue
        return True
    return False


TEAM_LEAD_RE = re.compile(
    r"\blead(ing)? (a|an|the)? ?(small |cross-functional |high-performing )?(team|squad|group) of|\blead(ing)? (a|the) (small )?team\b|"
    r"\bteam of \d+\+? (engineers|developers)|\bguide (a|the) team\b|\btech(nical)? lead(ership)? (for|of) (a|the) team",
    re.I,
)


def track_of(d: dict) -> str:
    # 路線: manager = 人員管理, 要做考核 (Manager / Director / VP / Head, 或 JD 寫 direct reports / performance review);
    #       lead = Team Lead, 帶團隊但不做考核 (Tech Lead / Team Lead / Engineering Lead, 或 JD 寫 lead a team), Senior / Staff 都可能;
    #       ic = 純 IC.
    t = d["title"].lower()
    rt = d.get("role_type", "").lower()
    t_people = re.sub(r"\b(program|product|project)\s+manag\w*", " ", t)
    try:
        body = jd_text(JD / d["rel"])
    except OSError:
        body = ""
    title_mgmt = re.search(r"\b(manager|director|vp|vice president|head)\b", t_people)
    # Principal / Distinguished Engineer 是 IC, role_type 誤標 director 時不算管理.
    if not title_mgmt and re.search(r"\b(principal|distinguished|fellow)\b", t):
        rt = "" if rt in ("manager", "director") else rt
    if rt in ("manager", "director") or title_mgmt or needs_people_mgmt(body):
        return "manager"
    if rt == "lead" or re.search(r"\blead(er)?\b", t) or TEAM_LEAD_RE.search(body):
        return "lead"
    return "ic"


# 國家判斷 (2026-12-10 擴充): 優先序為 新加坡 > 台灣 > 澳洲 > 日本 > 美國 > 遠端 > 其他.
# 多地點職缺只取第一個命中的國家, 與既有的新加坡優先行為一致.
COUNTRY_KEYWORDS = [
    ("新加坡", ["新加坡", "singapore"]),
    ("台灣", ["台北", "taipei", "台灣", "taiwan", "新竹", "hsinchu", "新北", "竹北"]),
    ("澳洲", ["澳洲", "australia", "sydney", "melbourne", "brisbane", "perth", "canberra", "adelaide",
              "north ryde", "gold coast", "雪梨", "墨爾本", "布里斯本", "坎培拉"]),
    ("日本", ["日本", "japan", "東京", "tokyo", "大阪", "osaka", "yokohama", "橫濱", "fukuoka", "福岡", "kyoto", "京都"]),
    ("美國", ["美國", "united states", "usa", "u.s.", "menlo park", "san francisco", "new york", "seattle",
              "mountain view", "sunnyvale", "cupertino", "palo alto", "redmond", "bellevue", "austin", "boston",
              "chicago", "los angeles", "san jose", "san mateo", "santa clara", "irving, tx", "nashville"]),
]
US_STATE_RE = re.compile(r",\s*(AL|AK|AZ|AR|CA|CO|CT|DE|FL|GA|HI|ID|IL|IN|IA|KS|KY|LA|MD|MA|MI|MN|MS|MO|MT|NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY|DC)\b")
US_REMOTE_RE = re.compile(r"\bremote\b[^|]{0,12}\b(us|usa|u\.s\.|united states)\b", re.I)


def country_of(loc: str) -> str:
    """把地點字串對應到國家標籤 (新加坡 / 台灣 / 澳洲 / 日本 / 美國 / 遠端 / 其他)."""
    # 括號內的搬遷說明 (例: 台北, 台灣 (需從新加坡搬遷)) 不是職缺地點, 判斷前先移除.
    loc = re.sub(r"\([^()]*\)|（[^（）]*）", " ", loc)
    low = loc.lower()
    for name, kws in COUNTRY_KEYWORDS:
        if any(k in low or k in loc for k in kws):
            return name
    if US_STATE_RE.search(loc) or US_REMOTE_RE.search(loc):
        return "美國"
    if "remote" in low or "遠端" in loc:
        return "遠端"
    return "其他"


def loc_of(txt: str) -> str:
    m = re.search(r"\|\s*地點[^|]*\|\s*([^|\n]+)", txt)
    return country_of(m.group(1).strip() if m else "")


def applied_via(d: dict, txt: str) -> str:
    if d.get("status") != "applied":
        return ""
    if d.get("applied_via"):
        return d["applied_via"]
    m_log = re.search(r"## 投遞紀錄.*?\Z", txt, re.S)
    scope = m_log.group(0) if m_log else txt
    if "內推" in scope or "referral" in scope.lower():
        return "內推"
    if "HH" in scope or "獵頭" in scope or "headhunter" in scope.lower():
        return "HH"
    if "LinkedIn" in scope and ("投遞" in scope or "applied" in scope.lower()):
        return "LinkedIn"
    return "公司網站"


def strip_md(s: str) -> str:
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def extract_details(txt: str) -> tuple[list[str], str, list[str]]:
    # 簡介: > `結論`: ...
    desc = ""
    m_desc = re.search(r">\s*`結論`[：:]\s*([^\n]+)", txt)
    if m_desc:
        desc = strip_md(m_desc.group(1))
        if len(desc) > 120:
            desc = desc[:117] + "..."

    # 基本需求: 硬性要求 (Must-have) bullets, fallback to 最低年資 / 學歷
    reqs = []
    m_req = re.search(r"`硬性要求[^`]*`[^\n]*\n(.*?)(?:\n`|\n##|\Z)", txt, re.S)
    if m_req:
        for line in m_req.group(1).splitlines():
            line = line.strip()
            if line.startswith("- "):
                reqs.append(strip_md(line[2:])[:90])
                if len(reqs) >= 4:
                    break
    if not reqs:
        m_min = re.search(r"\|\s*最低年資[^|]*\|\s*([^|\n]+)", txt)
        if m_min:
            reqs.append("年資: " + strip_md(m_min.group(1)))
        m_edu = re.search(r"\|\s*學歷要求[^|]*\|\s*([^|\n]+)", txt)
        if m_edu:
            reqs.append("學歷: " + strip_md(m_edu.group(1)))

    # 缺口: 不符合的部分 bullets
    gaps = []
    m_gap = re.search(r">\s*`不符合的部分`[：:]\s*\n(.*?)(?:\n>\s*`|\n##|\Z)", txt, re.S)
    if m_gap:
        for line in m_gap.group(1).splitlines():
            line = re.sub(r"^>\s*", "", line).strip()
            if line.startswith("- "):
                item = strip_md(line[2:])
                head = item.split(":", 1)[0].split("：", 1)[0].strip()
                gaps.append(head[:60] if head else item[:60])
                if len(gaps) >= 3:
                    break

    return reqs, desc, gaps


groups = {}
for p in sorted(set(JD.rglob("*.md")) | set(JD.rglob("*.html"))):
    rel = p.relative_to(JD)
    if rel.name in ("README.md", "_coverage_notes.md", "index.html", "_coverage_notes.html"):
        continue
    if ".coverletter." in rel.name:
        continue
    txt = jd_text(p)
    d = front(p)
    if "company" not in d or "title" not in d:
        continue
    d["rel"] = rel.as_posix()
    d["archived"] = rel.parts[0] == "archived"
    d["loc"] = loc_of(txt)
    d["via"] = applied_via(d, txt)
    d["reqs"], d["desc"], d["gaps"] = extract_details(txt)
    d["extras"] = [
        f
        for f in sorted(p.parent.iterdir())
        if f.is_file()
        and (f.suffix == ".pdf" or (f.suffix == ".html" and ".coverletter." in f.name))
        and f.name != "index.html"
        and f != p
        and (f.name.startswith(p.stem) or f.name.lower().startswith("resume"))
    ]
    groups.setdefault(d["company"], []).append(d)


def score(d: dict) -> int:
    return int(d["score"]) if d.get("score", "").isdigit() else -1


jobs = []
for c, items in groups.items():
    for i in items:
        title = i["title"] + (" (" + i["department"] + ")" if i.get("department") else "")
        jobs.append(
            {
                "c": c,
                "t": title,
                "s": score(i),
                "st": ICON.get(i.get("status", ""), "·"),
                "via": i["via"],
                "a": i["archived"],
                "lv": level_of(i),
                "tk": track_of(i),
                "loc": i["loc"],
                "h": i["rel"],
                "dir": i["rel"].split("/")[1] if i["archived"] else i["rel"].split("/")[0],
                "cat": COMPANY_CATEGORY.get(i["rel"].split("/")[1] if i["archived"] else i["rel"].split("/")[0], "其他"),
                "pg": (i["rel"].split("/")[1] if i["archived"] else i["rel"].split("/")[0]) + "/index.html"
                if (JD / (i["rel"].split("/")[1] if i["archived"] else i["rel"].split("/")[0])).is_dir()
                else "archived/" + i["rel"].split("/")[1] + "/index.html",
                "u": i.get("url", ""),
                "rq": i["reqs"],
                "ds": i["desc"],
                "gp": i["gaps"],
                "x": [[f.relative_to(JD).as_posix(), f.suffix[1:].upper()] for f in i["extras"]],
            }
        )

DATA = json.dumps(jobs, ensure_ascii=False).replace("</", "<\\/")
STATUSES = json.dumps(ICON, ensure_ascii=False)
STATUS_LABELS = json.dumps(STATUS_LABEL, ensure_ascii=False)
total = len(jobs)

page = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet" />
  <meta name="referrer" content="no-referrer" />
  <title>JD Library</title>
  <style>
    :root {{
      --bg: #f7f6f2;
      --card: #ffffff;
      --ink: #1f2933;
      --muted: #5c6b76;
      --line: #e6e2d8;
      --header: #f3f1eb;
      --link: #1a5f8a;
      --link-hover: #0f3f5c;
      --accent: #c45c26;
    }}

    * {{ box-sizing: border-box; }}

    body {{
      margin: 0;
      padding: 2rem 1.25rem 3rem;
      font-family: "Montserrat", "Noto Sans TC", "PingFang TC", "Segoe UI", sans-serif;
      background: var(--bg);
      color: var(--ink);
      line-height: 1.8;
    }}

    main {{
      max-width: 1120px;
      margin: 0 auto;
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 12px;
      padding: 1.75rem 1.5rem 1.25rem;
      box-shadow: 0 8px 24px rgba(31, 41, 51, 0.05);
    }}

    h1 {{
      margin: 0 0 0.4rem;
      font-size: 1.45rem;
      font-weight: 650;
      letter-spacing: 0.01em;
    }}

    .meta {{
      margin: 0 0 1.1rem;
      color: var(--muted);
      font-size: 0.92rem;
    }}

    .meta p {{ margin: 0.2rem 0; }}

    .filters {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.75rem;
      align-items: center;
      margin: 0 0 1rem;
    }}

    .level-filter, .loc-filter, .st-filter, .track-filter {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.45rem;
    }}

    .level-filter button, .loc-filter button, .st-filter button, .track-filter button {{
      padding: 0.35rem 0.8rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--card);
      color: var(--ink);
      cursor: pointer;
      font: inherit;
      font-size: 0.85rem;
    }}

    .level-filter button.on, .loc-filter button.on, .st-filter button.on, .track-filter button.on {{
      background: var(--ink);
      color: #ffffff;
      border-color: var(--ink);
    }}

    .co-select, .search {{
      padding: 0.38rem 0.7rem;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: var(--card);
      color: var(--ink);
      font: inherit;
      font-size: 0.85rem;
      outline: none;
    }}

    .search {{
      flex: 1;
      min-width: 180px;
    }}

    .co-select:focus, .search:focus {{
      border-color: var(--link);
    }}

    .table-wrap {{
      overflow-x: auto;
      border: 1px solid var(--line);
      border-radius: 8px;
    }}

    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.92rem;
    }}

    th, td {{
      padding: 0.65rem 0.75rem;
      text-align: left;
      border-bottom: 1px solid var(--line);
      vertical-align: top;
    }}

    tbody tr:last-child td {{ border-bottom: none; }}

    th {{
      background: var(--header);
      font-weight: 650;
      white-space: nowrap;
      position: sticky;
      top: 0;
      cursor: pointer;
      user-select: none;
      z-index: 2;
    }}

    th:hover {{ background: #ebe7de; }}

    th .arrow {{
      display: inline-block;
      margin-left: 0.3rem;
      color: var(--muted);
      font-weight: 400;
    }}

    th[aria-sort="descending"] .arrow,
    th[aria-sort="ascending"] .arrow {{
      color: var(--accent);
    }}

    tbody tr:hover {{ background: #faf8f3; }}
    tbody tr.s-75 {{ background: #fef6dc; }}
    tbody tr.s-60 {{ background: #eaf4ec; }}
    tbody tr.s-low td {{ opacity: 0.7; }}
    tbody tr.arch {{ opacity: 0.55; }}

    td.score {{
      font-variant-numeric: tabular-nums;
      font-weight: 650;
      text-align: right;
      white-space: nowrap;
    }}

    th.score {{ text-align: right; }}

    td.co {{
      font-weight: 650;
      white-space: nowrap;
    }}

    td.st-cell {{
      white-space: nowrap;
      position: relative;
    }}

    .st {{
      cursor: pointer;
      display: inline-block;
      user-select: none;
    }}

    .st-menu {{
      position: absolute;
      left: 0.5rem;
      top: 2.1rem;
      z-index: 20;
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 6px;
      box-shadow: 0 8px 20px rgba(31, 41, 51, 0.14);
      padding: 0.25rem;
      display: flex;
      flex-direction: column;
      min-width: 140px;
    }}

    .st-menu button {{
      border: none;
      background: none;
      text-align: left;
      padding: 0.3rem 0.5rem;
      font: inherit;
      font-size: 0.8rem;
      color: var(--ink);
      cursor: pointer;
      border-radius: 4px;
      white-space: nowrap;
    }}

    .st-menu button:hover {{ background: var(--header); }}

    a {{
      color: var(--link);
      text-decoration: none;
    }}

    a:hover {{ color: var(--link-hover); text-decoration: underline; }}

    .title-cell {{ min-width: 15rem; }}
    td.req {{ min-width: 14rem; font-size: 0.85rem; }}
    td.req ul, td.gap ul {{ margin: 0; padding-left: 1.05rem; }}
    td.req li, td.gap li {{ margin: 0.1rem 0; }}
    td.desc {{ min-width: 13rem; font-size: 0.85rem; }}
    td.gap {{ min-width: 12rem; font-size: 0.85rem; color: var(--muted); }}

    .tag {{
      display: inline-block;
      margin-left: 0.4rem;
      font-size: 0.75rem;
      color: var(--muted);
      border: 1px solid var(--line);
      border-radius: 999px;
      padding: 0 0.45rem;
      line-height: 1.5;
      white-space: nowrap;
    }}

    .tag:hover {{
      color: var(--link);
      border-color: var(--link);
      text-decoration: none;
    }}

    footer {{
      margin-top: 1rem;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 0.75rem;
      color: var(--muted);
      font-size: 0.85rem;
    }}

    .footer-nav {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.85rem;
    }}

    .co-grid {{
      display: flex;
      flex-direction: column;
      gap: 1.25rem;
    }}

    .co-group h3 {{
      margin: 0 0 0.6rem;
      font-size: 0.95rem;
      font-weight: 650;
      color: var(--muted);
      border-bottom: 1px solid var(--line);
      padding-bottom: 0.3rem;
    }}

    .co-group-cards {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
      gap: 0.75rem;
    }}

    .co-card {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0.75rem 0.95rem;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--card);
      color: var(--ink);
      font-weight: 650;
      text-decoration: none;
    }}

    .co-card:hover {{
      border-color: var(--link);
      color: var(--link);
      background: #faf8f3;
      text-decoration: none;
    }}

    .co-card.s-75 {{ background: #fef6dc; }}
    .co-card.s-60 {{ background: #eaf4ec; }}
    .co-card.s-low {{ opacity: 0.7; }}

    .co-card small {{
      color: var(--muted);
      font-weight: 400;
      font-size: 0.8rem;
    }}

    @media (max-width: 720px) {{
      body {{ padding: 1rem 0.6rem 2rem; }}
      main {{ padding: 1.15rem 0.7rem 1rem; }}
    }}
  </style>
</head>
<body>
  <main>
    <div style="display:flex;align-items:baseline;flex-wrap:wrap;gap:0.75rem;margin:0 0 0.4rem;">
      <h1 style="margin:0;">JD Library</h1>
      <div class="loc-filter view-tabs">
        <button type="button" data-view="jobs" class="on">職缺列表</button>
        <button type="button" data-view="companies">公司列表 ({len(groups)})</button>
      </div>
    </div>
    <div class="meta">
      <p id="summary">{total} 個職缺，橫跨 {len(groups)} 家公司。點欄位名稱可排序，點狀態圖示可切換投遞狀態。</p>
    </div>
    <div class="filters" id="job-filters">
      <div class="loc-filter">
        <button type="button" data-loc="all" class="on">全部地點</button>
        <button type="button" data-loc="新加坡">新加坡</button>
        <button type="button" data-loc="台灣">台灣</button>
        <button type="button" data-loc="澳洲">澳洲</button>
        <button type="button" data-loc="美國">美國</button>
        <button type="button" data-loc="日本">日本</button>
        <button type="button" data-loc="other">其他</button>
      </div>
      <div class="level-filter">
        <button type="button" data-level="all" class="on">全部職級</button>
        <button type="button" data-level="principal">Principal / Director / VP</button>
        <button type="button" data-level="staff">Staff / Lead / Manager</button>
        <button type="button" data-level="senior">Senior</button>
        <button type="button" data-level="junior">Junior</button>
      </div>
      <div class="track-filter">
        <button type="button" data-track="all" class="on">全部路線</button>
        <button type="button" data-track="ic">純 IC</button>
        <button type="button" data-track="lead">Team Lead (帶人不考核)</button>
        <button type="button" data-track="manager">People Manager (帶人要考核)</button>
      </div>
      <div class="st-filter">
        <button type="button" data-st="all" class="on">全部狀態</button>
        <button type="button" data-st="applied">已投遞</button>
        <button type="button" data-st="closed">已關閉</button>
        <button type="button" data-st="interviewing">面試中</button>
        <button type="button" data-st="result">面試結果</button>
      </div>
      <select class="co-select" id="co-filter">
        <option value="all">全部公司 ({len(groups)})</option>
      </select>
      <input class="search" id="q" placeholder="搜尋職稱 / 公司 / 狀態..." />
    </div>
    <div class="table-wrap" id="jobs-wrap">
      <table id="jobs">
        <thead>
          <tr>
            <th data-col="st" data-type="text" aria-sort="none">狀態 <span class="arrow">↕</span></th>
            <th data-col="t" data-type="text" aria-sort="none">職稱 <span class="arrow">↕</span></th>
            <th class="score" data-col="s" data-type="number" aria-sort="descending">分數 <span class="arrow">↓</span></th>
            <th data-col="rq" data-type="text" aria-sort="none">基本需求 <span class="arrow">↕</span></th>
            <th data-col="ds" data-type="text" aria-sort="none">簡介 <span class="arrow">↕</span></th>
            <th data-col="gp" data-type="text" aria-sort="none">缺口 <span class="arrow">↕</span></th>
          </tr>
        </thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
    <div class="co-grid" id="co-grid" style="display:none;"></div>
    <footer>
      <nav class="footer-nav">
        <a href="../index.html">Resume</a>
        <a href="../Resume.html">Resume.md</a>
        <a href="../assets/Resume-ShukLiu.pdf">PDF</a>
        <a href="../assets/Resume-ShukLiu-full.pdf">PDF (full)</a>
        <a href="README.html">Ranked table</a>
      </nav>
      <span>Shuk Liu &copy; 2026</span>
    </footer>
  </main>
  <script>
    (function () {{
      var DATA = {DATA};
      var STATUSES = {STATUSES};
      var STATUS_LABELS = {STATUS_LABELS};
      var ICON_TO_KEY = {{}};
      Object.keys(STATUSES).forEach(function (k) {{ ICON_TO_KEY[STATUSES[k]] = k; }});
      var SAVED = JSON.parse(localStorage.getItem("jd_status_overrides") || "{{}}");
      DATA.forEach(function (j) {{
        var sv = SAVED[j.h];
        if (typeof sv === "string" && STATUSES[sv]) {{ j.st = STATUSES[sv]; j.via = sv === "applied" ? (j.via || "公司網站") : ""; }}
        else if (sv && typeof sv === "object" && STATUSES[sv.st]) {{ j.st = STATUSES[sv.st]; j.via = sv.via || ""; }}
      }});

      var tbody = document.getElementById("tbody");
      var q = document.getElementById("q");
      var coSelect = document.getElementById("co-filter");
      var summary = document.getElementById("summary");
      var headers = document.querySelectorAll("#jobs thead th");

      var coGrid = document.getElementById("co-grid");
      var jobFilters = document.getElementById("job-filters");
      var jobsWrap = document.getElementById("jobs-wrap");
      var activeView = "jobs";
      var activeLoc = "all";
      var activeLevel = "all";
      var activeTrack = "all";
      var activeSt = "all";
      var activeCo = "all";
      var sortCol = "s";
      var sortDesc = true;
      var openMenu = null;

      var coCounts = {{}};
      var coPages = {{}};
      var coMax = {{}};
      var coCats = {{}};
      DATA.forEach(function (j) {{
        coCounts[j.c] = (coCounts[j.c] || 0) + 1;
        coPages[j.c] = j.pg;
        coCats[j.c] = j.cat || "其他";
        if (coMax[j.c] === undefined || j.s > coMax[j.c]) coMax[j.c] = j.s;
      }});
      Object.keys(coCounts).sort(function (a, b) {{ return a.localeCompare(b); }}).forEach(function (c) {{
        var opt = document.createElement("option");
        opt.value = c;
        opt.textContent = c + " (" + coCounts[c] + ")";
        coSelect.appendChild(opt);
      }});
      var catOrder = [
        "金融科技與跨境支付",
        "量化與高頻交易",
        "科技巨頭 / 雲端與平台",
        "AI / 資料平台與企業 SaaS",
        "商業與投資銀行 / 券商",
        "電商 / 旅遊與超級應用",
        "Web3 與加密貨幣",
        "半導體 / 硬體 / 交通與能源",
        "政府 / 學術與技術顧問",
        "其他"
      ];
      var byCat = {{}};
      Object.keys(coCounts).forEach(function (c) {{
        var cat = coCats[c];
        (byCat[cat] = byCat[cat] || []).push(c);
      }});
      coGrid.innerHTML = catOrder.filter(function (cat) {{ return byCat[cat] && byCat[cat].length; }}).map(function (cat) {{
        var cards = byCat[cat].sort(function (a, b) {{ return (coMax[b] - coMax[a]) || a.localeCompare(b); }}).map(function (c) {{
          var ms = coMax[c];
          var cls = ms >= 75 ? " s-75" : (ms >= 60 ? " s-60" : (ms >= 0 && ms <= 30 ? " s-low" : ""));
          return '<a class="co-card' + cls + '" href="' + esc(coPages[c]) + '"><div><div>' + esc(c) + '</div><div style="font-size:0.74rem;font-weight:400;color:var(--muted);">' + esc(cat) + '</div></div><small>' + coCounts[c] + ' 筆 · 最高 ' + (ms >= 0 ? ms : "-") + '</small></a>';
        }}).join("");
        return '<div class="co-group"><h3>' + esc(cat) + ' (' + byCat[cat].length + ')</h3><div class="co-group-cards">' + cards + '</div></div>';
      }}).join("");

      document.querySelectorAll(".view-tabs button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeView = btn.getAttribute("data-view");
          document.querySelectorAll(".view-tabs button").forEach(function (b) {{
            b.classList.toggle("on", b === btn);
          }});
          var isJobs = activeView === "jobs";
          jobFilters.style.display = isJobs ? "" : "none";
          jobsWrap.style.display = isJobs ? "" : "none";
          coGrid.style.display = isJobs ? "none" : "";
        }});
      }});

      // GitHub Pages (Jekyll) publishes x.md as x.html.
      function docUrl(p) {{ return p.replace(/\\.md$/, ".html"); }}
      function esc(x) {{
        var d = document.createElement("div");
        d.textContent = x;
        return d.innerHTML;
      }}

      function closeMenu() {{
        if (openMenu) {{
          openMenu.remove();
          openMenu = null;
        }}
      }}

      function render() {{
        var kw = q.value.trim().toLowerCase();
        var rows = DATA.filter(function (j) {{
          if (activeLoc === "other" && ["新加坡", "台灣", "澳洲", "美國", "日本"].indexOf(j.loc) >= 0) return false;
          if (activeLoc !== "all" && activeLoc !== "other" && j.loc !== activeLoc) return false;
          if (activeLevel !== "all" && j.lv !== activeLevel) return false;
          if (activeTrack !== "all" && j.tk !== activeTrack) return false;
          if (activeSt !== "all") {{
            var sk = ICON_TO_KEY[j.st] || "";
            if (activeSt === "applied" && sk !== "applied") return false;
            if (activeSt === "closed" && sk !== "closed") return false;
            if (activeSt === "interviewing" && sk !== "screening" && sk !== "interviewing") return false;
            if (activeSt === "result" && sk !== "offer" && sk !== "rejected" && sk !== "withdrawn") return false;
          }}
          if (activeCo !== "all" && j.c !== activeCo) return false;
          if (kw && (j.c + " " + j.t + " " + j.loc + " " + j.st).toLowerCase().indexOf(kw) < 0) return false;
          return true;
        }});

        rows.sort(function (a, b) {{
          if (a.a !== b.a) return a.a - b.a;
          var va = a[sortCol], vb = b[sortCol];
          if (typeof va === "number" && typeof vb === "number") {{
            return sortDesc ? vb - va : va - vb;
          }}
          var sa = String(va), sb = String(vb);
          var cmp = sa.localeCompare(sb);
          return sortDesc ? -cmp : cmp;
        }});

        tbody.innerHTML = rows.map(function (j) {{
          var sk = ICON_TO_KEY[j.st] || "unknown";
          var ex = j.x.map(function (f) {{
            return '<a class="tag" href="' + esc(docUrl(f[0])) + '">' + esc(f[1]) + '</a>';
          }}).join("");
          var hasU = (j.u && j.u !== "null");
          var md = '<a class="tag" href="' + esc(docUrl(j.h)) + '">MD</a>';
          var u = md;
          var archTag = j.a ? '<span class="tag">archived</span>' : "";
          var scCls = j.s >= 75 ? " s-75" : (j.s >= 60 ? " s-60" : (j.s >= 0 && j.s <= 30 ? " s-low" : ""));
          var reqHtml = j.rq.length ? "<ul>" + j.rq.map(function (r) {{ return "<li>" + esc(r) + "</li>"; }}).join("") + "</ul>" : "-";
          var gapHtml = j.gp.length ? "<ul>" + j.gp.map(function (g) {{ return "<li>" + esc(g) + "</li>"; }}).join("") + "</ul>" : "-";
          var viaTag = (sk === "applied") ? '<span class="tag" style="margin-left:0.25rem;">' + esc(j.via || "公司網站") + '</span>' : "";
          return '<tr class="' + (j.a ? "arch" : "") + scCls + '">' +
            '<td class="st-cell"><span class="st" data-h="' + esc(j.h) + '" title="' + esc((STATUS_LABELS[sk] || sk) + (j.via ? " · " + j.via : "")) + '">' + j.st + '</span>' + viaTag + '</td>' +
            '<td class="title-cell"><a class="tag" style="margin-left:0;margin-right:.35rem;font-weight:650;" href="' + esc(j.pg) + '">' + esc(j.c) + '</a><a href="' + esc(hasU ? j.u : docUrl(j.h)) + '"' + (hasU ? ' target="_blank" rel="noopener noreferrer"' : '') + '>' + esc(j.t) + '</a> <span class="tag">' + esc(j.loc) + '</span>' + archTag + (j.tk === "manager" ? '<span class="tag">People Manager</span>' : j.tk === "lead" ? '<span class="tag">Team Lead</span>' : "") + u + ex + '</td>' +
            '<td class="score">' + (j.s >= 0 ? j.s : "-") + '</td>' +
            '<td class="req">' + reqHtml + '</td>' +
            '<td class="desc">' + esc(j.ds || "-") + '</td>' +
            '<td class="gap">' + gapHtml + '</td>' +
            '</tr>';
        }}).join("");

        summary.textContent = "顯示 " + rows.length + " / " + DATA.length + " 個職缺。點欄位名稱可排序，點狀態圖示可切換投遞狀態。";
      }}

      document.querySelectorAll(".loc-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeLoc = btn.getAttribute("data-loc");
          document.querySelectorAll(".loc-filter button").forEach(function (b) {{
            b.classList.toggle("on", b === btn);
          }});
          render();
        }});
      }});

      document.querySelectorAll(".track-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeTrack = btn.getAttribute("data-track");
          document.querySelectorAll(".track-filter button").forEach(function (b) {{ b.classList.toggle("on", b === btn); }});
          render();
        }});
      }});
      document.querySelectorAll(".level-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeLevel = btn.getAttribute("data-level");
          document.querySelectorAll(".level-filter button").forEach(function (b) {{
            b.classList.toggle("on", b === btn);
          }});
          render();
        }});
      }});

      document.querySelectorAll(".st-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeSt = btn.getAttribute("data-st");
          document.querySelectorAll(".st-filter button").forEach(function (b) {{
            b.classList.toggle("on", b === btn);
          }});
          render();
        }});
      }});

      coSelect.addEventListener("change", function () {{
        activeCo = coSelect.value;
        render();
      }});

      q.addEventListener("input", render);

      headers.forEach(function (th) {{
        th.addEventListener("click", function () {{
          var col = th.getAttribute("data-col");
          var current = th.getAttribute("aria-sort");
          sortDesc = current !== "descending";
          sortCol = col;
          headers.forEach(function (other) {{
            other.setAttribute("aria-sort", "none");
            other.querySelector(".arrow").textContent = "↕";
          }});
          th.setAttribute("aria-sort", sortDesc ? "descending" : "ascending");
          th.querySelector(".arrow").textContent = sortDesc ? "↓" : "↑";
          render();
        }});
      }});

      tbody.addEventListener("click", function (ev) {{
        var st = ev.target.closest(".st");
        if (!st) return;
        ev.stopPropagation();
        var h = st.getAttribute("data-h");
        if (openMenu && openMenu.parentNode === st.parentNode) {{
          closeMenu();
          return;
        }}
        closeMenu();
        var m = document.createElement("div");
        m.className = "st-menu";
        var opts = [
          ["not_applied", "⬜ 未投遞", ""],
          ["shortlisted", "⭐ 候選", ""],
          ["applied", "📤 已投遞 · 公司網站", "公司網站"],
          ["applied", "📤 已投遞 · 內推", "內推"],
          ["applied", "📤 已投遞 · HH", "HH"],
          ["applied", "📤 已投遞 · LinkedIn", "LinkedIn"],
          ["screening", "🔎 履歷篩選", ""],
          ["interviewing", "🗣️ 面試中", ""],
          ["offer", "🎉 錄取", ""],
          ["rejected", "❌ 婉拒", ""],
          ["withdrawn", "↩️ 撤回", ""],
          ["closed", "🔒 已關閉", ""]
        ];
        opts.forEach(function (o) {{
          var b = document.createElement("button");
          b.type = "button";
          b.textContent = o[1];
          b.onclick = function (e) {{
            e.stopPropagation();
            var job = DATA.find(function (j) {{ return j.h === h; }});
            if (job) {{
              job.st = STATUSES[o[0]];
              job.via = o[2];
              SAVED[h] = {{st: o[0], via: o[2]}};
              localStorage.setItem("jd_status_overrides", JSON.stringify(SAVED));
            }}
            closeMenu();
            render();
          }};
          m.appendChild(b);
        }});
        st.parentNode.appendChild(m);
        openMenu = m;
      }});

      document.addEventListener("click", closeMenu);
      render();
    }})();
  </script>
</body>
</html>
"""

(JD / "index.html").write_text(page, encoding="utf-8")

created_co = 0
all_dirs = sorted(set(j["dir"] for j in jobs))
for d_name in all_dirs:
    is_arch_only = not (JD / d_name).is_dir()
    co_dir = (JD / "archived" / d_name) if is_arch_only else (JD / d_name)
    if not co_dir.is_dir():
        continue
    up_prefix = "../../" if is_arch_only else "../"
    co_jobs = [j for j in jobs if j["dir"] == d_name]
    if not co_jobs:
        continue
    co_name = co_jobs[0]["c"]
    co_intro = COMPANY_INFO.get(d_name, f"{co_name} 的商業模式、主力產品與市場佈局。")
    careers_link = careers_link_html(d_name)
    careers_suffix = f"\n      {careers_link}" if careers_link else ""
    co_data = json.dumps(co_jobs, ensure_ascii=False).replace("</", "<\\/")
    co_page = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Montserrat:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet" />
  <meta name="referrer" content="no-referrer" />
  <title>{co_name} - JD Library</title>
  <style>
    :root {{ --bg:#f7f6f2;--card:#ffffff;--ink:#1f2933;--muted:#5c6b76;--line:#e6e2d8;--header:#f3f1eb;--link:#1a5f8a;--link-hover:#0f3f5c;--accent:#c45c26; }}
    * {{ box-sizing: border-box; }}
    body {{ margin:0;padding:2rem 1.25rem 3rem;font-family: "Montserrat", "Noto Sans TC", "PingFang TC", "Segoe UI", sans-serif;background:var(--bg);color:var(--ink);line-height: 1.8; }}
    main {{ max-width:1080px;margin:0 auto;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:1.75rem 1.5rem 1.25rem;box-shadow:0 8px 24px rgba(31,41,51,0.05); }}
    h1 {{ margin:0 0 0.4rem;font-size:1.45rem;font-weight:650; }}
    .meta {{ margin:0 0 1.1rem;color:var(--muted);font-size:0.92rem;display:flex;justify-content:space-between;flex-wrap:wrap;gap:.5rem; }}
    .co-intro {{ margin:0 0 1rem;padding:0.55rem 0.85rem;border:1px solid var(--line);border-radius:8px;background:#faf8f3;font-size:0.88rem;color:var(--ink); }}
    .co-intro summary {{ cursor:pointer;font-weight:600;color:var(--muted);user-select:none; }}
    .co-intro p {{ margin:0.45rem 0 0;line-height:1.55; }}
    .careers-link {{ font-size:0.9rem;font-weight:600;padding:0.15rem 0.6rem;border:1px solid var(--link);border-radius:999px;white-space:nowrap; }}
    .careers-link:hover {{ background:var(--link);color:#fff;text-decoration:none; }}
    .filters {{ display:flex;flex-wrap:wrap;gap:0.75rem;align-items:center;margin:0 0 1rem; }}
    .level-filter,.loc-filter,.st-filter,.track-filter {{ display:flex;flex-wrap:wrap;gap:0.45rem; }}
    .level-filter button,.loc-filter button,.st-filter button,.track-filter button {{ padding:0.35rem 0.8rem;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--ink);cursor:pointer;font:inherit;font-size:0.85rem; }}
    .level-filter button.on,.loc-filter button.on,.st-filter button.on,.track-filter button.on {{ background:var(--ink);color:#fff;border-color:var(--ink); }}
    .search {{ flex:1;min-width:180px;padding:0.38rem 0.7rem;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--ink);font:inherit;font-size:0.85rem;outline:none; }}
    .search:focus {{ border-color:var(--link); }}
    .table-wrap {{ overflow-x:auto;border:1px solid var(--line);border-radius:8px; }}
    table {{ width:100%;border-collapse:collapse;font-size:0.92rem; }}
    th,td {{ padding:0.65rem 0.75rem;text-align:left;border-bottom:1px solid var(--line);vertical-align:top; }}
    tbody tr:last-child td {{ border-bottom:none; }}
    th {{ background:var(--header);font-weight:650;white-space:nowrap;position:sticky;top:0;cursor:pointer;user-select:none;z-index:2; }}
    th:hover {{ background:#ebe7de; }}
    th .arrow {{ display:inline-block;margin-left:0.3rem;color:var(--muted);font-weight:400; }}
    th[aria-sort="descending"] .arrow,th[aria-sort="ascending"] .arrow {{ color:var(--accent); }}
    tbody tr:hover {{ background:#faf8f3; }}
    tbody tr.s-75 {{ background:#fef6dc; }}
    tbody tr.s-60 {{ background:#eaf4ec; }}
    tbody tr.s-low td {{ opacity:0.7; }}
    tbody tr.arch {{ opacity:0.55; }}
    td.score {{ font-variant-numeric:tabular-nums;font-weight:650;text-align:right;white-space:nowrap; }}
    th.score {{ text-align:right; }}
    td.st-cell {{ white-space:nowrap;position:relative; }}
    .st {{ cursor:pointer;display:inline-block;user-select:none; }}
    .st-menu {{ position:absolute;left:0.5rem;top:2.1rem;z-index:20;background:var(--card);border:1px solid var(--line);border-radius:6px;box-shadow:0 8px 20px rgba(31,41,51,0.14);padding:0.25rem;display:flex;flex-direction:column;min-width:140px; }}
    .st-menu button {{ border:none;background:none;text-align:left;padding:0.3rem 0.5rem;font:inherit;font-size:0.8rem;color:var(--ink);cursor:pointer;border-radius:4px;white-space:nowrap; }}
    .st-menu button:hover {{ background:var(--header); }}
    a {{ color:var(--link);text-decoration:none; }}
    a:hover {{ color:var(--link-hover);text-decoration:underline; }}
    .title-cell {{ min-width:15rem; }}
    td.req {{ min-width:14rem;font-size:0.85rem; }}
    td.req ul,td.gap ul {{ margin:0;padding-left:1.05rem; }}
    td.req li,td.gap li {{ margin:0.1rem 0; }}
    td.desc {{ min-width:13rem;font-size:0.85rem; }}
    td.gap {{ min-width:12rem;font-size:0.85rem;color:var(--muted); }}
    .tag {{ display:inline-block;margin-left:0.4rem;font-size:0.75rem;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:0 0.45rem;line-height:1.5;white-space:nowrap; }}
    .tag:hover {{ color:var(--link);border-color:var(--link);text-decoration:none; }}
    footer {{ margin-top:1rem;color:var(--muted);font-size:0.85rem; }}
    @media (max-width:720px) {{ body {{ padding: 0; }} main {{ border: 0; border-radius: 0; box-shadow: none; padding: 1rem 0.85rem 2.25rem; }} }}
  </style>
</head>
<body>
  <main>
    <div style="display:flex;align-items:baseline;flex-wrap:wrap;gap:0.75rem;margin:0 0 0.4rem;">
      <h1 style="margin:0;">{co_name} 職缺評分表</h1>
      <a href="{up_prefix}index.html" style="font-size:0.9rem;">← 回到 JD Library</a>{careers_suffix}
    </div>
    <div class="meta">
      <span id="summary">共 {len(co_jobs)} 個職缺</span>
    </div>
    <details class="co-intro">
      <summary>公司簡介：主要商業邏輯、目前主力與市場</summary>
      <p>{co_intro}</p>
    </details>
    <div class="filters" style="margin-bottom:0.75rem;">
      <div class="loc-filter view-tabs">
        <button type="button" data-view="jobs" class="on">職缺列表</button>
        <button type="button" data-view="companies">公司列表 ({len(groups)})</button>
      </div>
    </div>
    <div class="filters" id="job-filters">
      <div class="loc-filter">
        <button type="button" data-loc="all" class="on">全部地點</button>
        <button type="button" data-loc="新加坡">新加坡</button>
        <button type="button" data-loc="台灣">台灣</button>
        <button type="button" data-loc="澳洲">澳洲</button>
        <button type="button" data-loc="美國">美國</button>
        <button type="button" data-loc="日本">日本</button>
        <button type="button" data-loc="other">其他</button>
      </div>
      <div class="level-filter">
        <button type="button" data-level="all" class="on">全部職級</button>
        <button type="button" data-level="principal">Principal / Director / VP</button>
        <button type="button" data-level="staff">Staff / Lead / Manager</button>
        <button type="button" data-level="senior">Senior</button>
        <button type="button" data-level="junior">Junior</button>
      </div>
      <div class="track-filter">
        <button type="button" data-track="all" class="on">全部路線</button>
        <button type="button" data-track="ic">純 IC</button>
        <button type="button" data-track="lead">Team Lead (帶人不考核)</button>
        <button type="button" data-track="manager">People Manager (帶人要考核)</button>
      </div>
      <div class="st-filter">
        <button type="button" data-st="all" class="on">全部狀態</button>
        <button type="button" data-st="applied">已投遞</button>
        <button type="button" data-st="closed">已關閉</button>
        <button type="button" data-st="interviewing">面試中</button>
        <button type="button" data-st="result">面試結果</button>
      </div>
      <input class="search" id="q" placeholder="搜尋職稱 / 狀態..." />
    </div>
    <div class="table-wrap" id="jobs-wrap">
      <table id="jobs">
        <thead>
          <tr>
            <th data-col="st" data-type="text" aria-sort="none">狀態 <span class="arrow">↕</span></th>
            <th data-col="t" data-type="text" aria-sort="none">職稱 <span class="arrow">↕</span></th>
            <th class="score" data-col="s" data-type="number" aria-sort="descending">分數 <span class="arrow">↓</span></th>
            <th data-col="rq" data-type="text" aria-sort="none">基本需求 <span class="arrow">↕</span></th>
            <th data-col="ds" data-type="text" aria-sort="none">簡介 <span class="arrow">↕</span></th>
            <th data-col="gp" data-type="text" aria-sort="none">缺口 <span class="arrow">↕</span></th>
          </tr>
        </thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
    <div class="co-grid" id="co-grid" style="display:none;"></div>
    <footer>點欄位名稱可重新排序，點狀態圖示可切換投遞狀態。</footer>
  </main>
  <script>
    (function () {{
      var DATA = {co_data};
      var STATUSES = {STATUSES};
      var STATUS_LABELS = {STATUS_LABELS};
      var ICON_TO_KEY = {{}};
      Object.keys(STATUSES).forEach(function (k) {{ ICON_TO_KEY[STATUSES[k]] = k; }});
      var SAVED = JSON.parse(localStorage.getItem("jd_status_overrides") || "{{}}");
      DATA.forEach(function (j) {{
        var sv = SAVED[j.h];
        if (typeof sv === "string" && STATUSES[sv]) {{ j.st = STATUSES[sv]; j.via = sv === "applied" ? (j.via || "公司網站") : ""; }}
        else if (sv && typeof sv === "object" && STATUSES[sv.st]) {{ j.st = STATUSES[sv.st]; j.via = sv.via || ""; }}
      }});
      var tbody = document.getElementById("tbody");
      var q = document.getElementById("q");
      var summary = document.getElementById("summary");
      var headers = document.querySelectorAll("#jobs thead th");
      var activeLoc = "all", activeLevel = "all", activeTrack = "all", activeSt = "all", sortCol = "s", sortDesc = true, openMenu = null;
      // GitHub Pages (Jekyll) publishes x.md as x.html.
      function docUrl(p) {{ return p.replace(/\\.md$/, ".html"); }}
      function esc(x) {{ var d = document.createElement("div"); d.textContent = x; return d.innerHTML; }}
      function relPath(p) {{
        if ("{up_prefix}" === "../../") return p.indexOf("archived/{d_name}/") === 0 ? p.slice({len("archived/") + len(d_name) + 1}) : "../../" + p;
        return p.indexOf("{d_name}/") === 0 ? p.slice({len(d_name) + 1}) : "../" + p;
      }}
      function closeMenu() {{ if (openMenu) {{ openMenu.remove(); openMenu = null; }} }}
      function render() {{
        var kw = q.value.trim().toLowerCase();
        var rows = DATA.filter(function (j) {{
          if (activeLoc === "other" && ["新加坡", "台灣", "澳洲", "美國", "日本"].indexOf(j.loc) >= 0) return false;
          if (activeLoc !== "all" && activeLoc !== "other" && j.loc !== activeLoc) return false;
          if (activeLevel !== "all" && j.lv !== activeLevel) return false;
          if (activeTrack !== "all" && j.tk !== activeTrack) return false;
          if (activeSt !== "all") {{
            var sk = ICON_TO_KEY[j.st] || "";
            if (activeSt === "applied" && sk !== "applied") return false;
            if (activeSt === "closed" && sk !== "closed") return false;
            if (activeSt === "interviewing" && sk !== "screening" && sk !== "interviewing") return false;
            if (activeSt === "result" && sk !== "offer" && sk !== "rejected" && sk !== "withdrawn") return false;
          }}
          if (kw && (j.t + " " + j.loc + " " + j.st).toLowerCase().indexOf(kw) < 0) return false;
          return true;
        }});
        rows.sort(function (a, b) {{
          if (a.a !== b.a) return a.a - b.a;
          var va = a[sortCol], vb = b[sortCol];
          if (typeof va === "number" && typeof vb === "number") return sortDesc ? vb - va : va - vb;
          var cmp = String(va).localeCompare(String(vb));
          return sortDesc ? -cmp : cmp;
        }});
        tbody.innerHTML = rows.map(function (j) {{
          var sk = ICON_TO_KEY[j.st] || "unknown";
          var ex = j.x.map(function (f) {{ return '<a class="tag" href="' + esc(docUrl(relPath(f[0]))) + '">' + esc(f[1]) + '</a>'; }}).join("");
          var hasU = (j.u && j.u !== "null");
          var md = '<a class="tag" href="' + esc(docUrl(relPath(j.h))) + '">MD</a>';
          var u = md;
          var archTag = j.a ? '<span class="tag">archived</span>' : "";
          var scCls = j.s >= 75 ? " s-75" : (j.s >= 60 ? " s-60" : (j.s >= 0 && j.s <= 30 ? " s-low" : ""));
          var reqHtml = j.rq.length ? "<ul>" + j.rq.map(function (r) {{ return "<li>" + esc(r) + "</li>"; }}).join("") + "</ul>" : "-";
          var gapHtml = j.gp.length ? "<ul>" + j.gp.map(function (g) {{ return "<li>" + esc(g) + "</li>"; }}).join("") + "</ul>" : "-";
          var viaTag = (sk === "applied") ? '<span class="tag" style="margin-left:0.25rem;">' + esc(j.via || "公司網站") + '</span>' : "";
          return '<tr class="' + (j.a ? "arch" : "") + scCls + '">' +
            '<td class="st-cell"><span class="st" data-h="' + esc(j.h) + '" title="' + esc((STATUS_LABELS[sk] || sk) + (j.via ? " · " + j.via : "")) + '">' + j.st + '</span>' + viaTag + '</td>' +
            '<td class="title-cell"><a href="' + esc(hasU ? j.u : docUrl(relPath(j.h))) + '"' + (hasU ? ' target="_blank" rel="noopener noreferrer"' : '') + '>' + esc(j.t) + '</a> <span class="tag">' + esc(j.loc) + '</span>' + archTag + (j.tk === "manager" ? '<span class="tag">People Manager</span>' : j.tk === "lead" ? '<span class="tag">Team Lead</span>' : "") + u + ex + '</td>' +
            '<td class="score">' + (j.s >= 0 ? j.s : "-") + '</td>' +
            '<td class="req">' + reqHtml + '</td>' +
            '<td class="desc">' + esc(j.ds || "-") + '</td>' +
            '<td class="gap">' + gapHtml + '</td>' +
            '</tr>';
        }}).join("");
        summary.textContent = "顯示 " + rows.length + " / " + DATA.length + " 個職缺";
      }}
      document.querySelectorAll(".loc-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeLoc = btn.getAttribute("data-loc");
          document.querySelectorAll(".loc-filter button").forEach(function (b) {{ b.classList.toggle("on", b === btn); }});
          render();
        }});
      }});
      document.querySelectorAll(".track-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeTrack = btn.getAttribute("data-track");
          document.querySelectorAll(".track-filter button").forEach(function (b) {{ b.classList.toggle("on", b === btn); }});
          render();
        }});
      }});
      document.querySelectorAll(".level-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeLevel = btn.getAttribute("data-level");
          document.querySelectorAll(".level-filter button").forEach(function (b) {{ b.classList.toggle("on", b === btn); }});
          render();
        }});
      }});
      document.querySelectorAll(".st-filter button").forEach(function (btn) {{
        btn.addEventListener("click", function () {{
          activeSt = btn.getAttribute("data-st");
          document.querySelectorAll(".st-filter button").forEach(function (b) {{ b.classList.toggle("on", b === btn); }});
          render();
        }});
      }});
      q.addEventListener("input", render);
      headers.forEach(function (th) {{
        th.addEventListener("click", function () {{
          sortCol = th.getAttribute("data-col");
          sortDesc = th.getAttribute("aria-sort") !== "descending";
          headers.forEach(function (o) {{ o.setAttribute("aria-sort", "none"); o.querySelector(".arrow").textContent = "↕"; }});
          th.setAttribute("aria-sort", sortDesc ? "descending" : "ascending");
          th.querySelector(".arrow").textContent = sortDesc ? "↓" : "↑";
          render();
        }});
      }});
      tbody.addEventListener("click", function (ev) {{
        var st = ev.target.closest(".st");
        if (!st) return;
        ev.stopPropagation();
        var h = st.getAttribute("data-h");
        if (openMenu && openMenu.parentNode === st.parentNode) {{ closeMenu(); return; }}
        closeMenu();
        var m = document.createElement("div");
        m.className = "st-menu";
        var opts = [
          ["not_applied", "⬜ 未投遞", ""],
          ["shortlisted", "⭐ 候選", ""],
          ["applied", "📤 已投遞 · 公司網站", "公司網站"],
          ["applied", "📤 已投遞 · 內推", "內推"],
          ["applied", "📤 已投遞 · HH", "HH"],
          ["applied", "📤 已投遞 · LinkedIn", "LinkedIn"],
          ["screening", "🔎 履歷篩選", ""],
          ["interviewing", "🗣️ 面試中", ""],
          ["offer", "🎉 錄取", ""],
          ["rejected", "❌ 婉拒", ""],
          ["withdrawn", "↩️ 撤回", ""],
          ["closed", "🔒 已關閉", ""]
        ];
        opts.forEach(function (o) {{
          var b = document.createElement("button");
          b.type = "button";
          b.textContent = o[1];
          b.onclick = function (e) {{
            e.stopPropagation();
            var job = DATA.find(function (j) {{ return j.h === h; }});
            if (job) {{ job.st = STATUSES[o[0]]; job.via = o[2]; SAVED[h] = {{st: o[0], via: o[2]}}; localStorage.setItem("jd_status_overrides", JSON.stringify(SAVED)); }}
            closeMenu();
            render();
          }};
          m.appendChild(b);
        }});
        st.parentNode.appendChild(m);
        openMenu = m;
      }});
      document.addEventListener("click", closeMenu);
      render();
    }})();
  </script>
</body>
</html>
"""
    (co_dir / "index.html").write_text(co_page, encoding="utf-8")
    created_co += 1

print(total, len(groups), f"company_pages={created_co}")
