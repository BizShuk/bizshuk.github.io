---
company: "Microsoft"
title: "Cybersecurity Infrastructure Engineer"
department: "Detection and Response Team (DART), Customer Experience and Success (CE&S)"
role_type: ic
role_facing: customer_facing
domain: security
job_post_id: "200067589"
url: "https://apply.careers.microsoft.com/careers/job/1970393557074611"
source: direct
posted: 2026-11-17
expiry: null
fetched: 2026-12-11
created: 2026-12-11
min_years: 5
education: bachelor_stem
score: 22
status: not_applied
status_updated: 2026-12-11
---
# Microsoft - Cybersecurity Infrastructure Engineer

[← 回到 Microsoft 職缺評分表](index.html)

> ## 評估摘要 (Evaluation Summary)
>
> `評估日期`: 2026-12-11, 對照 [Resume.md](../../Resume.md)
>
> `匹配度 (Profile Matching Score)`: `22 / 100`
>
> `結論`: DART 事件中負責身分與基礎設施復原的工程師, 主戰場是被入侵的 `Active Directory`, `Entra ID` 與 Tier 0 環境. 學歷, 年資, 腳本與值班達標, 但核心是 Windows 身分基礎設施與身分攻擊手法, 履歷是 Linux / Kubernetes / AWS 棧, 沒有這塊. 屬職涯類型缺口.
>
> `符合的部分`:
>
> - `relevant degree in Computer Science ... AND 5+ years of industry experience`: CS 學士與碩士, 12 年以上.
> - `script or automate recovery, validation or analysis tasks using PowerShell or similar tools`: Bash, Ansible, Terraform 自動化. 不是 PowerShell, 原文寫 `or similar`, 算命中.
> - `infrastructure recovery ... under operational pressure`: 跨資料中心災備框架 (RPO ≤1 分鐘, RTO 5 分鐘), 生產 DB 中斷處理. 是可用性復原, 不是入侵後復原.
> - `on-call and follow-the-sun coverage`: 約 3.5 年 on-call.
>
> `不符合的部分`:
>
> - `hands-on experience with Active Directory, Entra ID or other enterprise identity platforms`: 沒有. 履歷的身分相關只有 JWT 退訂流程與 KMS.
> - `identity-related attack techniques` (`Golden Ticket`, `Pass-the-Hash`, `Kerberoasting`, 權限提升, 橫向移動): 沒有.
> - `post-breach hardening decisions`: 沒有入侵後的加固決策經驗.
> - `Windows Server infrastructure, DNS, DHCP, Group Policy ... hybrid identity`: 沒有 Windows 伺服器與網域管理經驗.
> - `explain ... to customers`: 只有內部利害關係人.
> - 加分項的 Defender XDR, Sentinel, Graph, SIEM / SOAR / EDR, 資安或身分證照: 全部沒有. Azure 只在 TSMC 用過 Azure DevOps.
>
> `投遞前必問`:
>
> - 無. 依目前履歷不建議投遞, 保留作門檻參照.

## 基本資訊 (Basics)

| 項目 | 內容 |
| --- | --- |
| 公司 (Company) | Microsoft |
| 職稱 (Title) | Cybersecurity Infrastructure Engineer |
| 部門 (Department) | Detection and Response Team (DART), Customer Experience and Success (CE&S) |
| 角色類型 (Role Type) | `ic` · `customer_facing` · `security` |
| 地點 (Location) | 新加坡. 官方頁: `0 days / week in-office – remote`, 出差 `25-50%`, Full-Time |
| 職缺編號 (Job Post ID) | `200067589` |
| 原始連結 (Original Link) | [Microsoft Careers `200067589`](https://apply.careers.microsoft.com/careers/job/1970393557074611) |
| 薪酬 (Package) | 未公開 |
| 最低年資 (Min Experience) | `5 年`以上業界經驗 |
| 學歷要求 (Min Qualification) | CS, 資安, 統計, 數學或相關學位, 或資安, 基礎設施工程, IR 或相關營運的同等實務經驗 |
| 投遞狀態 (Status) | `not_applied` (更新於 2026-12-11) |
| 抓取日期 (Fetched) | 2026-12-11 |
| 建立日期 (Created) | 2026-12-11 |

## 團隊背景 (Team Context)

DART 是許多客戶在資安事件中的第一個求助窗口. 這個角色帶基礎設施復原與身分圍堵 (identity containment) 工作流, 與 lead investigator, threat hunter, reverse engineer 與 incident coordinator 合作, 讓客戶在調查, 圍堵與快速復原之間做出有證據的復原決策. 團隊全球分散, 參與塑造 `Defender Experts Cybersecurity Incident Response`.

同團隊新加坡職缺: [Cybersecurity Incident Response Lead](cybersecurity_incident_response_lead.dart.md), [Senior Cybersecurity Threat Hunter](senior_cybersecurity_threat_hunter.dart.md).

## 崗位職責 (Responsibilities)

- 為身分, 目錄, 特權存取與企業基礎設施工作流設定復原目標, 技術優先序與證據需求.
- 主導或支援被入侵的 `Active Directory`, `Entra ID`, `Tier 0` 與混合基礎設施的圍堵與復原.
- 評估入侵範圍, 復原準備度, 信任關係, 特權存取路徑與安全控制缺口; 釐清已知, 未知與還需驗證的部分.
- 指揮或引導兼顧圍堵, 復原急迫性, 證據保全與客戶業務限制的技術回應.
- 蒐集, 保全與分析支援調查, 圍堵與復原決策所需的基礎設施與身分證據.
- 作為基礎設施復原的技術窗口, 向客戶技術團隊, 高層與內部利害關係人簡報發現, 優先序與決策選項.
- 及早找出技能, 存取, 遙測與資源缺口, 與 incident coordinator 及主管解決相依, 升級交付風險.
- 維護技術文件與 `follow-the-sun` 交接, 支援最終報告與檢討.
- 參與主動服務, 如入侵評估 (compromise assessment), 身分安全態勢檢視與基礎設施韌性改善.
- 參與排定的 on-call 與 `follow-the-sun` 值班, 含週末與假日; 準時完成整備, 合規, 工時, 費用與差旅義務.

## 任職要求 (Requirements)

`硬性要求 (Must-have)` — 原文 `Required / Minimum Qualifications`:

- CS, 資安, 統計, 數學或相關學位, 或資安, 基礎設施工程, IR 或相關營運的同等實務經驗, 並有 `5 年`以上業界經驗.
- 在複雜企業環境中使用 `Active Directory`, `Entra ID` 或其他企業身分平台的實作經驗.
- 深入理解身分相關攻擊手法, 含 `Golden Ticket`, `Pass-the-Hash`, `Kerberoasting`, 憑證竊取, 權限提升與橫向移動.
- 在營運壓力下支援身分復原, 基礎設施復原與入侵後加固決策的經驗.
- 熟悉 `Windows Server` 基礎設施, DNS, DHCP, `Group Policy`, 特權存取與混合身分相依.
- 能以 `PowerShell` 或類似工具撰寫腳本或自動化復原, 驗證或分析任務.
- 能向客戶與內部利害關係人清楚說明技術發現, 相依, 風險與殘餘不確定性.
- 能依業務需要偶爾在晚間, 夜間, 週末與國定假日工作.

`加分要求 (Preferred)` — 原文 `Preferred Qualifications`:

- 資安事件回應, 數位鑑識, 威脅獵捕或企業復原經驗.
- 熟悉 `Microsoft Defender XDR`, `Microsoft Sentinel`, `Entra ID`, `Microsoft Graph`, Azure, Windows 安全事件與第三方 SIEM / SOAR 或 EDR.
- 在高壓客戶面向 IR 中帶基礎設施工作流.
- 把技術限制轉成實際回應計畫與給高層的建議.
- 資安, 身分, 雲或 IR 相關證照, 或同等實務.
- 強化基礎設施回應能力的研究, 分析自動化, 資料品質改善或技術指導.

`其他條件 (Other)`:

- 需通過 `Microsoft Cloud Background Check`, 到職或轉調時一次, 之後每兩年一次; 另可能有客戶或政府審查.
- 原文: 職缺至少開放 5 天, 持續收件直到補滿.
- Equal opportunity employer, 可申請宗教或身心障礙調整.

## 角色評估 (Role Assessment)

`評估日期`: 2026-12-11

| 面向 | 判斷 | 依據 |
| --- | --- | --- |
| 真實職級 | 資深 IC, 在事件中帶身分與基礎設施工作流 | `原文`: `Individual Contributor`, lead infrastructure recovery and identity containment workstreams |
| 影響範圍 (Scope) | 單一客戶事件的身分與基礎設施復原, 加上主動式評估服務 | `原文` |
| 組織位置 | 服務營收單位 (CE&S 事件回應與主動服務) | `原文`: proactive services such as compromise assessments |
| 業務壓力 | 亞太身分入侵事件的復原產能 | `推論`: 新加坡同時開 IR Lead, Threat Hunter 與本職 |
| 成長天花板 | Principal 基礎設施復原或 Lead Investigator | `推論` |
| 風險與紅旗 | 排定值班含週末與假日, 出差 `25-50%`, 每兩年重做背景審查 | `原文` |

`角色本質`: 被入侵的 Windows 身分基礎設施的救火與重建工程師, 對客戶負責復原決策.

## 機會 (Opportunities)

- `能力資產`: AD / Entra 身分復原與身分攻擊實戰, 對外高層簡報. 履歷目前都沒有.
- `軌道轉換`: 身分與基礎設施資安軌道. 與履歷的 Linux / 雲原生棧距離遠.
- `市場訊號`: 無.
- `槓桿與網絡`: DART 與 Entra / Defender 產品線網絡.

## 路線圖 (Roadmap)

`投遞前 (0-2 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 不投. 若日後要走身分安全, 先在實驗環境做一次 AD 架設, `Kerberoasting` 攻擊與復原演練 | 無固定時間 | repo 內的演練筆記 |

`面試 (2-6 週)`:

| 動作 | 時間窗 | 驗收 |
| --- | --- | --- |
| 不適用 | 無 | 無 |

`到職 90 天`:

| 階段 | 可交付成果 | 對準的業務壓力 |
| --- | --- | --- |
| 30 天 | 不適用 | 無 |
| 60 天 | 不適用 | 無 |
| 90 天 | 不適用 | 無 |

`1-3 年`:

```mermaid
flowchart LR
    A["現在: 後端 Tech Lead"] -->|"補 Windows 身分基礎設施"| B["身分 / 基礎設施資安工程"]
    B -->|"累積入侵復原實戰"| C["本職缺"]
```

到達下一步所需的證據:

- AD / Entra 的實際管理或復原經驗, 以及至少一次入侵後加固.

## 我的對位敘事 (Positioning Angle)

不投遞. 跨資料中心災備與 RTO 5 分鐘是真實的復原能力, 但對象是 Linux 資料層; 這份職缺的門檻是 Windows 身分基礎設施, 用災備經驗對位會在第一題被追問 AD 而斷掉.
