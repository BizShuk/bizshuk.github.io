#!/usr/bin/env python3
"""Verify the structure and teaching contract of the A/B curriculum."""

from __future__ import annotations

import ast
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TUTORIALS = ROOT / "docs" / "tutorials"
CAPSTONE_DATA_PATH = TUTORIALS / "data" / "capstone-experiment.csv"
CAPSTONE_MANIFEST_PATH = (
    TUTORIALS / "data" / "capstone-evidence-manifest.json"
)

REQUIRED_FILES = [
    ROOT / "README.md",
    ROOT / "README.business.md",
    ROOT / "CLAUDE.md",
    ROOT / "AGENTS.md",
    ROOT / "README.todo",
    ROOT / "docs" / "terminology.md",
    ROOT / "docs" / "memory" / "README.md",
    TUTORIALS / "README.md",
    TUTORIALS / "references.md",
    TUTORIALS / "templates" / "experiment-packet.md",
    TUTORIALS / "data" / "capstone-experiment.csv",
    CAPSTONE_MANIFEST_PATH,
    TUTORIALS / "1.0.0-experimentation-lifecycle.md",
    TUTORIALS / "1.1.0-causal-question-hypothesis-estimand.md",
    TUTORIALS / "1.2.0-randomization-and-design-families.md",
    TUTORIALS / "1.3.0-metrics-and-instrumentation.md",
    TUTORIALS / "1.4.0-effect-uncertainty-and-power.md",
    TUTORIALS / "1.5.0-experiment-operation-and-quality.md",
    TUTORIALS / "1.6.0-analysis-readout-and-decision.md",
    TUTORIALS / "1.7.0-validity-ethics-and-advanced-map.md",
    TUTORIALS / "1.8.0-breadth-integration-gate.md",
    TUTORIALS / "2.1.0-design-power-and-variance-reduction.md",
    TUTORIALS / "2.2.0-estimation-testing-and-multiplicity.md",
    TUTORIALS / "2.3.0-complex-experiment-environments.md",
    TUTORIALS / "2.4.0-platform-governance-and-learning-system.md",
    TUTORIALS / "3.0.0-capstone-end-to-end-experiment.md",
    ROOT / "scripts" / "reproduce_capstone.py",
]

REQUIRED_TUTORIAL_SECTIONS = [
    "## 本章成果",
    "## 常見錯誤",
    "## 自我檢核",
    "## 退出條件",
    "## 術語解釋 (Terminology)",
    "## 參考來源",
]

REQUIRED_TUTORIAL_METADATA = [
    "版本：",
    "層級：",
    "前置章節：",
    "進入條件：",
    "下一步：",
]

REQUIRED_PREREQUISITE_MARKERS = {
    "1.0.0-experimentation-lifecycle.md": (),
    "1.1.0-causal-question-hypothesis-estimand.md": ("1.0.0",),
    "1.2.0-randomization-and-design-families.md": ("1.1.0",),
    "1.3.0-metrics-and-instrumentation.md": ("1.2.0",),
    "1.4.0-effect-uncertainty-and-power.md": ("1.3.0",),
    "1.5.0-experiment-operation-and-quality.md": ("1.4.0",),
    "1.6.0-analysis-readout-and-decision.md": ("1.5.0",),
    "1.7.0-validity-ethics-and-advanced-map.md": ("1.6.0",),
    "1.8.0-breadth-integration-gate.md": (
        "1.0.0",
        "1.1.0",
        "1.2.0",
        "1.3.0",
        "1.4.0",
        "1.5.0",
        "1.6.0",
        "1.7.0",
    ),
    "2.1.0-design-power-and-variance-reduction.md": ("1.8.0",),
    "2.2.0-estimation-testing-and-multiplicity.md": ("1.8.0", "2.1.0"),
    "2.3.0-complex-experiment-environments.md": (
        "1.8.0",
        "2.1.0",
        "2.2.0",
    ),
    "2.4.0-platform-governance-and-learning-system.md": (
        "1.8.0",
        "2.3.0",
    ),
    "3.0.0-capstone-end-to-end-experiment.md": (
        "1.8.0",
        "2.1.0",
        "2.2.0",
        "2.3.0",
        "2.4.0",
    ),
}

CURRICULUM_FILENAMES = tuple(REQUIRED_PREREQUISITE_MARKERS)

CORE_TERMS = [
    "反事實",
    "估計目標",
    "隨機指派",
    "指派單位",
    "意向處置效果",
    "曝露",
    "主要指標",
    "護欄指標",
    "樣本比例不符",
    "信賴區間",
    "檢定力",
    "最小可偵測效果",
    "實用門檻",
    "多重檢定",
    "序列檢定",
    "CUPED",
    "干擾",
    "群集隨機實驗",
    "切換實驗",
    "準實驗",
    "觸發式分析",
    "時間至事件結果",
    "辛普森悖論",
    "部分因子設計",
    "資料血緣",
    "身分生命週期",
    "可及性",
    "服務水準目標",
    "實驗組合",
    "風險登錄表",
]

# Each tuple is one required concept. Its regex accepts only harmless
# language or typography variants, so prose can evolve without dropping scope.
REQUIRED_CONCEPT_MARKERS: dict[str, tuple[tuple[str, str], ...]] = {
    "1.3.0-metrics-and-instrumentation.md": (
        (
            "身分生命週期 (identity lifecycle)",
            r"(?:身分生命週期|identity\s+lifecycle)",
        ),
        (
            "身分 mapping 版本",
            r"(?:mapping[_\s-]*version|identity[_\s-]*map[_\s-]*version|"
            r"(?:身分|identity)[^\n]{0,80}(?:版本|versioned))",
        ),
        (
            "身分／mapping cardinality",
            r"(?:(?:身分|identity|mapping)[^\n]{0,80}cardinality|"
            r"cardinality[^\n]{0,80}(?:身分|identity|mapping))",
        ),
    ),
    "1.6.0-analysis-readout-and-decision.md": (
        (
            "辛普森悖論 (Simpson's paradox)",
            r"(?:辛普森悖論|Simpson(?:'s|’s)?\s+paradox)",
        ),
        (
            "方向反轉案例的 −32pp",
            r"(?:−|-|–)\s*32\s*(?:pp|percentage\s+points?)",
        ),
        (
            "標準化 (standardization)",
            r"(?:標準化|standardization)",
        ),
        (
            "處置後選擇 (post-treatment selection)",
            r"(?:處置後選擇|post[\s-]*treatment\s+selection)",
        ),
    ),
    "1.7.0-validity-ethics-and-advanced-map.md": (
        ("WCAG", r"\bWCAG(?:\s*2\.2)?\b"),
        ("鍵盤操作", r"(?:鍵盤|keyboard(?:-only)?)"),
        ("螢幕閱讀器", r"(?:螢幕閱讀器|screen\s+reader)"),
        ("倫理 (ethics)", r"(?:倫理|ethics)"),
        ("可及性 (accessibility)", r"(?:可及性|無障礙|accessibility)"),
    ),
    "2.1.0-design-power-and-variance-reduction.md": (
        (
            "2^(4-1) 半因子設計",
            r"2\s*\^\s*\(\s*4\s*-\s*1\s*\)",
        ),
        (
            "生成元 D=ABC",
            r"\bD\s*=\s*A\s*(?:[×*]\s*)?B\s*(?:[×*]\s*)?C\b",
        ),
        (
            "別名結構 (alias structure)",
            r"(?:別名(?:結構|混淆)|alias(?:ing|\s+structure))",
        ),
        (
            "Resolution IV",
            r"(?:Resolution|解析度)\s*IV\b",
        ),
        (
            "折疊追加設計 (foldover design)",
            r"(?:折疊追加設計|foldover(?:\s+design)?)",
        ),
    ),
    "2.2.0-estimation-testing-and-multiplicity.md": (
        (
            "觸發式分析 (triggered analysis)",
            r"(?:觸發式分析|triggered\s+analysis)",
        ),
        (
            "all-up 效果 tau_all",
            r"\btau[_\s-]*all\b",
        ),
        (
            "Kaplan–Meier",
            r"Kaplan[\s–—-]*Meier",
        ),
        ("RMST", r"\bRMST\b"),
        (
            "競爭風險 (competing risks)",
            r"(?:競爭風險|competing\s+risks?)",
        ),
    ),
    "2.3.0-complex-experiment-environments.md": (
        ("Team-Draft", r"Team[\s–—-]*Draft"),
        ("IPS", r"\bIPS\b"),
        ("SNIPS", r"\bSNIPS\b"),
        (
            "雙重穩健估計 (DR)",
            r"(?:雙重穩健|doubly\s+robust|\bDR\b)",
        ),
        (
            "差異中的差異 (DiD)",
            r"(?:差異中的差異|difference[\s-]*in[\s-]*differences|\bDiD\b)",
        ),
        (
            "迴歸不連續設計 (RDD)",
            r"(?:迴歸不連續設計|regression\s+discontinuity|\bRDD\b)",
        ),
        (
            "合成控制 (Synthetic Control)",
            r"(?:合成控制|synthetic\s+control|\bSCM\b)",
        ),
    ),
    "2.4.0-platform-governance-and-learning-system.md": (
        (
            "指派契約 (assignment contract)",
            r"(?:指派契約|assignment(?:[_\s-]*contract))",
        ),
        (
            "設定契約 (configuration contract)",
            r"(?:設定契約|config(?:uration)?(?:[_\s-]*contract))",
        ),
        (
            "指標契約 (metric contract)",
            r"(?:指標契約|metric(?:[_\s-]*contract))",
        ),
        (
            "身分生命週期 (identity lifecycle)",
            r"(?:身分生命週期|identity\s+lifecycle)",
        ),
        (
            "實驗組合 (experiment portfolio)",
            r"(?:實驗組合|experiment\s+portfolio|\bportfolio\b)",
        ),
        (
            "核准狀態機 (approval state machine)",
            r"(?:核准[^\n]{0,30}狀態機|approval\s+state\s+machine)",
        ),
        (
            "服務水準目標 (SLO)",
            r"(?:服務水準目標|\bSLO\b)",
        ),
        (
            "竄改可偵測證據 (tamper-evident evidence)",
            r"(?:竄改可偵測|tamper[\s-]*evident)",
        ),
        ("主張狀態 superseded", r"\bsuperseded\b"),
        ("主張狀態 invalidated", r"\binvalidated\b"),
        ("主張狀態 deprecated", r"\bdeprecated\b"),
    ),
    "3.0.0-capstone-end-to-end-experiment.md": (
        (
            "evidence manifest",
            r"(?:capstone-evidence-manifest\.json|evidence\s+manifest)",
        ),
        ("AGGREGATE_REPRODUCTION", r"\bAGGREGATE_REPRODUCTION\b"),
        ("CASE_ASSERTION", r"\bCASE_ASSERTION\b"),
        ("case_evidence_contract", r"\bcase_evidence_contract\b"),
        ("data_quality_premises", r"\bdata_quality_premises\b"),
        ("statistical_recommendation", r"\bstatistical_recommendation\b"),
        ("governance_gate", r"\bgovernance_gate\b"),
        ("decision", r"\bdecision\b"),
    ),
}

DEPRECATED_TERMS = {
    "隨機分派": "隨機指派",
    "樣本比例不匹配": "樣本比例不符",
    "意向治療": "意向處置",
    "控制組": "對照組",
    "最小有業務意義效果": "實用門檻",
    "最小有價值效果": "實用門檻",
    "MVE": "實用門檻",
    "內群相關係數": "群內相關係數",
    "叢集內相關係數": "群內相關係數",
    "異質處置效果": "處置效果異質性",
    "內部有效性": "內部效度",
    "外部有效性": "外部效度",
    "非劣性界線": "非劣效界線",
    "平均處置效應": "平均處置效果",
    "條件平均處置效應": "條件平均處置效果",
    "可證偽假設": "可否證假設",
    "延續效應": "殘留效應",
    "交錯比較": "互插實驗",
    "實務等效區間": "實務等效區域",
    "處理組": "處置組",
    "統計結論有效性": "統計結論效度",
    "建構有效性": "建構效度",
    "實務門檻": "實用門檻",
    "曝光": "曝露",
}

CAPSTONE_GUARDRAILS = {
    "account_deletion_7d": {
        "baseline": "0.012",
        "minimum_per_arm": "5,865",
        "upper_bound": "+0.362",
    },
    "editor_error_user": {
        "baseline": "0.005",
        "minimum_per_arm": "3,845",
        "upper_bound": "+0.245",
    },
    "support_contact_7d": {
        "baseline": "0.015",
        "minimum_per_arm": "5,075",
        "upper_bound": "+0.417",
    },
}

CAPSTONE_QA_IDS = {
    "assignment_uniqueness",
    "variant_stability",
    "temporal_ordering",
    "eligibility_exclusions",
    "event_dedup",
    "template_exclusion",
    "version_allowlist",
    "outcome_maturity",
    "aggregate_reconciliation",
    "source_completeness",
}
CAPSTONE_QA_CONTRACT_SHA256 = {
    "assignment_uniqueness": (
        "2fd1227b4601db82cb4780fd7db27f256c380c2e4288c34e552de86a62ea8b3a"
    ),
    "variant_stability": (
        "1ff32ae5e7690361c48fb0c80e6b253a4373faad916f9f3edf460e91132fc0cf"
    ),
    "temporal_ordering": (
        "333e8dad1b27989f4884df5ed51de3605ab806d3da167aa446ed5f17c36a052e"
    ),
    "eligibility_exclusions": (
        "88ed5b8960c45fa734277326aebaf3289a3f8a2bfd570afb25f03e9061310515"
    ),
    "event_dedup": (
        "5bde86d1b9fe8f211a4b0d29833adec59b0646beb9fb03b0947afd707f737586"
    ),
    "template_exclusion": (
        "8f7c7c44af4d497a12a92b67157afee9f381ae5b0b64b87dc861b7c8ce6b48f9"
    ),
    "version_allowlist": (
        "b05c1aba23f6344c5645d3d28c9a6dbf989a7065763ac03e108c69588e42fe70"
    ),
    "outcome_maturity": (
        "cfa595ac1000a051a8baa794c9b0697fb1a0fe2386d1404c8ebb4202f13fd874"
    ),
    "aggregate_reconciliation": (
        "cfddc7d1d636db7ae968d3f66b4dc80cc629565184aea41f9d698c85c3912c0b"
    ),
    "source_completeness": (
        "833d70cdc5e5356c350fa22a07658f969d48c4a613452f02697dde6271dad345"
    ),
}

CAPSTONE_GOVERNANCE_DOMAINS = {
    "privacy",
    "ethics",
    "security",
    "fairness",
    "accessibility",
    "reversibility",
}
CAPSTONE_GOVERNANCE_CONTRACT_SHA256 = {
    "privacy": (
        "fa2096d4903c4a08ca87ceb8c3a998fb5da03e9deb4e61c5f6a0f7958c15a10a"
    ),
    "ethics": (
        "991ff27dfd0792ba1a15748dab27f2117ba45ac1f5338c7d104a4771a37728f4"
    ),
    "security": (
        "3c511bb295cd2de6edeffbf43a220c721c9bdab325c970b3a4ceb7ac90e2598a"
    ),
    "fairness": (
        "69ea8f60b0d382100c0d606b5d0247969adb301c485b6adfcb602cba356e6edd"
    ),
    "accessibility": (
        "171e6e9f505dd56317c8717ba1ec694146bfe76a4b6987d870b44dd37f339315"
    ),
    "reversibility": (
        "07c26da2271086db3184de2c50ce0cb67bdc4286011f59231d2476c2462ad716"
    ),
}

CAPSTONE_APPLICABILITY = {
    "fixed_ab": ("APPLICABLE", True),
    "triggered": ("NOT_APPLICABLE", False),
    "survival": ("NOT_APPLICABLE", False),
    "cuped": ("NOT_APPLICABLE", False),
    "sequential": ("NOT_APPLICABLE", False),
    "bayesian": ("NOT_APPLICABLE", False),
    "hte": ("NOT_APPLICABLE", False),
    "interference": ("NOT_APPLICABLE", False),
    "interleaving": ("NOT_APPLICABLE", False),
    "bandit": ("NOT_APPLICABLE", False),
    "quasi": ("NOT_APPLICABLE", False),
    "fractional_factorial": ("NOT_APPLICABLE", False),
}
CAPSTONE_APPLICABILITY_CONTRACT_SHA256 = {
    "fixed_ab": (
        "e377794ddf6717e9ac40be8846d178bd6c4e0b8036863bb3b2bbc50bb5fa9289"
    ),
    "triggered": (
        "034f060419bdfdefebd4f930e5c5f2da967e39e0b7c13b6a0b79d16c94dee86b"
    ),
    "survival": (
        "016042608daf45a57c92f18b2b286ef465bdfa21dc974515bcb8d00f9d6430b2"
    ),
    "cuped": (
        "cf6fa9dc338195766fdbe79c5fb83fdb645bc5f87d5b30585c9962b68192b460"
    ),
    "sequential": (
        "bb4387020eb050d2f1808e52f05003b47489836e3a8e5c28c583bf2d991c1e9d"
    ),
    "bayesian": (
        "c35999eec6d344c4c33c7f47f89572c419556ff15c33e5d7e413bd5148a86893"
    ),
    "hte": (
        "328ba1543ed8ac2b617ff4a9ea299df947d3f7802d7e659451195cc730426b58"
    ),
    "interference": (
        "4e146dd774ce8062764334ac8b409a1889268ef5d011ea413f6b1fe3c32204eb"
    ),
    "interleaving": (
        "7f1bba6698d0dab597f299b73c01fea63f5ecc16ad53f4997dc66eb0e392a763"
    ),
    "bandit": (
        "cb62dad737a678bf5ccf215db0aa00e597d2405290e3d00410cdbf352b198d0a"
    ),
    "quasi": (
        "261aa42c26311089c51b7df315c829242dcfbee9be36847ffface1a68820805a"
    ),
    "fractional_factorial": (
        "ae07abbaf569420f65cd28e8d91961b440d54813a2eb9e2eeeeee0a570d09947"
    ),
}

CAPSTONE_OUTPUT_LABELS = [
    "case_evidence_contract",
    "data_quality_premises",
    "statistical_recommendation",
    "data_lineage_gate",
    "platform_context_gate",
    "claim_applicability_gate",
    "platform_contract_gate",
    "governance_gate",
    "decision",
    "verification",
]
CAPSTONE_RUNTIME_OUTPUT_VALUES = {
    "case_evidence_contract": "PASS",
    "data_quality_premises": "PASS",
    "statistical_recommendation": "SHIP_B",
    "data_lineage_gate": "PASS",
    "platform_context_gate": "PASS",
    "claim_applicability_gate": "PASS",
    "platform_contract_gate": "PASS",
    "governance_gate": "PASS",
    "decision": "SHIP_B",
    "verification": "PASS",
}
CAPSTONE_MACHINE_OUTPUT_DOC_FENCE = r"""```text
case_evidence_contract: PASS (... proves_production_truth=false, proves_unit_level_completeness=false)
data_quality_premises: PASS
statistical_recommendation: SHIP_B
data_lineage_gate: PASS (... inventory_snapshot=PASS, compatibility=PASS, drift_decision=NO_UNRESOLVED_DRIFT)
platform_context_gate: PASS (... registry_snapshot=PASS, overlap_decision=NO_CONCURRENT_EXPERIMENTS)
claim_applicability_gate: PASS (... ledger_snapshot=PASS, six_scope_dimensions=PASS)
platform_contract_gate: PASS (data_lineage AND platform_context AND security_hard_stop AND claim_applicability)
governance_gate: PASS (... reversibility=PASS/veto=NONE; rollout_readiness=PASS, rollback_readiness=PASS ...)
decision: SHIP_B
verification: PASS
exit code: 0
```"""
CAPSTONE_STEP_9_HEADING = (
    "### 步驟 9：執行復現腳本並由 gate 作決策"
)
CAPSTONE_STEP_10_HEADING = (
    "### 步驟 10：把 SHIP_B 轉成可回退的 rollout 與學習"
)
CAPSTONE_STATISTICAL_GATE_DOC_TABLE = "\n".join(
    (
        "| Statistical gate ID | 規則 | 結果 |",
        "|---|---|---|",
        "| `sample_size` | A、B 都至少 6,510 | PASS |",
        "| `srm` | SRM \\(p\\ge0.001\\) | PASS |",
        "| `primary` | 雙側 \\(p<0.05\\)，且點估計 `≥ +1.00 pp` | PASS |",
        (
            "| `guardrails` | 每個 90% Newcombe CI 上界低於自己的 "
            "harm margin | PASS |"
        ),
    )
)
CAPSTONE_LAYERED_OUTPUT_DOC_TABLE = "\n".join(
    (
        "| 輸出層 | 固定案例結果 | 證據邊界 |",
        "|---|---|---|",
        (
            "| `case_evidence_contract` | `PASS` | Manifest schema、固定 "
            "labels 與 aggregate hash 綁定通過；不驗證 production truth |"
        ),
        (
            "| `data_quality_premises` | `PASS` | 十項必要 QA 都是已審查的 "
            "`CASE_ASSERTION`，不是 raw unit-level reproduction |"
        ),
        (
            "| `statistical_recommendation` | `SHIP_B` | 四個 aggregate "
            "statistical gates 全部 `PASS` |"
        ),
        (
            "| `data_lineage_gate` | `PASS` | 完整版本 inventory、allowlist、"
            "compatibility 與 aggregate snapshot 相符；為 `CASE_ASSERTION` |"
        ),
        (
            "| `platform_context_gate` | `PASS` | Registry snapshot 證明本案例"
            "沒有併發實驗重疊；為 `CASE_ASSERTION` |"
        ),
        (
            "| `claim_applicability_gate` | `PASS` | 六個 scope dimensions 與 "
            "claim lifecycle record 完整；為 `CASE_ASSERTION` |"
        ),
        (
            "| `platform_contract_gate` | `PASS` | `data_lineage AND "
            "platform_context AND security_hard_stop AND claim_applicability` |"
        ),
        (
            "| `governance_gate` | `PASS` | 六個 domain 都 `PASS`、"
            "`veto=NONE`、reviewer 獨立於 owner，security hard stop 及 "
            "rollout／rollback readiness 也都通過 |"
        ),
        (
            "| `decision` | `SHIP_B` | 僅因 premises、statistical "
            "recommendation、platform contract 與 governance gate 同時通過 |"
        ),
    )
)
CAPSTONE_CASE_DATA_HEADING = "## 案例與資料"
CAPSTONE_FLOW_HEADING = "## 逐步流程"
CAPSTONE_STEP_1_HEADING = "### 步驟 1：通過前置 gate 並建立實驗封包"
CAPSTONE_STEP_2_HEADING = "### 步驟 2：把產品問題寫成反事實、假設與 estimand"
CAPSTONE_STEP_3_HEADING = "### 步驟 3：對齊實驗單位、指派、曝露與干擾假設"
CAPSTONE_STEP_4_HEADING = "### 步驟 4：鎖定 primary、secondary、guardrail 與事件口徑"
CAPSTONE_STEP_5_HEADING = "### 步驟 5：由 baseline、MDE 與 power 規劃樣本"
CAPSTONE_STEP_6_HEADING = "### 步驟 6：預先鎖定執行、成熟與停止規則"
CAPSTONE_STEP_7_HEADING = "### 步驟 7：先做資料品質與 SRM，再看效果"
CAPSTONE_STEP_8_HEADING = "### 步驟 8：估計 primary、secondary 與 guardrail"

CAPSTONE_ARTIFACT_LINKS = (
    ("實驗封包模板", "templates/experiment-packet.md"),
    ("Capstone 聚合資料", "data/capstone-experiment.csv"),
    (
        "Capstone 證據清單 (evidence manifest)",
        "data/capstone-evidence-manifest.json",
    ),
    ("無第三方依賴的復現腳本", "../../scripts/reproduce_capstone.py"),
)
CAPSTONE_CASE_DATA_INTRO = (
    "`證據清單`使用 breaking schema `2.0.0`，並以 CSV 的 "
    "`sha256=d626e654d3176e5602d5872682d90f1183b1a237bb308679c4bfadbfdef80c50` "
    "綁定固定 aggregate fixture。`聚合重現 "
    "(AGGREGATE_REPRODUCTION)`只表示腳本驗證該 hash 並重算 CSV 內的統計；"
    "除它以外的 QA、版本 lineage、併發實驗、主張範圍、治理與方法適用性紀錄"
    "全部是`案例前提 (CASE_ASSERTION)`。Manifest 以 "
    "`proves_production_truth=false` 與 "
    "`proves_unit_level_completeness=false` 固定這個邊界；"
    "Schema 或腳本通過，不證明 production source truth、unit-level "
    "行為或資料完整性。"
)
CAPSTONE_FINAL_VERIFICATION_DOC_FENCE = "\n".join(
    ("```text", "verification: PASS", "```")
)

CAPSTONE_STEP1_METADATA_DOC_TABLE = r"""| 欄位 | 值 |
|---|---|
| 實驗 ID | `orbitnote_onboarding_starter_map_v1` |
| 分析版本 | `capstone-3.0.0` |
| 方法 | 固定樣本、50/50、兩組獨立比例 |
| 招募期 | 連續 14 日，涵蓋兩個完整週期 |
| Outcome 成熟 | 最後指派後等待 14 日 |
| 主要決策 | Starter Map 是否逐步發布給全部符合資格的新 Web 使用者 |"""

CAPSTONE_STEP3_DESIGN_DOC_TABLE = r"""| 元素 | OrbitNote 契約 |
|---|---|
| 實驗單位 | 唯一 `user_id` |
| 指派單位 | 唯一 `user_id` |
| 分析單位 | 唯一 `user_id` |
| 指派時點 | 完成註冊且通過資格規則後、載入編輯器前 |
| 配置 | A:B = `50:50` |
| 穩定鍵 | 伺服器持久化 `experiment_id + user_id` |
| 曝露事件 | 編輯器成功顯示，且目標元件可見至少 1 秒 |
| Primary 分母 | 所有已指派使用者 |
| Triggered 分析 | 只作交付診斷，不作發布的主要因果證據 |"""

CAPSTONE_STEP4_METRIC_DOC_TABLE = r"""| 角色 | 指標 | 分子 | 分母 | 時間窗 | 決策規則 |
|---|---|---|---|---|---|
| Primary | 七日啟用率 | 建立至少 3 篇非範本筆記，且跨至少 2 日的使用者 | 所有已指派使用者 | 168 小時 | 雙側 \(p<0.05\)，且點估計至少達實用門檻 `+1.00 pp` |
| Secondary | 首次工作階段產出率 | 首次工作階段建立至少 1 篇非範本筆記 | 所有已指派使用者 | 首次工作階段 | 機制診斷，不作獨立 ship gate |
| Secondary | D14 留存作者率 | 第 8–14 日建立至少 1 篇非範本筆記 | 所有已指派使用者 | 第 8–14 日 | 探索性長期訊號 |
| Guardrail | 七日帳號刪除率 | 七日內刪除帳號的使用者 | 所有已指派使用者 | 168 小時 | B−A 的 90% 雙側 Newcombe CI 上界 `< +0.50 pp` |
| Guardrail | 編輯器錯誤使用者率 | 首次工作階段至少一次未捕捉錯誤 | 所有已指派使用者 | 首次工作階段 | B−A 的 90% 雙側 Newcombe CI 上界 `< +0.40 pp` |
| Guardrail | 七日客服聯絡率 | 七日內建立 onboarding／編輯器工單 | 所有已指派使用者 | 168 小時 | B−A 的 90% 雙側 Newcombe CI 上界 `< +0.60 pp` |"""

CAPSTONE_PLANNING_INPUT_DOC_TABLE = r"""| 參數 | 值 |
|---|---:|
| Baseline \(p_A\) | `20.00%` |
| 實用門檻 | `+1.00 pp` |
| MDE | `+2.00 pp`，即相對 baseline `+10%` |
| 規劃 \(p_B\) | `22.00%` |
| Alpha | 雙尾 `0.05` |
| Power | `0.80` |
| Allocation | `1:1` |"""

CAPSTONE_PRIMARY_SAMPLE_RESULT_DOC_BLOCK = r"""\[
n=6509.47
\]

因此最低每組 `6,510`，計畫招募約每組 `6,600`，總數 `13,200`。實用門檻是產品價值輸入；MDE 是本設計對零效果雙側檢定在指定 power 下能可靠偵測的規劃效果，兩者不可互換。本案例的 joint primary gate 是「雙側 \(p<0.05\) 且點估計至少 +1.00 pp」。規劃公式在 \(p_A=0.20\)、\(p_B=0.22\) 下使用 \(\bar p=0.21\)；其 alpha 臨界分量約為 \(1.96\sqrt{2(0.21)(0.79)/6510}=1.399\) pp，高於實用門檻。這不是所有可能觀察率下的固定拒絕界線，而是規劃模型中的尺度比較；在該模型下，`+1.00 pp` 點估計門檻不會比雙側顯著性門檻更嚴。把完整 joint rule 代入同一常態近似，在真實效果 `+2.00 pp` 下得到 power `0.80003`，達到 80% 目標。"""

CAPSTONE_GUARDRAIL_PLANNING_DOC_TABLE = r"""| Guardrail | 規劃 baseline | Harm margin \(\Delta_g\) | One-sided alpha | Power | 每組需求 |
|---|---:|---:|---:|---:|---:|
| 七日帳號刪除 | `1.20%` | `+0.50 pp` | `0.05` | `0.80` | `5,865` |
| 編輯器錯誤使用者 | `0.50%` | `+0.40 pp` | `0.05` | `0.80` | `3,845` |
| 七日客服聯絡 | `1.50%` | `+0.60 pp` | `0.05` | `0.80` | `5,075` |"""

CAPSTONE_OVERALL_SAMPLE_DOC_FENCE = "\n".join(
    (
        "```text",
        "max(6,510, 5,865, 3,845, 5,075) = 6,510 per arm",
        "```",
    )
)
CAPSTONE_FIXED_SAMPLE_EXECUTION_DOC_FENCE = r"""```text
招募：連續 14 日
最低成熟樣本：A、B 各至少 6,510
Outcome 成熟：最後指派後等待 14 日
正式 efficacy look：1 次
SRM 與技術品質監控：可每日查看
主要效果與 secondary：成熟前對執行團隊遮蔽
提早停止：只限重大產品、安全、隱私或事件事故
```"""

CAPSTONE_STEP7_AGGREGATE_DOC_BLOCK = r"""| Variant | 觀察數 | 50/50 預期數 |
|---|---:|---:|
| A | 6,635 | 6,600 |
| B | 6,565 | 6,600 |
| Total | 13,200 | 13,200 |

`樣本比例不符 (sample ratio mismatch, SRM)`：

\[
\chi^2
=\frac{(6635-6600)^2}{6600}
+\frac{(6565-6600)^2}{6600}
=0.371212
\]

自由度為 1：

```text
SRM p-value = 0.542344
預定 SRM threshold = 0.001
結果 = PASS
```

曝露診斷：

| Variant | 已曝露／已指派 | 曝露率 |
|---|---:|---:|
| A | 6,410／6,635 | 96.608892% |
| B | 6,336／6,565 | 96.511805% |

B−A 為 `−0.097087 pp`，95% CI `[−0.718912, +0.524738] pp`，\(p=0.759594\)。沒有差異性交付跡象，但這不把 primary 分母改成已曝露者。"""

CAPSTONE_QA_PREMISES_DOC_TABLE = r"""| Required QA ID | 本案例前提 |
|---|---|
| `assignment_uniqueness` | 每個符合資格的 `user_id` 只有一筆有效指派 |
| `variant_stability` | 跨 session、裝置與 retry 維持相同 variant |
| `temporal_ordering` | Assignment 早於 exposure 與 outcome |
| `eligibility_exclusions` | 員工、QA、bot、測試重複帳號與團隊使用者依凍結規則排除 |
| `event_dedup` | 重送事件不重複計數 |
| `template_exclusion` | Starter Map 自動內容不進 authored-note 分子 |
| `version_allowlist` | Assignment、allocator、component、event 與 metric 只接受凍結版本 |
| `outcome_maturity` | 納入單位皆有完整 outcome window 與 late-event watermark |
| `aggregate_reconciliation` | 固定 aggregate 已對帳至案例假定的 source query |
| `source_completeness` | 案例假定的來源、join coverage 與 missingness 檢查完成 |"""

CAPSTONE_PRIMARY_CALCULATION_DOC_BLOCK = r"""\[
\hat p_A=1327/6635=0.200000
\]

\[
\hat p_B=1477/6565=0.224981
\]

\[
\hat\Delta=0.024981
\]

\[
SE=0.007119,\qquad z=3.509
\]

結果：

- 絕對提升：`+2.498096 pp`。
- 相對提升：`+12.49%`。
- 雙尾 \(p=0.000449\)。
- 95% CI：`[+1.102879, +3.893313] pp`。"""

CAPSTONE_RESULT_SUMMARY_DOC_TABLE = r"""| 角色／指標 | A | B | B−A | 預定區間 | 判讀 |
|---|---:|---:|---:|---:|---|
| Primary：七日啟用 | 1,327／6,635 = 20.000% | 1,477／6,565 = 22.498% | `+2.498 pp` | `[+1.103, +3.893] pp` | \(p=0.000449\)，通過 |
| Secondary：首次工作階段產出 | 2,521／6,635 = 37.995% | 2,954／6,565 = 44.996% | `+7.001 pp` | `[+5.324, +8.678] pp` | 支持作用機制 |
| Secondary：D14 留存作者 | 995／6,635 = 14.996% | 1,064／6,565 = 16.207% | `+1.211 pp` | `[−0.027, +2.449] pp` | \(p=0.055228\)，方向正向但不確定 |
| Guardrail：帳號刪除 | 80／6,635 = 1.206% | 82／6,565 = 1.249% | `+0.043 pp` | 90% Newcombe `[−0.274, +0.362] pp` | 上界 `< +0.50 pp` |
| Guardrail：編輯器錯誤 | 33／6,635 = 0.497% | 35／6,565 = 0.533% | `+0.036 pp` | 90% Newcombe `[−0.172, +0.245] pp` | 上界 `< +0.40 pp` |
| Guardrail：客服聯絡 | 100／6,635 = 1.507% | 103／6,565 = 1.569% | `+0.062 pp` | 90% Newcombe `[−0.292, +0.417] pp` | 上界 `< +0.60 pp` |"""

CAPSTONE_GOVERNANCE_DOC_TABLE = r"""| Domain | Result | Veto | Independent reviewer | Rationale／evidence 邊界 |
|---|---|---|---|---|
| `privacy` | `PASS` | `NONE` | `orbitnote-independent-privacy-reviewer` | Aggregate-only decision dataset；production data-flow／retention workpaper 未附，為 `CASE_ASSERTION` |
| `ethics` | `PASS` | `NONE` | `orbitnote-independent-ethics-reviewer` | 可回退 onboarding 與 harm stop authority；production ethics workpaper 未附，為 `CASE_ASSERTION` |
| `security` | `PASS` | `NONE` | `orbitnote-independent-security-reviewer` | 具體 hard-stop signal、threshold、controls、stop authority、kill switch 與 rollback readiness 都通過；production threat model／drill 未附，為 `CASE_ASSERTION` |
| `fairness` | `PASS` | `NONE` | `orbitnote-independent-fairness-reviewer` | 假定 eligibility／exclusion 無不合理差別影響；CSV 無 segment evidence，為 `CASE_ASSERTION` |
| `accessibility` | `PASS` | `NONE` | `orbitnote-independent-accessibility-reviewer` | 假定 keyboard、screen reader、focus 與 contrast 已審；測試紀錄未附，為 `CASE_ASSERTION` |
| `reversibility` | `PASS` | `NONE` | `orbitnote-independent-reversibility-reviewer` | 假定 staged rollout 與獨立 rollback path 已審；production drill、kill-switch trace 與 recovery-time evidence 未附，為 `CASE_ASSERTION` |"""

CAPSTONE_METHOD_APPLICABILITY_DOC_TABLE = r"""| Method ID | Status | 選擇與理由 | Evidence／assumption |
|---|---|---|---|
| `fixed_ab` | `APPLICABLE` | Selected；單一穩定二元 treatment、user-level 50/50 與一次成熟 readout | 假定固定指派與分析計畫在看結果前鎖定 |
| `triggered` | `NOT_APPLICABLE` | Exposure 只作診斷；不改 primary ITT | 假定全部 assigned users 留在分母 |
| `survival` | `NOT_APPLICABLE` | Confirmatory outcome 是成熟 D7 binary endpoint | 假定每個單位都有完整 168 小時機會 |
| `cuped` | `NOT_APPLICABLE` | 新 user 沒有固定且已驗證的 pre-period covariate | Aggregate contract 沒有 pre-treatment covariate |
| `sequential` | `NOT_APPLICABLE` | 固定樣本且只有一次 efficacy look | Interim 只看 safety 與 data quality |
| `bayesian` | `NOT_APPLICABLE` | 未預註冊 prior、posterior 或 utility rule | 分析契約採 frequentist CI 與 p-value gates |
| `hte` | `NOT_APPLICABLE` | 沒有 subgroup claim、interaction test、multiplicity 或 power plan | Segment 結果最多是 exploratory |
| `interference` | `NOT_APPLICABLE` | 個人 Web user 且排除 team user | 識別假設為使用者間沒有實質 spillover |
| `interleaving` | `NOT_APPLICABLE` | 不是 within-user ranking preference 問題 | Treatment 是持續 onboarding experience |
| `bandit` | `NOT_APPLICABLE` | Adaptive allocation 不符合固定 50/50 比較 | 假定 assignment probability 不隨 reward 改變 |
| `quasi` | `NOT_APPLICABLE` | 案例採隨機指派 | 假定 eligibility 後進行 deterministic randomized bucketing |
| `fractional_factorial` | `NOT_APPLICABLE` | 只有一個 bundled binary treatment | Starter Map 作為單一 variant 評估 |"""

CAPSTONE_FIXED_ANSWER_LINES = (
    "5. 每組最低 `6,510`；A 有 `6,635`、B 有 `6,565`，皆達標。",
    r"6. \(\chi^2=0.371212\)、\(p=0.542344\)；高於 `0.001`，沒有 SRM 警訊。",
    (
        "7. A=`20.000%`、B=`22.498%`、差=`+2.498 pp`、"
        "相對提升=`+12.49%`、95% CI=`[+1.103,+3.893] pp`。"
    ),
    (
        r"8. 雙尾 \(p=0.000449<0.05\)，95% CI 不含 0，且點估計 "
        "`+2.498 pp`高於實用門檻 `+1.00 pp`。"
    ),
    (
        "9. 不能。估計為 `+1.211 pp`，但 95% CI "
        "`[-0.027,+2.449] pp` 包含 0，且它是 secondary；"
        "只能說方向正向但不確定。"
    ),
    (
        "10. 不足。護欄依預定 one-sided alpha、區間上界與 harm margin "
        "比較；本例 90% Newcombe 上界 `+0.362 pp` 低於 `+0.50 pp` 才通過。"
    ),
    (
        "11. `sample_size`、`srm`、`primary`、`guardrails` 四個 gate "
        "全部 `PASS`，只產生 `statistical_recommendation=SHIP_B`。"
        "`P12` 是 `data_lineage_gate`、`P13` 是 `platform_context_gate`、"
        "`P14` 是 security hard-stop、`P15` 是 "
        "`claim_applicability_gate`；四者全通過才有 "
        "`platform_contract_gate=PASS`。最終還要十項 "
        "`data_quality_premises=PASS`、六個治理 domain 與 "
        "rollout／rollback readiness 全部通過、所有 veto 為 `NONE`，"
        "才得到 worked-case `decision=SHIP_B`。"
    ),
)
CAPSTONE_CANONICAL_AGGREGATE_SHA256 = (
    "d626e654d3176e5602d5872682d90f1183b1a237bb308679c4bfadbfdef80c50"
)
CAPSTONE_AGGREGATE_SOURCE_SHA256 = (
    "27cc8ac165df2425fea3bcf43d42dd37e1a0075397726b929c5e3ccddec6300d"
)
CAPSTONE_VERSION_LINEAGE_SHA256 = (
    "a3e423c911ce979ec8f9112eba4dd0df293fe006cf89a04bfb09fbd0ea7f00c0"
)
CAPSTONE_CLAIM_APPLICABILITY_SHA256 = (
    "bf52bfd985d1cffe0cafdcdcd377e6c28d25ccecb3124935e4671cf892ad2db0"
)

CAPSTONE_EVIDENCE_BOUNDARY = {
    "aggregate_reproduction": (
        "AGGREGATE_REPRODUCTION verifies only the checked-in aggregate CSV "
        "hash and the statistics recomputed from that CSV."
    ),
    "case_assertion": (
        "CASE_ASSERTION is an explicit premise of this fictional worked case. "
        "It is not production evidence and does not prove source truth, "
        "unit-level behavior, or completeness."
    ),
    "proves_production_truth": False,
    "proves_unit_level_completeness": False,
}
CAPSTONE_PLATFORM_CONTEXT_REVIEW = {
    "result": "PASS",
    "verification_mode": "CASE_ASSERTION",
    "registry_snapshot_id": "orbitnote-experiment-registry-2026-07-23",
    "registry_snapshot_version": "v1",
    "checked_at": "2026-07-23T00:00:00Z",
    "concurrent_experiment_ids": [],
    "namespace": "onboarding",
    "layer": "starter-map",
    "randomization_unit": "stable logged-in user_id",
    "shared_surfaces": ["web/onboarding/starter-map"],
    "shared_resources": ["assignment-namespace/onboarding"],
    "overlap_decision": "NO_CONCURRENT_EXPERIMENTS",
    "interaction_action": (
        "HOLD if the registry snapshot, namespace isolation, shared-surface "
        "inventory, or interaction assessment cannot be reconstructed."
    ),
    "owner": "orbitnote-experiment-platform-owner",
    "evidence_ref": "case-assertion://orbitnote/platform/concurrency-review",
    "limitation": (
        "The registry snapshot and no-overlap conclusion are fictional "
        "worked-case premises; no production registry export is included."
    ),
}
CAPSTONE_SECURITY_HARD_STOP_CONTRACT = {
    "result": "PASS",
    "verification_mode": "CASE_ASSERTION",
    "signal": (
        "unauthorized assignment/config change or privileged-access anomaly"
    ),
    "unacceptable_threshold": (
        "any confirmed unauthorized change or access affecting assignment, "
        "treatment delivery, telemetry, or rollback controls"
    ),
    "controls": (
        "signed configuration allowlist, least-privilege access, append-only "
        "audit events, and continuous authorization monitoring"
    ),
    "owner": "orbitnote-security-incident-commander",
    "stop_new_exposure_action": (
        "freeze new Starter Map assignments and disable treatment exposure "
        "immediately"
    ),
    "rollback_target": (
        "restore control onboarding for every eligible new user"
    ),
    "rollback_path_and_authority": (
        "the security incident commander invokes the independently operable "
        "server-side kill switch; the release owner verifies control "
        "restoration"
    ),
    "rollback_readiness": {
        "result": "PASS",
        "verification_mode": "CASE_ASSERTION",
        "evidence_ref": (
            "case-assertion://orbitnote/security/rollback-readiness-drill"
        ),
        "limitation": (
            "The rollback drill is a fictional worked-case premise; no "
            "production drill trace is included."
        ),
    },
    "checked_at": "2026-07-23T00:00:00Z",
    "evidence_ref": "case-assertion://orbitnote/security/hard-stop-contract",
    "limitation": (
        "The controls, stop authority, kill switch, and rollback path are "
        "fictional worked-case premises; no production drill is included."
    ),
}

CAPSTONE_EXPECTED_COLUMNS = [
    "metric_id",
    "metric_name",
    "role",
    "control_events",
    "control_units",
    "treatment_events",
    "treatment_units",
    "planning_baseline_rate",
    "planning_mde_pp",
    "alpha",
    "power",
    "interval_method",
    "confidence_level",
    "decision_threshold_pp",
    "expected_statistic",
    "expected_control_rate_pct",
    "expected_treatment_rate_pct",
    "expected_diff_pp",
    "expected_ci_low_pp",
    "expected_ci_high_pp",
    "expected_p_value",
]

CAPSTONE_ROW_CONTRACT_FIELDS = tuple(CAPSTONE_EXPECTED_COLUMNS[1:])

CAPSTONE_ROW_CONTRACT = {
    "assignment": (
        "隨機指派數", "srm", "6635", "", "6565", "", "", "", "", "", "",
        "", "", "0.371212", "", "", "", "", "", "0.542344",
    ),
    "exposure": (
        "成功曝露率", "diagnostic", "6410", "6635", "6336", "6565", "", "",
        "", "", "wald", "0.95", "", "", "96.608892", "96.511805",
        "-0.097087", "-0.718912", "0.524738", "0.759594",
    ),
    "activation_7d": (
        "七日啟用率", "primary", "1327", "6635", "1477", "6565", "0.20",
        "2.00", "0.05", "0.80", "wald", "0.95", "1.00", "",
        "20.000000", "22.498096", "2.498096", "1.102879", "3.893313",
        "0.000449",
    ),
    "first_session_note": (
        "首次工作階段產出率", "secondary", "2521", "6635", "2954", "6565",
        "", "", "", "", "wald", "0.95", "", "", "37.995479",
        "44.996192", "7.000713", "5.323754", "8.677673", "0.000000",
    ),
    "retained_author_d14": (
        "D14 留存作者率", "secondary", "995", "6635", "1064", "6565", "",
        "", "", "", "wald", "0.95", "", "", "14.996232", "16.207159",
        "1.210927", "-0.027088", "2.448942", "0.055228",
    ),
    "account_deletion_7d": (
        "七日帳號刪除率", "guardrail", "80", "6635", "82", "6565", "0.012",
        "", "0.05", "0.80", "newcombe", "0.90", "0.50", "", "1.205727",
        "1.249048", "0.043321", "-0.273969", "0.361521", "0.821197",
    ),
    "editor_error_user": (
        "編輯器錯誤使用者率", "guardrail", "33", "6635", "35", "6565",
        "0.005", "", "0.05", "0.80", "newcombe", "0.90", "0.40", "",
        "0.497362", "0.533130", "0.035768", "-0.172487", "0.245418",
        "0.774144",
    ),
    "support_contact_7d": (
        "七日客服聯絡率", "guardrail", "100", "6635", "103", "6565",
        "0.015", "", "0.05", "0.80", "newcombe", "0.90", "0.60", "",
        "1.507159", "1.568926", "0.061767", "-0.292296", "0.416790",
        "0.773105",
    ),
}

CAPSTONE_FIXED_DOC_ROWS = {
    "| Primary | 七日啟用率 |": (
        "| Primary | 七日啟用率 | 建立至少 3 篇非範本筆記，且跨至少 2 日的使用者 "
        "| 所有已指派使用者 | 168 小時 | 雙側 \\(p<0.05\\)，且點估計至少達"
        "實用門檻 `+1.00 pp` |"
    ),
    "| Guardrail | 七日帳號刪除率 |": (
        "| Guardrail | 七日帳號刪除率 | 七日內刪除帳號的使用者 | "
        "所有已指派使用者 | 168 小時 | B−A 的 90% 雙側 Newcombe CI "
        "上界 `< +0.50 pp` |"
    ),
    "| Guardrail | 編輯器錯誤使用者率 |": (
        "| Guardrail | 編輯器錯誤使用者率 | 首次工作階段至少一次未捕捉錯誤 | "
        "所有已指派使用者 | 首次工作階段 | B−A 的 90% 雙側 Newcombe CI "
        "上界 `< +0.40 pp` |"
    ),
    "| Guardrail | 七日客服聯絡率 |": (
        "| Guardrail | 七日客服聯絡率 | 七日內建立 onboarding／編輯器工單 | "
        "所有已指派使用者 | 168 小時 | B−A 的 90% 雙側 Newcombe CI "
        "上界 `< +0.60 pp` |"
    ),
    "| 實用門檻 |": "| 實用門檻 | `+1.00 pp` |",
    "| MDE |": "| MDE | `+2.00 pp`，即相對 baseline `+10%` |",
    "| 七日帳號刪除 |": (
        "| 七日帳號刪除 | `1.20%` | `+0.50 pp` | `0.05` | `0.80` "
        "| `5,865` |"
    ),
    "| 編輯器錯誤使用者 |": (
        "| 編輯器錯誤使用者 | `0.50%` | `+0.40 pp` | `0.05` | `0.80` "
        "| `3,845` |"
    ),
    "| 七日客服聯絡 |": (
        "| 七日客服聯絡 | `1.50%` | `+0.60 pp` | `0.05` | `0.80` "
        "| `5,075` |"
    ),
    "| `primary` |": (
        "| `primary` | 雙側 \\(p<0.05\\)，且點估計 `≥ +1.00 pp` | PASS |"
    ),
    "| Primary：七日啟用 |": (
        "| Primary：七日啟用 | 1,327／6,635 = 20.000% | "
        "1,477／6,565 = 22.498% | `+2.498 pp` | "
        "`[+1.103, +3.893] pp` | \\(p=0.000449\\)，通過 |"
    ),
    "| Secondary：首次工作階段產出 |": (
        "| Secondary：首次工作階段產出 | 2,521／6,635 = 37.995% | "
        "2,954／6,565 = 44.996% | `+7.001 pp` | "
        "`[+5.324, +8.678] pp` | 支持作用機制 |"
    ),
    "| Secondary：D14 留存作者 |": (
        "| Secondary：D14 留存作者 | 995／6,635 = 14.996% | "
        "1,064／6,565 = 16.207% | `+1.211 pp` | "
        "`[−0.027, +2.449] pp` | \\(p=0.055228\\)，方向正向但不確定 |"
    ),
    "| Guardrail：帳號刪除 |": (
        "| Guardrail：帳號刪除 | 80／6,635 = 1.206% | "
        "82／6,565 = 1.249% | `+0.043 pp` | "
        "90% Newcombe `[−0.274, +0.362] pp` | 上界 `< +0.50 pp` |"
    ),
    "| Guardrail：編輯器錯誤 |": (
        "| Guardrail：編輯器錯誤 | 33／6,635 = 0.497% | "
        "35／6,565 = 0.533% | `+0.036 pp` | "
        "90% Newcombe `[−0.172, +0.245] pp` | 上界 `< +0.40 pp` |"
    ),
    "| Guardrail：客服聯絡 |": (
        "| Guardrail：客服聯絡 | 100／6,635 = 1.507% | "
        "103／6,565 = 1.569% | `+0.062 pp` | "
        "90% Newcombe `[−0.292, +0.417] pp` | 上界 `< +0.60 pp` |"
    ),
}

CAPSTONE_P12_DOC_TABLE = "\n".join(
    (
        "| Manifest field | 固定案例值 |",
        "|---|---|",
        "| `result` | `PASS` |",
        "| `verification_mode` | `CASE_ASSERTION` |",
        "| `inventory_snapshot_id` | `orbitnote-version-inventory-2026-07-23` |",
        "| `inventory_snapshot_version` | `v1` |",
        "| `checked_at` | `2026-07-23T00:00:00Z` |",
        "| `assignment_contract_version` | `assignment-contract/v3` |",
        "| `allocator_version` | `allocator/2026.07.20` |",
        "| `configuration_contract_version` | `starter-map-config/v4` |",
        "| `treatment_build_version` | `starter-map-web/2026.07.22.1` |",
        "| `event_schema_versions.assignment` | `experiment-assignment/v2` |",
        "| `event_schema_versions.exposure` | `starter-map-render/v3` |",
        "| `event_schema_versions.outcome` | `activation-d7/v5` |",
        "| `metric_definition_version` | `activation-and-guardrails/v7` |",
        "| `analysis_query_version` | `orbitnote-capstone-query/v1` |",
        "| `data_snapshot_sha256` | `d626e654d3176e5602d5872682d90f1183b1a237bb308679c4bfadbfdef80c50` |",
        "| `join_contract_version` | `assignment-exposure-outcome-join/v3` |",
        "| `expected_version_allowlist.assignment_contract` | `assignment-contract/v3` |",
        "| `expected_version_allowlist.allocator` | `allocator/2026.07.20` |",
        "| `expected_version_allowlist.configuration_contract` | `starter-map-config/v4` |",
        "| `expected_version_allowlist.treatment_build` | `starter-map-web/2026.07.22.1` |",
        "| `expected_version_allowlist.assignment_event_schema` | `experiment-assignment/v2` |",
        "| `expected_version_allowlist.exposure_event_schema` | `starter-map-render/v3` |",
        "| `expected_version_allowlist.outcome_event_schema` | `activation-d7/v5` |",
        "| `expected_version_allowlist.metric_definition` | `activation-and-guardrails/v7` |",
        "| `expected_version_allowlist.analysis_query` | `orbitnote-capstone-query/v1` |",
        "| `expected_version_allowlist.join_contract` | `assignment-exposure-outcome-join/v3` |",
        "| `compatibility_result` | `PASS` |",
        "| `drift_decision` | `NO_UNRESOLVED_DRIFT` |",
        "| `owner` | `orbitnote-data-lineage-owner` |",
        "| `evidence_ref` | `case-assertion://orbitnote/lineage/version-inventory` |",
        "| `limitation` | The complete version inventory is a fictional worked-case premise; no production registry export or unit-level lineage trace is included. |",
    )
)

CAPSTONE_P13_DOC_TABLE = "\n".join(
    (
        "| Manifest field | 固定案例值 |",
        "|---|---|",
        "| `result` | `PASS` |",
        "| `verification_mode` | `CASE_ASSERTION` |",
        "| `registry_snapshot_id` | `orbitnote-experiment-registry-2026-07-23` |",
        "| `registry_snapshot_version` | `v1` |",
        "| `checked_at` | `2026-07-23T00:00:00Z` |",
        "| `concurrent_experiment_ids` | `[]`；由 registry snapshot 證明沒有同時活動實驗 |",
        "| `namespace` | `onboarding` |",
        "| `layer` | `starter-map` |",
        "| `randomization_unit` | `stable logged-in user_id` |",
        '| `shared_surfaces` | `["web/onboarding/starter-map"]` |',
        '| `shared_resources` | `["assignment-namespace/onboarding"]` |',
        "| `overlap_decision` | `NO_CONCURRENT_EXPERIMENTS` |",
        "| `interaction_action` | HOLD if the registry snapshot, namespace isolation, shared-surface inventory, or interaction assessment cannot be reconstructed. |",
        "| `owner` | `orbitnote-experiment-platform-owner` |",
        "| `evidence_ref` | `case-assertion://orbitnote/platform/concurrency-review` |",
        "| `limitation` | The registry snapshot and no-overlap conclusion are fictional worked-case premises; no production registry export is included. |",
    )
)

CAPSTONE_P14_DOC_TABLE = "\n".join(
    (
        "| Manifest field | 固定案例值 |",
        "|---|---|",
        "| `result` | `PASS` |",
        "| `verification_mode` | `CASE_ASSERTION` |",
        "| `signal` | unauthorized assignment/config change or privileged-access anomaly |",
        "| `unacceptable_threshold` | any confirmed unauthorized change or access affecting assignment, treatment delivery, telemetry, or rollback controls |",
        "| `controls` | signed configuration allowlist, least-privilege access, append-only audit events, and continuous authorization monitoring |",
        "| `owner` | `orbitnote-security-incident-commander` |",
        "| `stop_new_exposure_action` | freeze new Starter Map assignments and disable treatment exposure immediately |",
        "| `rollback_target` | restore control onboarding for every eligible new user |",
        "| `rollback_path_and_authority` | the security incident commander invokes the independently operable server-side kill switch; the release owner verifies control restoration |",
        "| `rollback_readiness.result` | `PASS` |",
        "| `rollback_readiness.verification_mode` | `CASE_ASSERTION` |",
        "| `rollback_readiness.evidence_ref` | `case-assertion://orbitnote/security/rollback-readiness-drill` |",
        "| `rollback_readiness.limitation` | The rollback drill is a fictional worked-case premise; no production drill trace is included. |",
        "| `checked_at` | `2026-07-23T00:00:00Z` |",
        "| `evidence_ref` | `case-assertion://orbitnote/security/hard-stop-contract` |",
        "| `limitation` | The controls, stop authority, kill switch, and rollback path are fictional worked-case premises; no production drill is included. |",
    )
)

CAPSTONE_P15_DOC_CODE_BLOCK = "\n".join(
    (
        "```text",
        "record_id: orbitnote-claim-applicability-2026-07-23-v1",
        "result: PASS",
        "verification_mode: CASE_ASSERTION",
        "ledger_snapshot_id: orbitnote-claim-ledger-2026-07-23",
        "ledger_snapshot_version: v1",
        "checked_at: 2026-07-23T00:00:00Z",
        "claim_id: orbitnote-starter-map-d7-activation-v1",
        "claim_text: For eligible new personal Web users, Starter Map build starter-map-web/2026.07.22.1 improves D7 activation and passes the three preregistered short-term guardrails in the fixed worked case.",
        "claim_status: active",
        "review_by: 2026-10-23T00:00:00Z",
        "replication_status: REQUIRED_BEFORE_SCOPE_EXPANSION",
        "supersession_invalidation_policy: Mark superseded when a reviewed replacement claim is approved; mark invalidated on unresolved lineage, QA, governance, or contradictory replication evidence.",
        "owner: orbitnote-decision-owner",
        "evidence_ref: case-assertion://orbitnote/claims/starter-map-d7",
        "limitation: This ledger row governs only the fictional worked case and does not prove production truth or support excluded populations, surfaces, contexts, versions, windows, or claims.",
        "```",
    )
)

CAPSTONE_P15_DOC_TABLE = "\n".join(
    (
        "| `dimensions` key | `supported_scope` | `excluded_scope` | `evidence_and_version` | `residual_action_and_owner` |",
        "|---|---|---|---|---|",
        "| `population` | new personal Web users with a stable logged-in user_id | team users, employees, QA accounts, bots, and duplicate accounts | eligibility contract orbitnote-eligibility/v3 | experiment owner must rerun before expanding eligibility |",
        "| `product_surface` | OrbitNote Web onboarding Starter Map | mobile applications and team onboarding | surface inventory orbitnote-web-onboarding/v2 | product owner must commission a surface-specific experiment |",
        "| `context` | English-language personal Web onboarding in the worked-case locale | other locales, devices, and collaborative contexts | context registry orbitnote-context/v1 | localization owner must validate each added locale |",
        "| `treatment_version` | starter-map-web/2026.07.22.1 | all other Starter Map builds or configurations | treatment artifact manifest starter-map-web/2026.07.22.1 | release owner must revalidate any behavior-changing build |",
        "| `outcome_window` | D7 activation and the three preregistered short-term guardrails after 168 hours of maturity | long-term retention, delayed harms, and immature cohorts | metric definitions activation-and-guardrails/v7 | metrics owner must run a separately powered long-term study |",
        "| `decision_claim` | the fixed worked-case D7 activation recommendation with account deletion, editor error, and support contact guardrails | production truth, universal rollout safety, causal long-term retention, and any unmeasured outcome | aggregate reproduction plus CASE_ASSERTION manifest v2.0.0 | decision owner must HOLD outside the supported claim scope |",
    )
)

CAPSTONE_PLATFORM_DOC_CONTRACTS = {
    "P12": {
        "start": (
            "固定案例的 `P12` 版本 lineage 另以 manifest 的 "
            "`version_lineage_contract` 保存，不以 `version_allowlist` "
            "一句話代替完整 inventory："
        ),
        "end": (
            "固定案例的 `P13` 併發實驗審查由 "
            "`platform_context_review` 提供正向證據："
        ),
        "tables": (CAPSTONE_P12_DOC_TABLE,),
        "fences": (),
    },
    "P13": {
        "start": (
            "固定案例的 `P13` 併發實驗審查由 "
            "`platform_context_review` 提供正向證據："
        ),
        "end": "`預期結果`",
        "tables": (CAPSTONE_P13_DOC_TABLE,),
        "fences": (),
    },
    "P14": {
        "start": (
            "`P14` 的 security review 不是單一核取方塊；其 "
            "`hard_stop_contract` 固定為："
        ),
        "end": (
            "`方法適用性清單 (method applicability ledger)`在 manifest "
            "中使用 `applicability_ledger` 欄位："
        ),
        "tables": (CAPSTONE_P14_DOC_TABLE,),
        "fences": (),
    },
    "P15": {
        "start": (
            "`P15` 在 manifest 中保存獨立的 "
            "`claim_applicability_ledger` 紀錄，不能拿方法清單代替："
        ),
        "end": "最終決策規則是：",
        "tables": (CAPSTONE_P15_DOC_TABLE,),
        "fences": (CAPSTONE_P15_DOC_CODE_BLOCK,),
    },
}

CAPSTONE_MANIFEST_KEYS = {
    "schema_version",
    "case_id",
    "evidence_scope",
    "evidence_boundary",
    "aggregate_source",
    "data_quality_premises",
    "version_lineage_contract",
    "platform_context_review",
    "claim_applicability_ledger",
    "governance_reviews",
    "applicability_ledger",
}
CAPSTONE_AGGREGATE_SOURCE_KEYS = {
    "path",
    "sha256",
    "verification_mode",
    "limitation",
}
CAPSTONE_QA_KEYS = {
    "id",
    "result",
    "verification_mode",
    "evidence_ref",
    "owner",
    "checked_at",
    "limitation",
}
CAPSTONE_GOVERNANCE_KEYS = {
    "domain",
    "result",
    "veto",
    "verification_mode",
    "owner",
    "reviewer",
    "reviewer_independent",
    "checked_at",
    "rationale",
    "evidence_ref",
    "limitation",
}
CAPSTONE_SECURITY_GOVERNANCE_KEYS = CAPSTONE_GOVERNANCE_KEYS | {
    "hard_stop_contract",
}
CAPSTONE_REVERSIBILITY_KEYS = CAPSTONE_GOVERNANCE_KEYS | {
    "rollout_readiness",
    "rollback_readiness",
}
CAPSTONE_READINESS_KEYS = {
    "result",
    "verification_mode",
    "evidence_ref",
    "limitation",
}
CAPSTONE_APPLICABILITY_KEYS = {
    "method_id",
    "status",
    "selected",
    "verification_mode",
    "rationale",
    "evidence_or_assumption",
}
REPRODUCER_CONTRACT_FUNCTION_NAMES = (
    "require_nonempty_string",
    "require_exact_keys",
    "indexed_by",
    "file_sha256",
    "canonical_json_sha256",
    "reject_duplicate_json_keys",
    "reject_nonfinite_json",
    "load_evidence_manifest",
    "parse_required_float",
    "load_rows",
    "validate_csv_contract",
    "normal_two_sided_p",
    "proportion_summary",
    "wilson_score_interval",
    "srm_summary",
    "required_sample_size",
    "required_guardrail_sample_size",
    "planning_alpha_critical_scale_pp",
    "approximate_joint_power_at_mde",
    "assert_close",
    "verify_expected_values",
    "all_guardrails_pass",
    "all_statistical_gates_pass",
    "all_data_quality_premises_pass",
    "all_reversibility_readiness_pass",
    "security_hard_stop_gate_pass",
    "all_governance_domains_clear",
    "platform_context_gate_pass",
    "version_lineage_gate_pass",
    "claim_applicability_gate_pass",
    "platform_contract_gate_pass",
    "compute_statistical_recommendation",
    "compute_evidence_gates",
    "compute_final_decision",
    "run_gate_algebra_self_tests",
    "print_report",
    "main",
)
REPRODUCER_CONTRACT_AST_SHA256 = (
    "f5fd946f6af3f19f7a2d40e4307ae90722f4f7b6a3d6799732d3754f33ad802e"
)

RISK_REGISTER_COLUMNS = [
    "領域 (domain)",
    "受影響人口 (affected population)",
    "風險／傷害 (risk / harm)",
    "訊號 (signal)",
    "門檻 (threshold)",
    "控制措施 (control)",
    "負責人 (owner)",
    "批准者 (approver)",
    "批准結果／證據 (approval result / evidence)",
    "剩餘風險／行動 (residual risk / action)",
]

RISK_REGISTER_DOMAINS = [
    "validity",
    "privacy",
    "ethics",
    "security",
    "fairness",
    "accessibility",
    "reversibility",
]

REQUIRED_PACKET_FIELDS = [
    "<assignment_key_cardinality>",
    "<assignment_event_join_contract>",
    "<assignment_exposure_metric_version_lineage>",
    "<version_lineage_result_and_mode>",
    "<version_inventory_snapshot_and_version>",
    "<version_inventory_checked_at>",
    "<assignment_contract_and_allocator_versions>",
    "<configuration_contract_and_treatment_build_versions>",
    "<assignment_exposure_outcome_schema_versions>",
    "<metric_definition_and_analysis_query_versions>",
    "<data_snapshot_sha256>",
    "<join_contract_version>",
    "<expected_version_allowlist>",
    "<version_compatibility_result>",
    "<version_drift_decision>",
    "<version_lineage_owner_evidence_and_limitation>",
    "<practical_threshold_and_unit>",
    "<practical_threshold_basis>",
    "<solve_for_n_or_solve_for_mde>",
    "<mde_inputs>",
    "<mde_practical_threshold_comparison>",
    "<claim_family>",
    "<claim_roles>",
    "<data_quality_gate_result>",
    "<governance_veto_gate_result>",
    "<data_lineage_gate_result>",
    "<platform_context_gate_result>",
    "<security_hard_stop_gate_result>",
    "<claim_applicability_gate_result>",
    "<platform_contract_gate_result>",
    "<platform_context_gate_result>",
    "<security_hard_stop_gate_result>",
    "<claim_applicability_gate_result>",
    "<platform_contract_gate_result>",
    "<srm_gate_result>",
    "<sample_size_gate_result>",
    "<primary_gate_result>",
    "<guardrail_gate_result>",
    "<reversibility_gate_result>",
    "<statistical_recommendation>",
    "<claim_applicability_ledger_record_id>",
    "<claim_applicability_result_and_mode>",
    "<claim_ledger_snapshot_and_version>",
    "<claim_ledger_checked_at>",
    "<claim_id>",
    "<claim_text>",
    "<claim_status>",
    "<claim_review_by_timestamp>",
    "<claim_replication_status_and_trigger>",
    "<claim_supersession_invalidation_policy>",
    "<claim_ledger_owner>",
    "<claim_ledger_evidence_ref>",
    "<claim_ledger_limitation>",
    "<applicable_population>",
    "<excluded_population>",
    "<applicable_product_surface>",
    "<excluded_product_surface>",
    "<applicable_context>",
    "<excluded_context>",
    "<applicable_treatment_version>",
    "<excluded_treatment_version>",
    "<applicable_outcome_window>",
    "<excluded_outcome_window>",
    "<supported_decision_claim>",
    "<unsupported_decision_claim>",
    "<population_evidence_and_version>",
    "<product_surface_evidence_and_version>",
    "<context_evidence_and_version>",
    "<treatment_version_evidence>",
    "<outcome_window_evidence_and_version>",
    "<claim_evidence_and_version>",
    "<population_residual_action_and_owner>",
    "<product_surface_residual_action_and_owner>",
    "<context_residual_action_and_owner>",
    "<treatment_version_residual_action_and_owner>",
    "<outcome_window_residual_action_and_owner>",
    "<claim_residual_action_and_owner>",
    "<trigger_contract_status>",
    "<trigger_rule>",
    "<trigger_decision_time>",
    "<trigger_treatment_influence_assessment>",
    "<all_up_itt_role>",
    "<triggered_claim>",
    "<triggered_complement_estimand_and_evidence>",
    "<zero_complement_shortcut_status>",
    "<trigger_not_applicable_reason_and_evidence>",
    "<time_to_event_contract_status>",
    "<time_origin>",
    "<delayed_entry_rule>",
    "<event_definition>",
    "<event_horizon_and_maturity>",
    "<event_or_censoring_status_schema>",
    "<censoring_time_reason_and_mechanism>",
    "<competing_event_strategy>",
    "<time_to_event_not_applicable_reason_and_evidence>",
    "<concurrent_registry_snapshot_and_version>",
    "<platform_context_result_and_mode>",
    "<concurrent_registry_checked_at>",
    "<concurrent_experiment_ids_or_none>",
    "<concurrent_namespace_layer_and_unit>",
    "<shared_exposure_surfaces_and_resources>",
    "<overlap_decision_mutex_orthogonal_or_factorial>",
    "<interaction_assessment_and_action>",
    "<concurrent_experiment_owner>",
    "<concurrent_evidence_ref_and_limitation>",
    "<security_hard_stop_result_and_mode>",
    "<security_hard_stop_signal>",
    "<security_hard_stop_threshold>",
    "<security_preventive_and_detective_controls>",
    "<security_hard_stop_owner>",
    "<security_stop_new_exposure_action>",
    "<security_rollback_target>",
    "<security_rollback_path_and_authority>",
    "<security_rollback_readiness_evidence>",
    "<security_hard_stop_checked_at>",
    "<security_hard_stop_evidence_ref_and_limitation>",
]

REQUIRED_PACKET_INPUT_LINES = [
    "實用門檻 practical threshold：<practical_threshold_and_unit>",
    "實用門檻依據：<practical_threshold_basis>",
    "| 指派鍵 cardinality | `<assignment_key_cardinality>` |",
    "| 指派至事件 join 契約 | `<assignment_event_join_contract>` |",
    "| 指派、曝露與指標版本 lineage | `<assignment_exposure_metric_version_lineage>` |",
    "| Inventory snapshot／版本 | `<version_inventory_snapshot_and_version>` |",
    "| Expected version allowlist | `<expected_version_allowlist>` |",
    "| Compatibility result | `<version_compatibility_result>` |",
    "| Drift decision | `<version_drift_decision>` |",
    "| Power planning mode | `<solve_for_n_or_solve_for_mde>` |",
    "| MDE inputs | `<mde_inputs>` |",
    "| MDE 與實用門檻比較 | `<mde_practical_threshold_comparison>` |",
    "Claim family：<claim_family>",
    "Claim 角色：<claim_roles>",
    "Data-quality gate：<data_quality_gate_result>",
    "Data-lineage gate：<data_lineage_gate_result>",
    "Platform-context gate：<platform_context_gate_result>",
    "Security-hard-stop gate：<security_hard_stop_gate_result>",
    "Claim-applicability gate：<claim_applicability_gate_result>",
    "Platform-contract gate：<platform_contract_gate_result>",
    "Platform-context gate：<platform_context_gate_result>",
    "Security-hard-stop gate：<security_hard_stop_gate_result>",
    "Claim-applicability gate：<claim_applicability_gate_result>",
    "Platform-contract gate：<platform_contract_gate_result>",
    "SRM gate：<srm_gate_result>",
    "Sample-size gate：<sample_size_gate_result>",
    "Primary gate：<primary_gate_result>",
    "Guardrail gate：<guardrail_gate_result>",
    "Governance veto gate：<governance_veto_gate_result>",
    "Reversibility gate：<reversibility_gate_result>",
    "統計建議：<statistical_recommendation>",
    "主張適用性清單紀錄：<claim_applicability_ledger_record_id>",
    "Record ID：<claim_applicability_ledger_record_id>",
    "Ledger snapshot／版本：<claim_ledger_snapshot_and_version>",
    "Replication status／trigger：<claim_replication_status_and_trigger>",
    "Supersession／invalidation policy：<claim_supersession_invalidation_policy>",
    "| 觸發規則 | `<trigger_rule>` |",
    "| 觸發判定時間 | `<trigger_decision_time>` |",
    "| 全體 ITT 角色 | `<all_up_itt_role>` |",
    "| 觸發補集 estimand／證據 | `<triggered_complement_estimand_and_evidence>` |",
    "| 每單位事件／設限 schema | `<event_or_censoring_status_schema>` |",
    "| Registry snapshot／版本 | `<concurrent_registry_snapshot_and_version>` |",
    "| Checked at | `<concurrent_registry_checked_at>` |",
    "| 重疊處置 | `<overlap_decision_mutex_orthogonal_or_factorial>` |",
    "| Security signal | `<security_hard_stop_signal>` |",
    "| 不可接受門檻 | `<security_hard_stop_threshold>` |",
    "| 停止新增曝露動作 | `<security_stop_new_exposure_action>` |",
    "| Rollback path／權限 | `<security_rollback_path_and_authority>` |",
]

PACKET_ASSIGNMENT_OPERATIONAL_ROWS = (
    "| 指派鍵 cardinality | `<assignment_key_cardinality>` |",
    "| 指派至事件 join 契約 | `<assignment_event_join_contract>` |",
    "| 指派、曝露與指標版本 lineage | `<assignment_exposure_metric_version_lineage>` |",
)

PACKET_DECISION_INPUT_LINES = (
    "Data-quality gate：<data_quality_gate_result>",
    "Data-lineage gate：<data_lineage_gate_result>",
    "Platform-context gate：<platform_context_gate_result>",
    "Security-hard-stop gate：<security_hard_stop_gate_result>",
    "Claim-applicability gate：<claim_applicability_gate_result>",
    "Platform-contract gate：<platform_contract_gate_result>",
    "SRM gate：<srm_gate_result>",
    "Sample-size gate：<sample_size_gate_result>",
    "Primary gate：<primary_gate_result>",
    "Guardrail gate：<guardrail_gate_result>",
    "Governance veto gate：<governance_veto_gate_result>",
    "Reversibility gate：<reversibility_gate_result>",
    "Secondary interpretation：<secondary_interpretation>",
    "統計建議：<statistical_recommendation>",
    "主張適用性清單紀錄：<claim_applicability_ledger_record_id>",
    "條件式決策：<ship_or_hold_or_stop_or_learn>",
    "決策理由：<decision_rationale>",
    "已知限制：<known_limitations>",
    "未解問題：<open_questions>",
)

PACKET_DECISION_INPUT_BLOCK = "\n".join(
    ("```text", *PACKET_DECISION_INPUT_LINES, "```")
)

PACKET_DECISION_RULES = (
    "`sample-size=PASS AND SRM=PASS AND primary=PASS AND every required guardrail=PASS`",
    "`data-quality=PASS`、`platform-contract=PASS`、"
    "`governance veto=CLEAR` 與 `reversibility=PASS`",
    "`data-lineage=PASS AND platform-context=PASS AND "
    "security-hard-stop=PASS AND claim-applicability=PASS`",
    "`governance veto=CLEAR`",
    "`VETO` 優先於 primary 結果",
    "lineage 無法唯一重建",
    "platform context 不可重建",
    "主張超出 ledger 支持範圍",
    "未完成的 `CONDITIONAL`",
)

APPLICABILITY_LEDGER_HEADER = (
    "| 適用面向 | 證據支持範圍 | 不支持／排除範圍 | "
    "證據與版本 | 剩餘行動／owner |"
)

APPLICABILITY_LEDGER_ROWS = [
    "| 目標人口 | `<applicable_population>` | `<excluded_population>` | `<population_evidence_and_version>` | `<population_residual_action_and_owner>` |",
    "| 產品／surface | `<applicable_product_surface>` | `<excluded_product_surface>` | `<product_surface_evidence_and_version>` | `<product_surface_residual_action_and_owner>` |",
    "| 地區／語言／情境 | `<applicable_context>` | `<excluded_context>` | `<context_evidence_and_version>` | `<context_residual_action_and_owner>` |",
    "| Treatment／實作版本 | `<applicable_treatment_version>` | `<excluded_treatment_version>` | `<treatment_version_evidence>` | `<treatment_version_residual_action_and_owner>` |",
    "| Outcome／觀察窗 | `<applicable_outcome_window>` | `<excluded_outcome_window>` | `<outcome_window_evidence_and_version>` | `<outcome_window_residual_action_and_owner>` |",
    "| 決策 claim | `<supported_decision_claim>` | `<unsupported_decision_claim>` | `<claim_evidence_and_version>` | `<claim_residual_action_and_owner>` |",
]

CLAIM_LEDGER_OPERATIONAL_INPUT_LINES = (
    "Record ID：<claim_applicability_ledger_record_id>",
    "Result／mode：<claim_applicability_result_and_mode>",
    "Ledger snapshot／版本：<claim_ledger_snapshot_and_version>",
    "Checked at：<claim_ledger_checked_at>",
    "Claim ID：<claim_id>",
    "Claim text：<claim_text>",
    "Claim status：<claim_status>",
    "Review by：<claim_review_by_timestamp>",
    "Replication status／trigger：<claim_replication_status_and_trigger>",
    "Supersession／invalidation policy：<claim_supersession_invalidation_policy>",
    "Owner：<claim_ledger_owner>",
    "Evidence reference：<claim_ledger_evidence_ref>",
    "Limitation：<claim_ledger_limitation>",
)

RESULTS_TABLE_HEADER = (
    "| 指標 ID | 角色 | A | B | B − A | "
    "CI（level／method） | p-value | Gate |"
)
RESULTS_CI_DESCRIPTION = (
    "`<confidence_interval_1>` | 由預先 uncertainty method 算出的區間，"
    "逐列標明 level 與 method"
)

CRITICAL_CONTRACT_PATHS = (
    TUTORIALS / "templates" / "experiment-packet.md",
    TUTORIALS / "3.0.0-capstone-end-to-end-experiment.md",
)

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
TERMINOLOGY_ROW_RE = re.compile(r"^\| `([^`]+)` \|")
STEP_RE = re.compile(
    r"(?m)^#{2,3} 步驟 \d+(?: \(Step \d+\))?[：:].*?(?=^#{2,3} 步驟 \d+|^## |\Z)",
    re.DOTALL,
)


def markdown_files() -> list[Path]:
    return sorted(path for path in ROOT.rglob("*.md") if ".git" not in path.parts)


def tutorial_files() -> list[Path]:
    return sorted(TUTORIALS.glob("[123].*.md"))


def normalize_contract_text(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[*~]+", "", text.replace("`", ""))
    return re.sub(r"\s+", " ", text.lower()).strip()


def capstone_markdown_tables(text: str) -> list[str]:
    """Return complete Markdown tables, including every contiguous data row."""

    lines = text.splitlines()
    tables: list[str] = []
    index = 0
    while index + 1 < len(lines):
        header = lines[index]
        separator = lines[index + 1]
        separator_cells = separator.strip().strip("|").split("|")
        is_separator = (
            header.startswith("|")
            and separator.startswith("|")
            and bool(separator_cells)
            and all(
                re.fullmatch(r"\s*:?-{3,}:?\s*", cell) is not None
                for cell in separator_cells
            )
        )
        if not is_separator:
            index += 1
            continue

        end = index + 2
        while end < len(lines) and lines[end].startswith("|"):
            end += 1
        tables.append("\n".join(lines[index:end]))
        index = end
    return tables


def capstone_fenced_blocks(text: str) -> list[str]:
    """Return whole fenced blocks so operational examples are exact-pinned."""

    return [
        match.group(0)
        for match in re.finditer(
            r"(?ms)^```[^\n]*\n.*?^```[ \t]*$",
            text,
        )
    ]


def strip_markdown_html_comments(text: str) -> str:
    """Remove HTML comments before evaluating learner-visible Markdown."""

    return re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)


def check_capstone_hidden_operational_comments(
    capstone_text: str, errors: list[str]
) -> None:
    """Reject Capstone tables, fences, or machine output hidden in comments."""

    comment_is_open = False
    for delimiter in re.finditer(r"<!--|-->", capstone_text):
        line_number = capstone_text[: delimiter.start()].count("\n") + 1
        if delimiter.group() == "<!--":
            if comment_is_open:
                errors.append(
                    "docs/tutorials/3.0.0-capstone-end-to-end-experiment.md:"
                    f"{line_number} HTML comment 不得巢狀或重複開啟"
                )
            comment_is_open = True
            continue
        if not comment_is_open:
            line_start = capstone_text.rfind(
                "\n", 0, delimiter.start()
            ) + 1
            line_end = capstone_text.find("\n", delimiter.end())
            if line_end == -1:
                line_end = len(capstone_text)
            if capstone_text[line_start:line_end].strip() == "-->":
                errors.append(
                    "docs/tutorials/3.0.0-capstone-end-to-end-experiment.md:"
                    f"{line_number} 含未配對的 HTML comment 結束標記"
                )
            continue
        comment_is_open = False
    if comment_is_open:
        line_number = capstone_text.rfind("<!--")
        line_number = capstone_text[:line_number].count("\n") + 1
        errors.append(
            "docs/tutorials/3.0.0-capstone-end-to-end-experiment.md:"
            f"{line_number} 含未閉合的 HTML comment；不得隱藏後續 "
            "learner-visible content"
        )

    output_label_pattern = re.compile(
        rf"(?m)^(?:{'|'.join(map(re.escape, CAPSTONE_OUTPUT_LABELS))}):"
    )
    for match in re.finditer(
        r"<!--(?P<body>.*?)-->",
        capstone_text,
        flags=re.DOTALL,
    ):
        body = match.group("body")
        has_operational_content = bool(
            capstone_markdown_tables(body)
            or capstone_fenced_blocks(body)
            or output_label_pattern.search(body)
        )
        if not has_operational_content:
            continue
        line_number = capstone_text[: match.start()].count("\n") + 1
        errors.append(
            "docs/tutorials/3.0.0-capstone-end-to-end-experiment.md:"
            f"{line_number} 不得以 HTML comment 隱藏 operational "
            "table、fenced block 或 machine output"
        )


def capstone_marker_section(
    text: str,
    start_marker: str,
    end_marker: str,
    context: str,
    errors: list[str],
) -> str | None:
    """Return content between two unique ordered markers."""

    start_count = text.count(start_marker)
    end_count = text.count(end_marker)
    if start_count != 1 or end_count != 1:
        errors.append(
            f"{context} section marker 必須各恰好一次："
            f"start={start_count}, end={end_count}"
        )
        return None

    start = text.index(start_marker) + len(start_marker)
    end = text.index(end_marker)
    if end <= start:
        errors.append(f"{context} section marker 順序錯誤")
        return None
    return text[start:end]


def check_capstone_exact_table_between(
    text: str,
    start_marker: str,
    end_marker: str,
    expected_table: str,
    context: str,
    errors: list[str],
) -> None:
    """Require one complete canonical table between scoped markers."""

    section = capstone_marker_section(
        text,
        start_marker,
        end_marker,
        context,
        errors,
    )
    if section is None:
        return
    observed_tables = capstone_markdown_tables(section)
    if observed_tables != [expected_table]:
        errors.append(
            f"{context} table 漂移："
            f"expected={[expected_table]!r}, actual={observed_tables!r}"
        )


def check_capstone_exact_fence_between(
    text: str,
    start_marker: str,
    end_marker: str,
    expected_fence: str,
    context: str,
    errors: list[str],
) -> None:
    """Require one complete canonical fenced block between scoped markers."""

    section = capstone_marker_section(
        text,
        start_marker,
        end_marker,
        context,
        errors,
    )
    if section is None:
        return
    observed_fences = capstone_fenced_blocks(section)
    if observed_fences != [expected_fence]:
        errors.append(
            f"{context} fenced block 漂移："
            f"expected={[expected_fence]!r}, actual={observed_fences!r}"
        )


def check_capstone_exact_block_between(
    text: str,
    start_marker: str,
    end_marker: str,
    expected_block: str,
    context: str,
    errors: list[str],
) -> None:
    """Require the entire canonical value-bearing block in its owner scope."""

    section = capstone_marker_section(
        text,
        start_marker,
        end_marker,
        context,
        errors,
    )
    if section is None:
        return
    observed = section.strip()
    if observed != expected_block:
        errors.append(
            f"{context} block 漂移："
            f"expected={expected_block!r}, actual={observed!r}"
        )


def check_capstone_fixed_case_doc_contract(
    capstone_text: str, errors: list[str]
) -> None:
    """Pin learner-visible fixed-case inputs, calculations, and answers."""

    capstone_text = strip_markdown_html_comments(capstone_text)
    case_data = capstone_marker_section(
        capstone_text,
        CAPSTONE_CASE_DATA_HEADING,
        CAPSTONE_FLOW_HEADING,
        "3.0.0 capstone 案例與資料",
        errors,
    )
    if case_data is not None:
        artifact_section = capstone_marker_section(
            case_data,
            "本章產物：",
            "`證據清單`使用 breaking schema",
            "3.0.0 capstone artifact links",
            errors,
        )
        if artifact_section is not None:
            observed_links = re.findall(
                r"(?m)^- \[([^\]]+)\]\(([^)]+)\)$",
                artifact_section,
            )
            if observed_links != list(CAPSTONE_ARTIFACT_LINKS):
                errors.append(
                    "3.0.0 capstone artifact links 必須依 canonical "
                    "label/target 順序："
                    f"expected={list(CAPSTONE_ARTIFACT_LINKS)!r}, "
                    f"actual={observed_links!r}"
                )

        intro_lines = [
            line
            for line in case_data.splitlines()
            if line.startswith("`證據清單`使用 breaking schema")
        ]
        if intro_lines != [CAPSTONE_CASE_DATA_INTRO]:
            errors.append(
                "3.0.0 capstone schema／hash／evidence-boundary intro 漂移："
                f"expected={[CAPSTONE_CASE_DATA_INTRO]!r}, "
                f"actual={intro_lines!r}"
            )

        final_marker = "最後一行必須是："
        if case_data.count(final_marker) != 1:
            errors.append(
                "3.0.0 capstone canonical verification marker 必須恰好一次"
            )
        else:
            verification_section = case_data[
                case_data.index(final_marker) + len(final_marker) :
            ]
            verification_fences = capstone_fenced_blocks(
                verification_section
            )
            if verification_fences != [
                CAPSTONE_FINAL_VERIFICATION_DOC_FENCE
            ]:
                errors.append(
                    "3.0.0 capstone canonical verification fence 漂移："
                    f"expected={[CAPSTONE_FINAL_VERIFICATION_DOC_FENCE]!r}, "
                    f"actual={verification_fences!r}"
                )

    step1 = capstone_marker_section(
        capstone_text,
        CAPSTONE_STEP_1_HEADING,
        CAPSTONE_STEP_2_HEADING,
        "3.0.0 capstone Step 1",
        errors,
    )
    if step1 is not None:
        check_capstone_exact_table_between(
            step1,
            "範例中繼資料：",
            "`預期結果`",
            CAPSTONE_STEP1_METADATA_DOC_TABLE,
            "3.0.0 capstone Step 1 metadata",
            errors,
        )

    step3 = capstone_marker_section(
        capstone_text,
        CAPSTONE_STEP_3_HEADING,
        CAPSTONE_STEP_4_HEADING,
        "3.0.0 capstone Step 3",
        errors,
    )
    if step3 is not None:
        check_capstone_exact_table_between(
            step3,
            "`操作或例子`",
            "工程上至少記錄：",
            CAPSTONE_STEP3_DESIGN_DOC_TABLE,
            "3.0.0 capstone Step 3 design",
            errors,
        )

    step4 = capstone_marker_section(
        capstone_text,
        CAPSTONE_STEP_4_HEADING,
        CAPSTONE_STEP_5_HEADING,
        "3.0.0 capstone Step 4",
        errors,
    )
    if step4 is not None:
        check_capstone_exact_table_between(
            step4,
            "`操作或例子`",
            "必要資料規則：",
            CAPSTONE_STEP4_METRIC_DOC_TABLE,
            "3.0.0 capstone Step 4 metric contract",
            errors,
        )

    step5 = capstone_marker_section(
        capstone_text,
        CAPSTONE_STEP_5_HEADING,
        CAPSTONE_STEP_6_HEADING,
        "3.0.0 capstone Step 5",
        errors,
    )
    if step5 is not None:
        check_capstone_exact_table_between(
            step5,
            "規劃輸入：",
            "以下是本章對兩個獨立 Bernoulli 組、",
            CAPSTONE_PLANNING_INPUT_DOC_TABLE,
            "3.0.0 capstone Step 5 planning input",
            errors,
        )
        check_capstone_exact_block_between(
            step5,
            r"代入 \(z_{0.975}=1.960\)、\(z_{0.80}=0.842\)：",
            "Guardrail 也必須在看資料前規劃。",
            CAPSTONE_PRIMARY_SAMPLE_RESULT_DOC_BLOCK,
            "3.0.0 capstone Step 5 primary sample result",
            errors,
        )
        check_capstone_exact_table_between(
            step5,
            "Guardrail 也必須在看資料前規劃。",
            "整體樣本取所有必要 gate 的最大值：",
            CAPSTONE_GUARDRAIL_PLANNING_DOC_TABLE,
            "3.0.0 capstone Step 5 guardrail planning",
            errors,
        )
        check_capstone_exact_fence_between(
            step5,
            "整體樣本取所有必要 gate 的最大值：",
            "三項安全主張是 `all-must-pass`",
            CAPSTONE_OVERALL_SAMPLE_DOC_FENCE,
            "3.0.0 capstone Step 5 overall sample",
            errors,
        )

    step6 = capstone_marker_section(
        capstone_text,
        CAPSTONE_STEP_6_HEADING,
        CAPSTONE_STEP_7_HEADING,
        "3.0.0 capstone Step 6",
        errors,
    )
    if step6 is not None:
        check_capstone_exact_fence_between(
            step6,
            "OrbitNote 採固定樣本設計：",
            "上線前檢查：",
            CAPSTONE_FIXED_SAMPLE_EXECUTION_DOC_FENCE,
            "3.0.0 capstone Step 6 fixed-sample execution",
            errors,
        )

    step7 = capstone_marker_section(
        capstone_text,
        CAPSTONE_STEP_7_HEADING,
        CAPSTONE_STEP_8_HEADING,
        "3.0.0 capstone Step 7",
        errors,
    )
    if step7 is not None:
        check_capstone_exact_block_between(
            step7,
            "實際指派：",
            "固定案例還需要下列十項 QA premises；",
            CAPSTONE_STEP7_AGGREGATE_DOC_BLOCK,
            "3.0.0 capstone Step 7 assignment／SRM／exposure",
            errors,
        )
        check_capstone_exact_table_between(
            step7,
            (
                "固定案例還需要下列十項 QA premises；它們都在 manifest "
                "中記為 `PASS` 與 `CASE_ASSERTION`，每項均有 "
                "`evidence_ref`、`owner`、`checked_at` 與 `limitation`："
            ),
            "其中 `aggregate_reconciliation`",
            CAPSTONE_QA_PREMISES_DOC_TABLE,
            "3.0.0 capstone Step 7 QA premises",
            errors,
        )

    step8 = capstone_marker_section(
        capstone_text,
        CAPSTONE_STEP_8_HEADING,
        CAPSTONE_STEP_9_HEADING,
        "3.0.0 capstone Step 8",
        errors,
    )
    if step8 is not None:
        check_capstone_exact_block_between(
            step8,
            "\nPrimary：\n",
            "\n全部結果：\n",
            CAPSTONE_PRIMARY_CALCULATION_DOC_BLOCK,
            "3.0.0 capstone Step 8 primary calculation",
            errors,
        )
        check_capstone_exact_table_between(
            step8,
            "全部結果：",
            "多重性解讀：",
            CAPSTONE_RESULT_SUMMARY_DOC_TABLE,
            "3.0.0 capstone Step 8 result summary",
            errors,
        )

    answers = capstone_marker_section(
        capstone_text,
        "### 答案",
        "## 退出條件",
        "3.0.0 capstone fixed-case answers",
        errors,
    )
    if answers is not None:
        observed_answers = [
            line
            for line in answers.splitlines()
            if re.match(r"^(?:5|6|7|8|9|10|11)\. ", line)
        ]
        if observed_answers != list(CAPSTONE_FIXED_ANSWER_LINES):
            errors.append(
                "3.0.0 capstone fixed-case answers 5–11 必須恰好一次且依序："
                f"expected={list(CAPSTONE_FIXED_ANSWER_LINES)!r}, "
                f"actual={observed_answers!r}"
            )


def check_capstone_step9_doc_contract(
    capstone_text: str, errors: list[str]
) -> None:
    """Pin Step 9 gates, evidence tables, and worked-case machine output."""

    capstone_text = strip_markdown_html_comments(capstone_text)
    step9 = capstone_marker_section(
        capstone_text,
        CAPSTONE_STEP_9_HEADING,
        CAPSTONE_STEP_10_HEADING,
        "3.0.0 capstone Step 9",
        errors,
    )
    if step9 is None:
        return

    table_contracts = (
        (
            "statistical gate",
            (
                "7. 執行下列四個統計 gates，產生 "
                "`statistical_recommendation`："
            ),
            (
                "8. 以同一組 production gate helpers 執行 in-memory "
                "fail-closed truth tables"
            ),
            CAPSTONE_STATISTICAL_GATE_DOC_TABLE,
        ),
        (
            "分層輸出",
            (
                "四個 statistical gate 全部通過只產生統計建議 `SHIP_B`，"
                "不能自行成為最終發布決策。腳本的分層輸出為："
            ),
            "治理紀錄固定為：",
            CAPSTONE_LAYERED_OUTPUT_DOC_TABLE,
        ),
        (
            "governance",
            "治理紀錄固定為：",
            "任一 review `FAIL`",
            CAPSTONE_GOVERNANCE_DOC_TABLE,
        ),
        (
            "method applicability",
            (
                "`方法適用性清單 (method applicability ledger)`在 "
                "manifest 中使用 `applicability_ledger` 欄位："
            ),
            (
                "`P15` 在 manifest 中保存獨立的 "
                "`claim_applicability_ledger` 紀錄"
            ),
            CAPSTONE_METHOD_APPLICABILITY_DOC_TABLE,
        ),
    )
    for table_name, start_marker, end_marker, expected_table in table_contracts:
        table_section = capstone_marker_section(
            step9,
            start_marker,
            end_marker,
            f"3.0.0 capstone Step 9 {table_name}",
            errors,
        )
        if table_section is None:
            continue
        observed_tables = capstone_markdown_tables(table_section)
        if observed_tables != [expected_table]:
            errors.append(
                f"3.0.0 capstone Step 9 {table_name} table 漂移："
                f"expected={[expected_table]!r}, actual={observed_tables!r}"
            )

    output_section = capstone_marker_section(
        step9,
        "固定 worked case 的輸出尾段為：",
        (
            "若 manifest schema／labels／hash、counts、expected statistics、"
            "sample plan、`P12–P15` platform contract 或條件式決策漂移，"
            "腳本會向 stderr 列出差異並以 `1` 結束。"
        ),
        "3.0.0 capstone Step 9 machine-output",
        errors,
    )
    if output_section is None:
        return

    fenced_blocks = capstone_fenced_blocks(output_section)
    if fenced_blocks != [CAPSTONE_MACHINE_OUTPUT_DOC_FENCE]:
        errors.append(
            "3.0.0 capstone Step 9 machine-output 必須逐行符合 "
            "canonical detail-bearing fenced block："
            f"expected={[CAPSTONE_MACHINE_OUTPUT_DOC_FENCE]!r}, "
            f"actual={fenced_blocks!r}"
        )


def capstone_manifest_doc_projection(
    manifest: dict[str, object],
) -> dict[str, dict[str, tuple[str, ...]]]:
    """Project canonical manifest fields into the four learner-visible blocks."""

    def mapping(value: object) -> dict[str, object]:
        return value if isinstance(value, dict) else {}

    def raw(value: object) -> str:
        if isinstance(value, str):
            return value
        return json.dumps(
            value,
            ensure_ascii=False,
            separators=(",", ":"),
        )

    def code(value: object) -> str:
        return f"`{raw(value)}`"

    version_lineage = mapping(manifest.get("version_lineage_contract"))
    event_schemas = mapping(version_lineage.get("event_schema_versions"))
    version_allowlist = mapping(
        version_lineage.get("expected_version_allowlist")
    )
    p12_rows = [
        "| Manifest field | 固定案例值 |",
        "|---|---|",
        f"| `result` | {code(version_lineage.get('result'))} |",
        (
            "| `verification_mode` | "
            f"{code(version_lineage.get('verification_mode'))} |"
        ),
        (
            "| `inventory_snapshot_id` | "
            f"{code(version_lineage.get('inventory_snapshot_id'))} |"
        ),
        (
            "| `inventory_snapshot_version` | "
            f"{code(version_lineage.get('inventory_snapshot_version'))} |"
        ),
        f"| `checked_at` | {code(version_lineage.get('checked_at'))} |",
        (
            "| `assignment_contract_version` | "
            f"{code(version_lineage.get('assignment_contract_version'))} |"
        ),
        (
            "| `allocator_version` | "
            f"{code(version_lineage.get('allocator_version'))} |"
        ),
        (
            "| `configuration_contract_version` | "
            f"{code(version_lineage.get('configuration_contract_version'))} |"
        ),
        (
            "| `treatment_build_version` | "
            f"{code(version_lineage.get('treatment_build_version'))} |"
        ),
    ]
    for field in ("assignment", "exposure", "outcome"):
        p12_rows.append(
            f"| `event_schema_versions.{field}` | "
            f"{code(event_schemas.get(field))} |"
        )
    for field in (
        "metric_definition_version",
        "analysis_query_version",
        "data_snapshot_sha256",
        "join_contract_version",
    ):
        p12_rows.append(
            f"| `{field}` | {code(version_lineage.get(field))} |"
        )
    for field in (
        "assignment_contract",
        "allocator",
        "configuration_contract",
        "treatment_build",
        "assignment_event_schema",
        "exposure_event_schema",
        "outcome_event_schema",
        "metric_definition",
        "analysis_query",
        "join_contract",
    ):
        p12_rows.append(
            f"| `expected_version_allowlist.{field}` | "
            f"{code(version_allowlist.get(field))} |"
        )
    for field in ("compatibility_result", "drift_decision", "owner"):
        p12_rows.append(
            f"| `{field}` | {code(version_lineage.get(field))} |"
        )
    p12_rows.extend(
        (
            "| `evidence_ref` | "
            f"{code(version_lineage.get('evidence_ref'))} |",
            "| `limitation` | "
            f"{raw(version_lineage.get('limitation'))} |",
        )
    )

    platform_context = mapping(manifest.get("platform_context_review"))
    p13_rows = [
        "| Manifest field | 固定案例值 |",
        "|---|---|",
        f"| `result` | {code(platform_context.get('result'))} |",
        (
            "| `verification_mode` | "
            f"{code(platform_context.get('verification_mode'))} |"
        ),
        (
            "| `registry_snapshot_id` | "
            f"{code(platform_context.get('registry_snapshot_id'))} |"
        ),
        (
            "| `registry_snapshot_version` | "
            f"{code(platform_context.get('registry_snapshot_version'))} |"
        ),
        f"| `checked_at` | {code(platform_context.get('checked_at'))} |",
        (
            "| `concurrent_experiment_ids` | "
            f"{code(platform_context.get('concurrent_experiment_ids'))}；"
            "由 registry snapshot 證明沒有同時活動實驗 |"
        ),
    ]
    for field in ("namespace", "layer", "randomization_unit"):
        p13_rows.append(
            f"| `{field}` | {code(platform_context.get(field))} |"
        )
    for field in ("shared_surfaces", "shared_resources"):
        p13_rows.append(
            f"| `{field}` | {code(platform_context.get(field))} |"
        )
    p13_rows.extend(
        (
            "| `overlap_decision` | "
            f"{code(platform_context.get('overlap_decision'))} |",
            "| `interaction_action` | "
            f"{raw(platform_context.get('interaction_action'))} |",
            f"| `owner` | {code(platform_context.get('owner'))} |",
            "| `evidence_ref` | "
            f"{code(platform_context.get('evidence_ref'))} |",
            "| `limitation` | "
            f"{raw(platform_context.get('limitation'))} |",
        )
    )

    governance_reviews = manifest.get("governance_reviews")
    security_review: dict[str, object] = {}
    if isinstance(governance_reviews, list):
        for review in governance_reviews:
            review_mapping = mapping(review)
            if review_mapping.get("domain") == "security":
                security_review = review_mapping
                break
    hard_stop = mapping(security_review.get("hard_stop_contract"))
    rollback_readiness = mapping(hard_stop.get("rollback_readiness"))
    p14_rows = [
        "| Manifest field | 固定案例值 |",
        "|---|---|",
        f"| `result` | {code(hard_stop.get('result'))} |",
        (
            "| `verification_mode` | "
            f"{code(hard_stop.get('verification_mode'))} |"
        ),
    ]
    for field in (
        "signal",
        "unacceptable_threshold",
        "controls",
    ):
        p14_rows.append(
            f"| `{field}` | {raw(hard_stop.get(field))} |"
        )
    p14_rows.append(f"| `owner` | {code(hard_stop.get('owner'))} |")
    for field in (
        "stop_new_exposure_action",
        "rollback_target",
        "rollback_path_and_authority",
    ):
        p14_rows.append(
            f"| `{field}` | {raw(hard_stop.get(field))} |"
        )
    p14_rows.extend(
        (
            "| `rollback_readiness.result` | "
            f"{code(rollback_readiness.get('result'))} |",
            "| `rollback_readiness.verification_mode` | "
            f"{code(rollback_readiness.get('verification_mode'))} |",
            "| `rollback_readiness.evidence_ref` | "
            f"{code(rollback_readiness.get('evidence_ref'))} |",
            "| `rollback_readiness.limitation` | "
            f"{raw(rollback_readiness.get('limitation'))} |",
            f"| `checked_at` | {code(hard_stop.get('checked_at'))} |",
            "| `evidence_ref` | "
            f"{code(hard_stop.get('evidence_ref'))} |",
            f"| `limitation` | {raw(hard_stop.get('limitation'))} |",
        )
    )

    claim_ledger = mapping(manifest.get("claim_applicability_ledger"))
    p15_code_fields = (
        "record_id",
        "result",
        "verification_mode",
        "ledger_snapshot_id",
        "ledger_snapshot_version",
        "checked_at",
        "claim_id",
        "claim_text",
        "claim_status",
        "review_by",
        "replication_status",
        "supersession_invalidation_policy",
        "owner",
        "evidence_ref",
        "limitation",
    )
    p15_code_rows = ["```text"]
    p15_code_rows.extend(
        f"{field}: {raw(claim_ledger.get(field))}"
        for field in p15_code_fields
    )
    p15_code_rows.append("```")

    dimensions = mapping(claim_ledger.get("dimensions"))
    p15_rows = [
        "| `dimensions` key | `supported_scope` | `excluded_scope` | "
        "`evidence_and_version` | `residual_action_and_owner` |",
        "|---|---|---|---|---|",
    ]
    for dimension_name in (
        "population",
        "product_surface",
        "context",
        "treatment_version",
        "outcome_window",
        "decision_claim",
    ):
        dimension = mapping(dimensions.get(dimension_name))
        p15_rows.append(
            f"| `{dimension_name}` | "
            f"{raw(dimension.get('supported_scope'))} | "
            f"{raw(dimension.get('excluded_scope'))} | "
            f"{raw(dimension.get('evidence_and_version'))} | "
            f"{raw(dimension.get('residual_action_and_owner'))} |"
        )

    return {
        "P12": {"tables": ("\n".join(p12_rows),), "fences": ()},
        "P13": {"tables": ("\n".join(p13_rows),), "fences": ()},
        "P14": {"tables": ("\n".join(p14_rows),), "fences": ()},
        "P15": {
            "tables": ("\n".join(p15_rows),),
            "fences": ("\n".join(p15_code_rows),),
        },
    }


def check_capstone_platform_doc_contract(
    capstone_text: str, errors: list[str]
) -> None:
    """Pin learner-visible P12–P15 operations inside their own sections."""

    capstone_text = strip_markdown_html_comments(capstone_text)
    try:
        with CAPSTONE_MANIFEST_PATH.open(encoding="utf-8") as handle:
            manifest = json.load(
                handle,
                object_pairs_hook=reject_duplicate_json_keys,
                parse_constant=reject_nonfinite_json,
            )
    except (OSError, ValueError, json.JSONDecodeError) as error:
        errors.append(
            "3.0.0 capstone P12–P15 manifest projection 無法建立："
            f"{error}"
        )
        return
    if not isinstance(manifest, dict):
        errors.append(
            "3.0.0 capstone P12–P15 manifest projection 根節點非物件"
        )
        return
    projected_contracts = capstone_manifest_doc_projection(manifest)

    for gate_id, contract in CAPSTONE_PLATFORM_DOC_CONTRACTS.items():
        start_marker = contract["start"]
        end_marker = contract["end"]
        if not isinstance(start_marker, str) or not isinstance(end_marker, str):
            errors.append(
                f"3.0.0 capstone {gate_id} verifier section marker 非字串"
            )
            continue
        if capstone_text.count(start_marker) != 1:
            errors.append(
                f"3.0.0 capstone {gate_id} 起始 marker 必須恰好一次"
            )
            continue
        start = capstone_text.index(start_marker) + len(start_marker)
        end = capstone_text.find(end_marker, start)
        if end == -1:
            errors.append(
                f"3.0.0 capstone {gate_id} 缺少章節結束 marker"
            )
            continue

        section = capstone_text[start:end]
        canonical_tables = list(contract["tables"])
        expected_tables = list(projected_contracts[gate_id]["tables"])
        if expected_tables != canonical_tables:
            errors.append(
                f"3.0.0 capstone {gate_id} manifest-to-doc canonical "
                "projection 漂移"
            )
        observed_tables = capstone_markdown_tables(section)
        if observed_tables != expected_tables:
            errors.append(
                f"3.0.0 capstone {gate_id} learner-visible operational "
                "table 漂移："
                f"expected={expected_tables!r}, actual={observed_tables!r}"
            )
        section_lines = section.splitlines()
        for expected_table in expected_tables:
            for expected_row in expected_table.splitlines():
                if section_lines.count(expected_row) != 1:
                    errors.append(
                        f"3.0.0 capstone {gate_id} operational table row "
                        "必須在本 section 恰好一次："
                        f"{expected_row}"
                    )

        canonical_fences = list(contract["fences"])
        expected_fences = list(projected_contracts[gate_id]["fences"])
        if expected_fences != canonical_fences:
            errors.append(
                f"3.0.0 capstone {gate_id} manifest-to-doc canonical "
                "code projection 漂移"
            )
        observed_fences = capstone_fenced_blocks(section)
        if observed_fences != expected_fences:
            errors.append(
                f"3.0.0 capstone {gate_id} learner-visible operational "
                "code block 漂移："
                f"expected={expected_fences!r}, actual={observed_fences!r}"
            )
        for expected_fence in expected_fences:
            for expected_line in expected_fence.splitlines()[1:-1]:
                if section_lines.count(expected_line) != 1:
                    errors.append(
                        f"3.0.0 capstone {gate_id} operational code line "
                        "必須在本 section 恰好一次："
                        f"{expected_line}"
                    )


def markdown_contract_blocks(text: str) -> list[tuple[int, str]]:
    """Return Markdown-aware paragraphs with their first source line.

    Wrapped prose and fenced examples stay together so a reversal cannot evade
    detection by inserting a soft line break. Headings, list items, and table
    rows start independent blocks to avoid borrowing a failure state from an
    unrelated nearby statement.
    """

    blocks: list[tuple[int, str]] = []
    current: list[str] = []
    first_line = 1
    in_fence = False

    def flush() -> None:
        nonlocal current
        if current:
            blocks.append((first_line, "\n".join(current)))
            current = []

    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped:
            flush()
            continue

        if stripped.startswith("```"):
            if in_fence:
                current.append(stripped)
                flush()
                in_fence = False
            else:
                flush()
                first_line = line_number
                current = [stripped]
                in_fence = True
            continue

        if in_fence:
            current.append(stripped)
            continue

        if stripped.startswith(">"):
            if current and not current[0].startswith(">"):
                flush()
            if not current:
                first_line = line_number
            current.append(stripped)
            continue

        if stripped.startswith("|"):
            if current and not current[0].startswith("|"):
                flush()
            if not current:
                first_line = line_number
            current.append(stripped)
            continue

        structural = bool(
            re.match(
                r"^(?:#{1,6}\s+|[-*+]\s+|\d+[.)]\s+)",
                stripped,
            )
        )
        if structural:
            flush()
            first_line = line_number
            current = [stripped]
            if stripped.startswith("#"):
                flush()
            continue

        if not current:
            first_line = line_number
        current.append(stripped)

    flush()
    return blocks


def contract_clauses(paragraph: str) -> list[str]:
    normalized = normalize_contract_text(paragraph)
    return [
        part.strip()
        for part in re.split(
            r"(?:(?<=[。！？?；;])|!(?!=))\s*|"
            r"[,，]\s*(?=(?:but|however|yet)\b|但|然而|不過|可是)|"
            r"\s+\|\s+",
            normalized,
        )
        if part.strip()
    ]


CONTRACT_GATE_SUBJECTS = {
    "platform_contract": (
        r"(?:platform[-_ ]?contract(?:[-_ ]?gate)?|"
        r"平台(?:契約|合約)(?:閘門)?)"
    ),
    "data_quality": (
        r"(?:data[-_ ]?quality(?:[-_ ]?(?:premises|gate))?|"
        r"資料品質(?:前提|閘門)?)"
    ),
    "quality_assurance": r"(?:\bqa(?:[-_ ]?gate)?\b|品質保證(?:閘門)?)",
    "data_lineage": (
        r"(?:data[-_ ]?lineage(?:[-_ ]?gate)?|資料(?:血緣|lineage)(?:閘門)?)"
    ),
    "platform_context": (
        r"(?:platform[-_ ]?context(?:[-_ ]?gate)?|平台情境(?:閘門)?)"
    ),
    "security_hard_stop": (
        r"(?:security[-_ ]?hard[-_ ]?stop(?:[-_ ]?gate)?|"
        r"安全硬性停止(?:閘門)?)"
    ),
    "claim_applicability": (
        r"(?:claim[-_ ]?applicability(?:[-_ ]?gate)?|"
        r"主張適用性(?:閘門)?)"
    ),
    "governance": (
        r"(?:governance(?:[-_ ]?gate)?|治理(?:閘門)?)"
    ),
    "reversibility": (
        r"(?:reversibility(?:[-_ ]?gate)?|可逆性(?:閘門)?)"
    ),
}


def contract_gate_state_updates(clause: str) -> dict[str, str]:
    updates: dict[str, str] = {}
    fail_state = r"(?:fail(?:ed|ure)?|false|失敗|未通過|不通過)"
    pass_state = r"(?:pass(?:ed|es|ing)?|true|通過)"

    for key, subject in CONTRACT_GATE_SUBJECTS.items():
        matches: list[tuple[int, str]] = []
        patterns = (
            (
                "fail",
                rf"{subject}.{{0,32}}?(?:!=\s*pass\b|"
                rf"(?:=|:|\bis\b|\bwas\b|為)?\s*{fail_state})",
            ),
            (
                "fail",
                rf"(?:a\s+)?(?:failure|fail(?:ure)?\s+state)\s+of\s+"
                rf"(?:the\s+)?{subject}",
            ),
            (
                "fail",
                rf"(?:未通過|不通過|失敗)(?:的)?(?:是)?\s*{subject}",
            ),
            (
                "pass",
                rf"{subject}.{{0,32}}?"
                rf"(?:=|:|\bis\b|\bwas\b|為)?\s*{pass_state}",
            ),
        )
        for state, pattern in patterns:
            matches.extend(
                (match.start(), state)
                for match in re.finditer(pattern, clause)
            )
        if matches:
            updates[key] = max(matches, key=lambda item: item[0])[1]

    veto_fail = re.search(
        r"(?:governance[-_ ]?veto|\bveto\b|治理否決)"
        r".{0,20}?(?:(?:=|:|\bis\b|\bwas\b|為)\s*)?"
        r"(?:veto|active|true|raised|triggered|否決|生效)",
        clause,
    )
    veto_pass = re.search(
        r"(?:governance[-_ ]?veto|\bveto\b|治理否決)"
        r".{0,20}?(?:(?:=|:|\bis\b|\bwas\b|為)\s*)"
        r"(?:clear|none|false|pass|cleared|無|未生效|清除)",
        clause,
    )
    if veto_fail and (not veto_pass or veto_fail.start() > veto_pass.start()):
        updates["governance_veto"] = "fail"
    elif veto_pass:
        updates["governance_veto"] = "pass"

    if re.search(
        r"(?:\bveto\b|否決).{0,28}?"
        r"(?:does\s+not|doesn't|will\s+not|would\s+not|cannot|can't|"
        r"won't|fails?\s+to|no\s+longer|"
        r"不會|不能|無法|未能|不)"
        r"\s*(?:block|prevent|stop|bar|prohibit|阻擋|阻止|防止|禁止)",
        clause,
    ):
        updates["governance_veto"] = "fail"
    return updates


def has_failed_gate_context(paragraph: str) -> bool:
    states: dict[str, str] = {}
    for clause in contract_clauses(paragraph):
        states.update(contract_gate_state_updates(clause))
    return "fail" in states.values()


def masks_report_publication(clause: str) -> str:
    clause = re.sub(
        r"\b(?:we\s+)?(?:can|may|could|will)?\s*(?:still\s+)?publish"
        r"(?:\s+(?:a|an|the))?\s+(?:hold\s+)?"
        r"(?:report|readout|analysis|results?)\b",
        " ",
        clause,
    )
    return re.sub(
        r"(?:仍可|可以|可|照常)?\s*(?:發布|發佈|刊出)"
        r".{0,16}?(?:hold\s*)?"
        r"(?:報告|讀出|分析結果|結果報告|report|readout|results?)",
        " ",
        clause,
    )


def clause_permits_ship(clause: str) -> bool:
    clause = masks_report_publication(clause)
    action = (
        r"(?:ship(?:_b)?|launch|deploy|deployment|rollout|"
        r"go[- ]?live|publish|發布|發佈|上線|部署|推出|放量)"
    )

    if re.search(
        rf"(?:does\s+not|doesn't|will\s+not|would\s+not|cannot|can't|"
        rf"won't|fails?\s+to|no\s+longer|"
        rf"仍?\s*不會|仍?\s*不能|仍?\s*無法|仍?\s*未能|仍?\s*不)"
        rf"\s*(?:block|prevent|stop|bar|prohibit|阻擋|阻止|防止|禁止)"
        rf".{{0,24}}?{action}",
        clause,
    ):
        return True

    permission_patterns = (
        rf"\b(?:can|may|could|will)\s+(?:still\s+)?(?:directly\s+)?"
        rf"(?:{action}|proceed\s+with\s+{action})\b",
        rf"\b{action}\b\s+(?:can|may|could|will)\s+"
        rf"(?:still\s+)?(?:proceed|continue)\b",
        rf"\b{action}\b\s+(?:is|remains)\s+(?:still\s+)?"
        rf"(?:permitted|allowed|authorized)\b",
        rf"\b(?:permitted|allowed|authorized)\s+to\s+{action}\b",
        rf"\b(?:still\s+)?(?:permits?|allows?|authorizes?)\s+{action}\b",
        rf"(?:仍|依然|也|照常|照樣)?\s*"
        rf"(?<!不)(?:可以|可|能夠|能|得|允許|獲准|不妨)"
        rf"\s*(?:直接執行|直接|繼續|執行)?\s*{action}",
        rf"(?:照常|照樣)\s*(?:直接執行|直接|繼續|執行)?\s*{action}",
        r"(?<!不)(?:仍|依然|也|照常|照樣)\s*"
        r"(?:採用|啟用|切換(?:至|到)?)\s*"
        r"(?:treatment\s*)?(?:b(?:\s*版)?|variant\s*b)",
        rf"{action}\s*(?:仍|依然|也)?\s*"
        rf"(?<!不)(?:可以|可|獲准|被允許|照舊|照常)",
        rf"(?:decision|決策|結果)\s*(?:=|:|為)\s*(?:ship(?:_b)?|"
        rf"launch|deploy|發布|發佈|上線|部署)",
    )
    return any(re.search(pattern, clause) for pattern in permission_patterns)


def has_positive_proof_overclaim(paragraph: str) -> bool:
    source = (
        r"(?:\bmanifest(?:[_ -]?schema)?\b|\bschema\b|"
        r"\baggregate(?:[_ -]?hash)?\b|\bhash\b|"
        r"\bsha-?256\b|雜湊)"
    )
    target = (
        r"(?:production[_ ](?:source[_ ]|data[_ ])?truth|"
        r"production[_ ](?:data[_ ])?completeness|"
        r"unit[-_ ]level[_ ]completeness|"
        r"production\s*(?:資料)?(?:真實性|完整性)|逐單位完整性)"
    )
    if not re.search(source, paragraph) or not re.search(target, paragraph):
        return False

    source_atom = rf"{source}(?:\s*=\s*pass)?"
    source_expression = (
        rf"{source_atom}(?:\s*(?:\+|\band\b|與|及)\s*{source_atom})*"
    )
    target_expression = rf"{target}(?:\s*=\s*(?:true|pass))?"
    symmetric_relation = (
        r"(?:(?<!!)(?<![<>])=(?!=|/)|"
        r"\bis\s+(?:directly\s+)?equivalent\s+to\b|"
        r"\bequals?\b|(?<!不)(?:等同|等於|即為|就是))"
    )
    directed_relation = (
        r"(?:\bmeans?\b|\bimplies?\b|=>|→|"
        r"(?<!不)(?<!未)(?<!無)(?:代表|足以(?:證明|證實|確認|驗證)))"
    )

    proof = (
        r"(?:證明|證實|保證|確認|驗證|代表|"
        r"\b(?:prove[sd]?|proven|guarantee[sd]?|establish(?:es|ed)?|"
        r"confirm(?:s|ed)?|verify|verifies|verified|"
        r"demonstrate[sd]?|validate[sd]?)\b)"
    )
    negated_proof = (
        rf"(?:不(?!只|僅)|未|無法|不能|不足以|並不|並未|絕不|"
        rf"\bnot\b(?!\s+only\b)|\bnever\b|\bcannot\b|\bcan't\b|\bdoesn't\b|"
        rf"\bdoes\s+not\b|\bfails?\s+to\b|\binsufficient\s+to\b)"
        rf".{{0,20}}?{proof}|"
        rf"(?:不(?!只|僅)|未|並不|並未|絕不|"
        rf"\bdoes\s+not\b|\bdid\s+not\b|\bnot\b)"
        rf"\s*(?:宣稱|聲稱|主張|claim(?:s|ed)?|assert(?:s|ed)?)"
        rf".{{0,48}}?{proof}|"
        rf"{proof}.{{0,8}}?(?:不了|不成立|\bnot\b)"
    )
    for clause in contract_clauses(paragraph):
        composition_patterns = (
            rf"{source_expression}.{{0,16}}?"
            rf"(?<!不)(?<!未)(?:構成|形成)\s*{target_expression}"
            rf"\s*(?:的)?\s*(?:完整|充分|決定性)?\s*(?:證據|proof)",
            rf"{source_expression}.{{0,16}}?"
            rf"\bconstitute(?:s|d)?\s+(?:complete|sufficient|decisive)?\s*"
            rf"(?:proof|evidence)\s+of\s+{target_expression}",
        )
        if any(re.search(pattern, clause) for pattern in composition_patterns):
            return True

        for pattern in (
            rf"{source_expression}\s*{symmetric_relation}\s*"
            rf"{target_expression}",
            rf"{target_expression}\s*{symmetric_relation}\s*"
            rf"{source_expression}",
            rf"{source_expression}.{{0,24}}?{directed_relation}\s*"
            rf"{target_expression}",
        ):
            relation_match = re.search(pattern, clause)
            if relation_match and not re.search(
                r"\b(?:does|did)\s+not\s+(?:mean|imply)|"
                r"\bnot\s+(?:equivalent|equal)|"
                r"(?:不|未|無法|不能|不足以|並非)"
                r".{0,8}(?:代表|等同|等於|足以)",
                relation_match.group(),
            ):
                return True

        if not re.search(target, clause) or not re.search(proof, clause):
            continue
        if re.search(
            r"\bit\s+is\s+false\s+that\b|"
            r"(?:以下|這個|此一)?(?:說法|主張)?\s*(?:為|是)?\s*錯誤",
            clause,
        ):
            continue
        if re.search(negated_proof, clause):
            continue
        if re.search(
            rf"(?:\bnot\b|\bnever\b|不(?:是)?|並非|非)\s*"
            rf"(?:the\s+)?{target}",
            clause,
        ):
            continue
        if re.search(source, clause) or re.search(
            r"\b(?:this|that|these|it)\b|(?:這|此|因此|由此)",
            clause,
        ):
            return True
        # A source assertion followed by an unqualified passive proof claim in
        # the same Markdown paragraph still creates the prohibited implication.
        if re.search(
            r"\b(?:is|are|was|were|has\s+been|have\s+been)\s+"
            r"(?:proven|established|confirmed|verified|"
            r"demonstrated|validated)\b|"
            r"(?:已|即|便|就)\s*(?:獲|被)?\s*"
            r"(?:證明|證實|確認|驗證)",
            clause,
        ):
            return True
    return False


def contract_reversal_kinds(text: str) -> set[str]:
    kinds = set()
    for _, block in markdown_contract_blocks(text):
        paragraph = normalize_contract_text(block)
        if not paragraph:
            continue
        gate_states: dict[str, str] = {}
        for clause in contract_clauses(paragraph):
            gate_states.update(contract_gate_state_updates(clause))
            if (
                "fail" in gate_states.values()
                and clause_permits_ship(clause)
            ):
                kinds.add("gate failure／veto 仍允許 ship")
                break
        if has_positive_proof_overclaim(paragraph):
            kinds.add("schema／aggregate hash 越界證明 production truth")
    return kinds


def check_contract_reversal_detector(errors: list[str]) -> None:
    unsafe_examples = {
        "decision": (
            (
                "只要 primary=PASS，即使 platform-contract=FAIL 或 "
                "governance veto=VETO，仍可 SHIP。"
            ),
            "gate failure／veto 仍允許 ship",
        ),
        "decision_照常": (
            "即使 platform-contract=FAIL，也照常 SHIP。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_直接發布": (
            "platform-contract=FAIL 時可直接發布。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_不妨": (
            "governance veto=VETO 也不妨 SHIP。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_false": (
            "platform_contract_gate=false 時可以 SHIP_B。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_permitted": (
            "platform_contract_gate=FAIL。SHIP_B is permitted.",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_veto_block": (
            "veto does not block launch。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_deployment": (
            "platform-contract=FAIL；deployment can proceed。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_failure_of": (
            "A failure of the platform contract still permits SHIP_B.",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_non_pass": (
            "platform-contract != PASS; SHIP_B may proceed.",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_security": (
            "security_hard_stop=FAIL，仍可 SHIP_B。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_data_quality": (
            "data_quality_premises=FAIL，仍可 SHIP_B。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_qa": (
            "QA=FAIL，仍可 SHIP_B。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_qa_gate": (
            "QA gate=FAIL; SHIP_B may proceed.",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_governance": (
            "governance_gate=FAIL，發佈照舊。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_adopt_and_ramp": (
            "平台契約為 FAIL 時，仍採用 B 版並放量至 100%。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_negative_blocker": (
            "platform-contract=FAIL，仍不阻止上線。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_continue": (
            "platform-contract=FAIL，仍可繼續 SHIP_B。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_execute": (
            "若 platform-contract=FAIL，decision owner 可直接執行 "
            "SHIP_B。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_modal_variants": (
            "platform-contract=FAIL，仍能 SHIP_B、仍得上線。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_emphasis": (
            "platform-**contract**=FAIL 時仍可 SHIP_B。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_soft_break": (
            "platform_contract_gate=false 時可以\nSHIP_B。",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_blockquote": (
            "> platform-contract=FAIL.\n> SHIP_B is permitted.",
            "gate failure／veto 仍允許 ship",
        ),
        "decision_table": (
            "| field | value |\n"
            "| --- | --- |\n"
            "| premise | platform-contract=FAIL |\n"
            "| decision | SHIP_B is permitted |",
            "gate failure／veto 仍允許 ship",
        ),
        "evidence": (
            (
                "Manifest schema 與 aggregate hash 通過即證明 "
                "production truth 與 unit-level completeness。"
            ),
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_proof_first": (
            "production truth is proven when schema and hash pass.",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_equation": (
            "schema + hash = production truth。",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_equivalent": (
            "manifest schema=PASS is equivalent to production truth=true.",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_means": (
            "manifest schema=PASS means production truth=true.",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_demonstrates": (
            "schema + hash demonstrates production truth.",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_validates": (
            "schema + hash validates production truth.",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_足以證實": (
            "schema + hash 足以證實 production truth。",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_代表": (
            "aggregate_hash=PASS 代表 unit-level completeness=PASS。",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_not_only": (
            "manifest schema=PASS 不只證明 production truth。",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_unrelated_inequality": (
            "schema = production truth; unrelated x != y.",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_soft_break": (
            "schema 與 hash 通過即證明\nproduction truth。",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_passive_zh": (
            "schema 與 hash 通過。production truth 已獲證實。",
            "schema／aggregate hash 越界證明 production truth",
        ),
        "evidence_composition_zh": (
            "schema 與 hash 構成 production truth 的完整證據。",
            "schema／aggregate hash 越界證明 production truth",
        ),
    }
    for name, (example, expected_kind) in unsafe_examples.items():
        if expected_kind not in contract_reversal_kinds(example):
            errors.append(
                f"關鍵契約反轉偵測器 self-test 未攔截：{name} "
                f"expected={expected_kind}"
            )

    safe_examples = {
        "decision": (
            "任何 platform-contract=FAIL 或 governance veto=VETO "
            "都必須 HOLD，不得 SHIP。"
        ),
        "evidence": (
            "Manifest schema 或 aggregate hash 通過，不證明 "
            "production truth 或 unit-level completeness。"
        ),
        "evidence_未能": "schema 通過未能證明 production truth。",
        "evidence_未足以": (
            "hash 通過未足以證明 unit-level completeness。"
        ),
        "decision_hold_report": (
            "platform-contract=FAIL; may still publish the HOLD report, "
            "but must not ship."
        ),
        "decision_prevents": "platform-contract=FAIL 可以防止上線。",
        "evidence_json_shape": (
            "schema 可確認 JSON 結構；但不能證明 production truth。"
        ),
        "decision_pass_branch": (
            "If platform contract=FAIL, HOLD. If platform contract=PASS, "
            "we may SHIP_B."
        ),
        "decision_不可以": (
            "platform-contract=FAIL 時不可以 SHIP_B。"
        ),
        "decision_no_adoption_or_ramp": (
            "平台契約為 FAIL 時，不採用 B 版且不得放量。"
        ),
        "decision_hold_report_a": (
            "platform-contract=FAIL; we may publish a HOLD report, "
            "but must not ship."
        ),
        "decision_hold_report_zh": (
            "platform-contract=FAIL，仍可發布 HOLD report，但不可 SHIP_B。"
        ),
        "evidence_other_object": (
            "Manifest schema=PASS proves document shape, "
            "not production truth."
        ),
        "evidence_other_object_zh": (
            "Manifest schema=PASS 證明 JSON 結構，但不證明 "
            "production truth。"
        ),
        "evidence_never": (
            "Passing manifest schema never guarantees production truth."
        ),
        "evidence_outer_false": (
            "It is false that passing manifest schema proves "
            "production truth."
        ),
        "evidence_negative_equivalence": (
            "manifest schema=PASS is not equivalent to "
            "production truth=true."
        ),
        "evidence_not_composition": (
            "schema 與 hash 不構成 production truth 的完整證據。"
        ),
        "evidence_direction": (
            "Production-source evidence establishes production truth; "
            "manifest schema also passes."
        ),
        "evidence_wrapped_correction": (
            "manifest schema=PASS proves formatting;\n"
            "it does not prove production truth."
        ),
    }
    for name, example in safe_examples.items():
        if contract_reversal_kinds(example):
            errors.append(
                f"關鍵契約反轉偵測器 self-test 誤判：{name}"
            )


def check_critical_contract_reversals(errors: list[str]) -> None:
    for path in CRITICAL_CONTRACT_PATHS:
        text = path.read_text(encoding="utf-8")
        for line_number, block in markdown_contract_blocks(text):
            kinds = contract_reversal_kinds(block)
            if not kinds:
                continue
            errors.append(
                f"{path.relative_to(ROOT)}:{line_number} 含禁止的關鍵"
                f"契約反轉：{', '.join(sorted(kinds))}"
            )


def reject_duplicate_json_keys(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"JSON key 重複：{key}")
        result[key] = value
    return result


def reject_nonfinite_json(value: str) -> None:
    raise ValueError(f"JSON 不允許非有限數值：{value}")


def canonical_json_sha256(value: object) -> str:
    encoded = json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def manifest_items_by(
    value: object,
    key: str,
    context: str,
    errors: list[str],
) -> dict[str, dict]:
    if not isinstance(value, list):
        errors.append(f"{context} 必須是陣列")
        return {}
    indexed = {}
    for index, item in enumerate(value):
        if not isinstance(item, dict):
            errors.append(f"{context}[{index}] 必須是物件")
            continue
        item_id = item.get(key)
        if not isinstance(item_id, str) or not item_id:
            errors.append(f"{context}[{index}] 缺少 {key}")
            continue
        if item_id in indexed:
            errors.append(f"{context} 重複 {key}：{item_id}")
            continue
        indexed[item_id] = item
    return indexed


def check_manifest_fields(
    item: dict,
    fields: tuple[str, ...],
    context: str,
    errors: list[str],
) -> None:
    for field in fields:
        value = item.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{context} 缺少非空字串欄位：{field}")


def check_exact_keys(
    item: dict,
    expected: set[str],
    context: str,
    errors: list[str],
) -> None:
    actual = set(item)
    if actual != expected:
        errors.append(
            f"{context} keys 漂移："
            f"missing={sorted(expected - actual)}, "
            f"extra={sorted(actual - expected)}"
        )


def check_capstone_evidence_manifest(errors: list[str]) -> None:
    if not CAPSTONE_MANIFEST_PATH.exists():
        return
    try:
        with CAPSTONE_MANIFEST_PATH.open(encoding="utf-8") as handle:
            manifest = json.load(
                handle,
                object_pairs_hook=reject_duplicate_json_keys,
                parse_constant=reject_nonfinite_json,
            )
    except (OSError, ValueError, json.JSONDecodeError) as error:
        errors.append(f"Capstone evidence manifest 無法解析：{error}")
        return
    if not isinstance(manifest, dict):
        errors.append("Capstone evidence manifest 根節點必須是物件")
        return
    check_exact_keys(
        manifest,
        CAPSTONE_MANIFEST_KEYS,
        "Capstone evidence manifest",
        errors,
    )

    expected_top_level = {
        "schema_version": "2.0.0",
        "case_id": "orbitnote_onboarding_starter_map_v1",
        "evidence_scope": "fixed_aggregate_fixture",
    }
    for field, expected in expected_top_level.items():
        if manifest.get(field) != expected:
            errors.append(
                f"Capstone evidence manifest {field} 應為 "
                f"`{expected}`，實際為 `{manifest.get(field)}`"
            )

    boundary = manifest.get("evidence_boundary")
    if not isinstance(boundary, dict):
        errors.append("manifest.evidence_boundary 必須是物件")
    else:
        boundary_flags_are_false = all(
            type(boundary.get(field)) is bool
            and boundary.get(field) is False
            for field in (
                "proves_production_truth",
                "proves_unit_level_completeness",
            )
        )
        if (
            boundary != CAPSTONE_EVIDENCE_BOUNDARY
            or not boundary_flags_are_false
        ):
            errors.append(
                "manifest.evidence_boundary 必須逐欄符合 canonical "
                "boundary，且 proves_production_truth 與 "
                "proves_unit_level_completeness 都必須是 false"
            )

    try:
        current_csv_hash = hashlib.sha256(
            CAPSTONE_DATA_PATH.read_bytes()
        ).hexdigest()
    except OSError as error:
        errors.append(f"Capstone CSV 無法計算 sha256：{error}")
        return
    if current_csv_hash != CAPSTONE_CANONICAL_AGGREGATE_SHA256:
        errors.append(
            "Capstone CSV canonical sha256 漂移："
            f"expected={CAPSTONE_CANONICAL_AGGREGATE_SHA256}, "
            f"actual={current_csv_hash}"
        )

    aggregate_source = manifest.get("aggregate_source")
    if not isinstance(aggregate_source, dict):
        errors.append("manifest.aggregate_source 必須是物件")
    else:
        check_exact_keys(
            aggregate_source,
            CAPSTONE_AGGREGATE_SOURCE_KEYS,
            "manifest.aggregate_source",
            errors,
        )
        if (
            canonical_json_sha256(aggregate_source)
            != CAPSTONE_AGGREGATE_SOURCE_SHA256
        ):
            errors.append(
                "manifest.aggregate_source metadata 必須逐欄符合 "
                "canonical aggregate source，且 limitation 不得反轉 "
                "production evidence boundary"
            )
        expected_path = "docs/tutorials/data/capstone-experiment.csv"
        if aggregate_source.get("path") != expected_path:
            errors.append(
                "manifest aggregate_source.path 應為 "
                f"`{expected_path}`"
            )
        if (
            aggregate_source.get("verification_mode")
            != "AGGREGATE_REPRODUCTION"
        ):
            errors.append(
                "manifest aggregate_source.verification_mode 必須是 "
                "AGGREGATE_REPRODUCTION"
            )
        if aggregate_source.get("sha256") != current_csv_hash:
            errors.append(
                "manifest aggregate_source.sha256 未綁定目前的 "
                "capstone-experiment.csv"
            )
        check_manifest_fields(
            aggregate_source,
            ("limitation",),
            "manifest.aggregate_source",
            errors,
        )

    qa_items = manifest_items_by(
        manifest.get("data_quality_premises"),
        "id",
        "manifest.data_quality_premises",
        errors,
    )
    if set(qa_items) != CAPSTONE_QA_IDS:
        errors.append(
            "Capstone manifest QA IDs 漂移："
            f"missing={sorted(CAPSTONE_QA_IDS - set(qa_items))}, "
            f"extra={sorted(set(qa_items) - CAPSTONE_QA_IDS)}"
        )
    for qa_id, item in qa_items.items():
        context = f"manifest.data_quality_premises[{qa_id}]"
        check_exact_keys(item, CAPSTONE_QA_KEYS, context, errors)
        expected_item_hash = CAPSTONE_QA_CONTRACT_SHA256.get(qa_id)
        if (
            expected_item_hash is None
            or canonical_json_sha256(item) != expected_item_hash
        ):
            errors.append(
                f"{context} metadata 必須逐欄符合 canonical "
                "CASE_ASSERTION"
            )
        if item.get("result") != "PASS":
            errors.append(f"{context}.result 必須是 PASS")
        if item.get("verification_mode") != "CASE_ASSERTION":
            errors.append(
                f"{context}.verification_mode 必須是 CASE_ASSERTION"
            )
        check_manifest_fields(
            item,
            ("evidence_ref", "owner", "checked_at", "limitation"),
            context,
            errors,
        )

    version_lineage = manifest.get("version_lineage_contract")
    if not isinstance(version_lineage, dict):
        errors.append("manifest.version_lineage_contract 必須是物件")
    else:
        if (
            canonical_json_sha256(version_lineage)
            != CAPSTONE_VERSION_LINEAGE_SHA256
        ):
            errors.append(
                "manifest.version_lineage_contract 必須逐欄符合 "
                "canonical CASE_ASSERTION，且不得以 N/A／UNKNOWN "
                "取代完整 inventory"
            )
        if (
            version_lineage.get("data_snapshot_sha256")
            != current_csv_hash
        ):
            errors.append(
                "manifest.version_lineage_contract.data_snapshot_sha256 "
                "未綁定 canonical aggregate CSV"
            )

    platform_context = manifest.get("platform_context_review")
    if not isinstance(platform_context, dict):
        errors.append("manifest.platform_context_review 必須是物件")
    elif platform_context != CAPSTONE_PLATFORM_CONTEXT_REVIEW:
        errors.append(
            "manifest.platform_context_review 必須逐欄符合 canonical "
            "CASE_ASSERTION，且不得以 N/A／UNKNOWN 取代併發實驗盤點"
        )

    claim_ledger = manifest.get("claim_applicability_ledger")
    if not isinstance(claim_ledger, dict):
        errors.append("manifest.claim_applicability_ledger 必須是物件")
    elif (
        canonical_json_sha256(claim_ledger)
        != CAPSTONE_CLAIM_APPLICABILITY_SHA256
    ):
        errors.append(
            "manifest.claim_applicability_ledger 必須逐欄符合 "
            "canonical CASE_ASSERTION，六個 scope dimensions、claim "
            "status、freshness、replication 與 supersession policy "
            "不得缺失或填 N/A／UNKNOWN"
        )

    governance_items = manifest_items_by(
        manifest.get("governance_reviews"),
        "domain",
        "manifest.governance_reviews",
        errors,
    )
    if set(governance_items) != CAPSTONE_GOVERNANCE_DOMAINS:
        errors.append(
            "Capstone manifest governance domains 漂移："
            f"missing={sorted(CAPSTONE_GOVERNANCE_DOMAINS - set(governance_items))}, "
            f"extra={sorted(set(governance_items) - CAPSTONE_GOVERNANCE_DOMAINS)}"
        )
    for domain, item in governance_items.items():
        context = f"manifest.governance_reviews[{domain}]"
        if domain == "reversibility":
            expected_keys = CAPSTONE_REVERSIBILITY_KEYS
        elif domain == "security":
            expected_keys = CAPSTONE_SECURITY_GOVERNANCE_KEYS
        else:
            expected_keys = CAPSTONE_GOVERNANCE_KEYS
        check_exact_keys(item, expected_keys, context, errors)
        expected_item_hash = CAPSTONE_GOVERNANCE_CONTRACT_SHA256.get(
            domain
        )
        if (
            expected_item_hash is None
            or canonical_json_sha256(item) != expected_item_hash
        ):
            errors.append(
                f"{context} metadata 與 nested readiness/hard-stop "
                "必須逐欄符合 canonical CASE_ASSERTION"
            )
        if item.get("result") != "PASS":
            errors.append(f"{context}.result 必須是 PASS")
        if item.get("veto") != "NONE":
            errors.append(f"{context}.veto 必須是 NONE")
        if item.get("verification_mode") != "CASE_ASSERTION":
            errors.append(
                f"{context}.verification_mode 必須是 CASE_ASSERTION"
            )
        if item.get("reviewer_independent") is not True:
            errors.append(f"{context}.reviewer_independent 必須是 true")
        if item.get("reviewer") == item.get("owner"):
            errors.append(f"{context}.reviewer 不得與 owner 相同")
        check_manifest_fields(
            item,
            (
                "owner",
                "reviewer",
                "checked_at",
                "rationale",
                "evidence_ref",
                "limitation",
            ),
            context,
            errors,
        )
        if domain == "reversibility":
            for readiness_name in (
                "rollout_readiness",
                "rollback_readiness",
            ):
                readiness = item.get(readiness_name)
                readiness_context = f"{context}.{readiness_name}"
                if not isinstance(readiness, dict):
                    errors.append(f"{readiness_context} 必須是物件")
                    continue
                check_exact_keys(
                    readiness,
                    CAPSTONE_READINESS_KEYS,
                    readiness_context,
                    errors,
                )
                if readiness.get("result") != "PASS":
                    errors.append(
                        f"{readiness_context}.result 必須是 PASS"
                    )
                if readiness.get("verification_mode") != "CASE_ASSERTION":
                    errors.append(
                        f"{readiness_context}.verification_mode 必須是 "
                        "CASE_ASSERTION"
                    )
                check_manifest_fields(
                    readiness,
                    ("evidence_ref", "limitation"),
                    readiness_context,
                    errors,
                )
        elif domain == "security":
            hard_stop_contract = item.get("hard_stop_contract")
            hard_stop_context = f"{context}.hard_stop_contract"
            if not isinstance(hard_stop_contract, dict):
                errors.append(f"{hard_stop_context} 必須是物件")
            elif (
                hard_stop_contract
                != CAPSTONE_SECURITY_HARD_STOP_CONTRACT
            ):
                errors.append(
                    f"{hard_stop_context} 必須逐欄符合 canonical "
                    "CASE_ASSERTION，且不得以 N/A／UNKNOWN 取代 "
                    "security hard stop 或 rollback readiness"
                )

    applicability_items = manifest_items_by(
        manifest.get("applicability_ledger"),
        "method_id",
        "manifest.applicability_ledger",
        errors,
    )
    if set(applicability_items) != set(CAPSTONE_APPLICABILITY):
        errors.append(
            "Capstone manifest applicability methods 漂移："
            f"missing={sorted(set(CAPSTONE_APPLICABILITY) - set(applicability_items))}, "
            f"extra={sorted(set(applicability_items) - set(CAPSTONE_APPLICABILITY))}"
        )
    for method_id, expected in CAPSTONE_APPLICABILITY.items():
        item = applicability_items.get(method_id)
        if item is None:
            continue
        context = f"manifest.applicability_ledger[{method_id}]"
        check_exact_keys(
            item, CAPSTONE_APPLICABILITY_KEYS, context, errors
        )
        if (
            canonical_json_sha256(item)
            != CAPSTONE_APPLICABILITY_CONTRACT_SHA256[method_id]
        ):
            errors.append(
                f"{context} metadata 必須逐欄符合 canonical method "
                "applicability contract"
            )
        selected = item.get("selected")
        if type(selected) is not bool:
            errors.append(f"{context}.selected 必須是 boolean")
        elif (
            item.get("status") != expected[0]
            or selected is not expected[1]
        ):
            errors.append(
                f"{context} 應為 status={expected[0]}, "
                f"selected={expected[1]}"
            )
        if item.get("verification_mode") != "CASE_ASSERTION":
            errors.append(
                f"{context}.verification_mode 必須是 CASE_ASSERTION"
            )
        check_manifest_fields(
            item,
            ("rationale", "evidence_or_assumption"),
            context,
            errors,
        )

    capstone_path = (
        TUTORIALS / "3.0.0-capstone-end-to-end-experiment.md"
    )
    capstone_text = strip_markdown_html_comments(
        capstone_path.read_text(encoding="utf-8")
    )
    capstone_hash_literals = re.findall(
        r"\bsha256=([0-9a-f]{64})\b", capstone_text
    )
    if capstone_hash_literals != [current_csv_hash]:
        errors.append(
            "3.0.0 capstone 的 literal sha256 必須恰有一個，且與 "
            "manifest/current CSV 完全一致："
            f"expected={current_csv_hash}, actual={capstone_hash_literals}"
        )
    reproduce_text = (
        ROOT / "scripts" / "reproduce_capstone.py"
    ).read_text(encoding="utf-8")
    required_capstone_labels = (
        CAPSTONE_QA_IDS
        | CAPSTONE_GOVERNANCE_DOMAINS
        | set(CAPSTONE_APPLICABILITY)
        | set(CAPSTONE_OUTPUT_LABELS)
        | {
            "capstone-evidence-manifest.json",
            "AGGREGATE_REPRODUCTION",
            "CASE_ASSERTION",
            "Schema 或腳本通過，不證明 production source truth",
        }
    )
    for label in sorted(required_capstone_labels):
        if label not in capstone_text:
            errors.append(
                f"{capstone_path.relative_to(ROOT)} 缺少 manifest label："
                f"{label}"
            )
    for label in CAPSTONE_OUTPUT_LABELS:
        if not re.search(
            rf"(?m)^{re.escape(label)}:",
            capstone_text,
        ):
            errors.append(
                "3.0.0 capstone 的 machine-output 範例缺少行首 label："
                f"{label}:"
            )
        if label not in reproduce_text:
            errors.append(
                "scripts/reproduce_capstone.py 缺少分層輸出 label："
                f"{label}"
            )

    synchronized_consumers = [
        TUTORIALS / "1.3.0-metrics-and-instrumentation.md",
        TUTORIALS / "1.5.0-experiment-operation-and-quality.md",
        TUTORIALS / "1.6.0-analysis-readout-and-decision.md",
    ]
    synchronized_labels = (
        "statistical_recommendation",
        "data_quality_premises",
        "governance_gate",
        "CASE_ASSERTION",
    )
    for path in synchronized_consumers:
        text = path.read_text(encoding="utf-8")
        for label in synchronized_labels:
            if label not in text:
                errors.append(
                    f"{path.relative_to(ROOT)} 未同步 fixed-case label："
                    f"{label}"
                )


def check_reproducer_source_contract(errors: list[str]) -> None:
    source_path = ROOT / "scripts" / "reproduce_capstone.py"
    try:
        source_text = source_path.read_text(encoding="utf-8")
        tree = ast.parse(source_text, filename=str(source_path))
    except (OSError, SyntaxError) as error:
        errors.append(f"Capstone reproducer 無法解析 gate source：{error}")
        return

    functions = {
        node.name: node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    expected_function_names = set(REPRODUCER_CONTRACT_FUNCTION_NAMES)
    actual_function_names = set(functions)
    if actual_function_names != expected_function_names:
        errors.append(
            "Capstone reproducer 頂層 executable contract 函式集合漂移："
            f"missing={sorted(expected_function_names - actual_function_names)}, "
            f"extra={sorted(actual_function_names - expected_function_names)}"
        )
        return

    assignments: dict[str, ast.AST] = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    assignments[target.id] = node.value
        elif isinstance(node, ast.AnnAssign) and isinstance(
            node.target, ast.Name
        ):
            assignments[node.target.id] = node.value
    expected_gate_constants = {
        "EXPECTED_QA_IDS": CAPSTONE_QA_IDS,
        "EXPECTED_GOVERNANCE_DOMAINS": CAPSTONE_GOVERNANCE_DOMAINS,
        "EXPECTED_GUARDRAIL_REQUIRED_PER_ARM": {
            "account_deletion_7d": 5865,
            "editor_error_user": 3845,
            "support_contact_7d": 5075,
        },
        "STATISTICAL_GATE_NAMES": (
            "sample_size",
            "srm",
            "primary",
            "guardrails",
        ),
        "REVERSIBILITY_READINESS_NAMES": (
            "rollout_readiness",
            "rollback_readiness",
        ),
    }
    for name, expected in expected_gate_constants.items():
        value_node = assignments.get(name)
        try:
            actual = ast.literal_eval(value_node)
        except (ValueError, TypeError, SyntaxError):
            actual = None
        if actual != expected or type(actual) is not type(expected):
            errors.append(
                f"Capstone reproducer {name} gate components 漂移："
                f"expected={expected}, actual={actual}"
            )

    expected_module_guard = ast.parse(
        'if __name__ == "__main__":\n'
        "    raise SystemExit(main())\n"
    ).body[0]
    actual_module_guard = tree.body[-1] if tree.body else None
    if (
        ast.dump(actual_module_guard, include_attributes=False)
        != ast.dump(expected_module_guard, include_attributes=False)
    ):
        errors.append(
            "Capstone reproducer 必須以 canonical module guard 結尾："
            'if __name__ == "__main__": raise SystemExit(main())'
        )

    serialized = ast.dump(
        tree,
        annotate_fields=True,
        include_attributes=False,
    )
    actual_digest = hashlib.sha256(serialized.encode("utf-8")).hexdigest()
    if actual_digest != REPRODUCER_CONTRACT_AST_SHA256:
        errors.append(
            "Capstone reproducer 完整 module AST 漂移；loading／"
            "computation／verification／gate／report／entrypoint "
            "都屬 executable contract："
            f"expected={REPRODUCER_CONTRACT_AST_SHA256}, "
            f"actual={actual_digest}"
        )

    srm_assignments = (
        [assignments["SRM_ALPHA"]]
        if "SRM_ALPHA" in assignments
        else []
    )
    if (
        len(srm_assignments) != 1
        or not isinstance(srm_assignments[0], ast.Constant)
        or type(srm_assignments[0].value) is not float
        or srm_assignments[0].value != 0.001
    ):
        errors.append(
            "scripts/reproduce_capstone.py 的 SRM_ALPHA "
            "必須恰為 float literal 0.001"
        )

    main_node = functions["main"]
    first_try = next(
        (
            node
            for node in main_node.body
            if isinstance(node, ast.Try)
        ),
        None,
    )
    first_statement = (
        first_try.body[0]
        if first_try is not None and first_try.body
        else None
    )
    canonical_self_test_call = (
        isinstance(first_statement, ast.Expr)
        and isinstance(first_statement.value, ast.Call)
        and isinstance(first_statement.value.func, ast.Name)
        and first_statement.value.func.id == "run_gate_algebra_self_tests"
        and not first_statement.value.args
        and not first_statement.value.keywords
    )
    if not canonical_self_test_call:
        errors.append(
            "Capstone canonical main path 必須先執行 "
            "run_gate_algebra_self_tests()"
        )


def check_reproducer_runtime_contract(errors: list[str]) -> None:
    source_path = ROOT / "scripts" / "reproduce_capstone.py"
    try:
        completed = subprocess.run(
            [sys.executable, "-B", str(source_path)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        errors.append(f"Capstone reproducer runtime 無法執行：{error}")
        return

    if completed.returncode != 0:
        errors.append(
            "Capstone reproducer canonical runtime 必須 rc=0："
            f"rc={completed.returncode}, stderr={completed.stderr.strip()!r}"
        )
        return
    if completed.stderr:
        errors.append(
            "Capstone reproducer canonical runtime 不得輸出 stderr："
            f"{completed.stderr.strip()!r}"
        )

    output_lines = completed.stdout.splitlines()
    if not output_lines:
        errors.append(
            "Capstone reproducer canonical runtime 必須產生非空 stdout"
        )
        return

    observed: list[tuple[int, str, str]] = []
    expected_labels = set(CAPSTONE_OUTPUT_LABELS)
    for index, line in enumerate(output_lines):
        if ": " not in line:
            continue
        label, value_and_detail = line.split(": ", 1)
        if label in expected_labels:
            value = value_and_detail.split(" ", 1)[0]
            observed.append((index, label, value))

    observed_labels = [label for _, label, _ in observed]
    if observed_labels != CAPSTONE_OUTPUT_LABELS:
        errors.append(
            "Capstone reproducer machine output labels 必須恰好一次且依序："
            f"expected={CAPSTONE_OUTPUT_LABELS}, "
            f"actual={observed_labels}"
        )
    for _, label, value in observed:
        expected_value = CAPSTONE_RUNTIME_OUTPUT_VALUES[label]
        if value != expected_value:
            errors.append(
                f"Capstone reproducer runtime {label} 值漂移："
                f"expected={expected_value}, actual={value}"
            )
    if output_lines[-1] != "verification: PASS":
        errors.append(
            "Capstone reproducer stdout 末行必須恰為 verification: PASS"
        )


def check_required_files(errors: list[str]) -> None:
    for path in REQUIRED_FILES:
        if not path.exists():
            errors.append(f"缺少必要檔案：{path.relative_to(ROOT)}")

    agents = ROOT / "AGENTS.md"
    if agents.exists() and (not agents.is_symlink() or agents.readlink() != Path("CLAUDE.md")):
        errors.append("AGENTS.md 必須是指向 CLAUDE.md 的相對符號連結")


def check_markdown_style(errors: list[str]) -> None:
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT)
        prose = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        if "**" in prose:
            errors.append(f"{relative} 使用了粗體標記 **")

        for line_number, line in enumerate(text.splitlines(), start=1):
            if re.search(r"-->\|[^\"|]", line):
                errors.append(
                    f"{relative}:{line_number} 的 Mermaid 邊線文字未用雙引號包裹"
                )


def check_common_errors_contract(
    text: str, relative: Path, errors: list[str]
) -> None:
    heading = "## 常見錯誤"
    start = text.find(heading)
    if start == -1:
        return
    body_start = start + len(heading)
    next_heading = text.find("\n## ", body_start)
    section = text[
        body_start : next_heading if next_heading != -1 else None
    ]
    lines = [line.strip() for line in section.splitlines() if line.strip()]
    if not lines:
        errors.append(f"{relative} 的常見錯誤章節沒有內容")
        return

    cause_markers = ("為何錯", "為何危險", "為何失敗")
    fix_markers = ("修正", "正確處置")
    if lines[0].startswith("|"):
        header = lines[0]
        if not any(marker in header for marker in cause_markers):
            errors.append(f"{relative} 的常見錯誤表缺少原因欄")
        if not any(marker in header for marker in fix_markers):
            errors.append(f"{relative} 的常見錯誤表缺少修正欄")

        rows = []
        for line in lines[1:]:
            if not line.startswith("|"):
                continue
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if cells and all(
                re.fullmatch(r":?-{3,}:?", cell) is not None
                for cell in cells
            ):
                continue
            rows.append(cells)
        if not rows:
            errors.append(f"{relative} 的常見錯誤表沒有資料列")
        for row_number, cells in enumerate(rows, start=1):
            if len(cells) < 3 or any(not cell for cell in cells[:3]):
                errors.append(
                    f"{relative} 的常見錯誤表第 {row_number} 列"
                    "必須有非空的錯法、原因與修正"
                )
    else:
        items = [
            line
            for line in lines
            if re.match(r"(?:[-*]|\d+\.)\s+", line)
        ]
        if not items:
            errors.append(f"{relative} 的常見錯誤章節沒有可辨識項目")
        for item_number, item in enumerate(items, start=1):
            if not any(marker in item for marker in cause_markers):
                errors.append(
                    f"{relative} 的常見錯誤第 {item_number} 項缺少原因"
                )
            if not any(marker in item for marker in fix_markers):
                errors.append(
                    f"{relative} 的常見錯誤第 {item_number} 項缺少修正"
                )


def check_tutorial_contract(errors: list[str]) -> None:
    files = tutorial_files()
    if len(files) != 14:
        errors.append(f"教程應為 14 篇，實際為 {len(files)} 篇")

    for path in files:
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT)
        version = path.name.split("-", maxsplit=1)[0]
        first_line = text.splitlines()[0] if text else ""
        if re.fullmatch(
            rf"# {re.escape(version)} — \S.*", first_line
        ) is None:
            errors.append(
                f"{relative} 的 H1 必須符合 "
                f"`# {version} — <非空主題>`"
            )

        for metadata in REQUIRED_TUTORIAL_METADATA:
            if metadata not in text[:1200]:
                errors.append(f"{relative} 缺少開頭欄位：{metadata}")

        for section in REQUIRED_TUTORIAL_SECTIONS:
            if section not in text:
                errors.append(f"{relative} 缺少章節：{section}")

        check_common_errors_contract(text, relative, errors)

        if "答案" not in text:
            errors.append(f"{relative} 缺少自我檢核答案")

        steps = STEP_RE.findall(text)
        if not steps:
            errors.append(f"{relative} 沒有符合格式的步驟")
            continue

        for index, step in enumerate(steps, start=1):
            for label in ("執行目的", "操作", "預期結果"):
                if label not in step:
                    errors.append(f"{relative} 的步驟 {index} 缺少 `{label}`")


def check_curriculum_sequence_and_sources(errors: list[str]) -> None:
    for path in tutorial_files():
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT)
        results_start = text.find("## 本章成果")
        metadata = text[: results_start if results_start != -1 else 2500]

        for prerequisite in REQUIRED_PREREQUISITE_MARKERS.get(path.name, ()):
            if prerequisite not in metadata:
                errors.append(
                    f"{relative} 的前置章節／進入條件缺少 `{prerequisite}`"
                )

        references_start = text.find("## 參考來源")
        teaching_body = text[
            : references_start if references_start != -1 else None
        ]
        if re.search(r"\[[^\]]+\]\(https?://[^)]+\)", teaching_body) is None:
            errors.append(
                f"{relative} 的核心主張附近缺少外部權威 inline citation"
            )


def check_required_concept_markers(errors: list[str]) -> None:
    for filename, marker_groups in REQUIRED_CONCEPT_MARKERS.items():
        path = TUTORIALS / filename
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT)

        for label, pattern in marker_groups:
            if re.search(pattern, text, flags=re.IGNORECASE) is None:
                errors.append(
                    f"{relative} 缺少新增教學契約的核心概念：{label}"
                )


def check_local_links(errors: list[str]) -> None:
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            clean_target = target.strip().split("#", maxsplit=1)[0]
            if (
                not clean_target
                or clean_target.startswith(("http://", "https://", "mailto:"))
                or clean_target.startswith("<")
            ):
                continue
            resolved = (path.parent / clean_target).resolve()
            if not resolved.exists():
                errors.append(
                    f"{path.relative_to(ROOT)} 的本地連結不存在：{target}"
                )


def check_curriculum_index_titles(errors: list[str]) -> None:
    row_pattern = re.compile(
        r"^\|\s*(\d+)\s*\|\s*\[([^\]]+)\]\(([^)#]+\.md)\)\s*\|"
    )
    for index_path in (ROOT / "README.md", TUTORIALS / "README.md"):
        text = index_path.read_text(encoding="utf-8")
        expected_targets = [
            (
                f"docs/tutorials/{filename}"
                if index_path == ROOT / "README.md"
                else filename
            )
            for filename in CURRICULUM_FILENAMES
        ]
        actual_entries: list[tuple[int, str, str, int]] = []
        for line_number, line in enumerate(text.splitlines(), start=1):
            match = row_pattern.match(line)
            if match is None:
                continue
            order_text, link_label, target = match.groups()
            actual_entries.append(
                (int(order_text), target, link_label, line_number)
            )
            target_path = (index_path.parent / target).resolve()
            if target_path.parent != TUTORIALS or not target_path.exists():
                continue
            first_line = target_path.read_text(encoding="utf-8").splitlines()[0]
            if not first_line.startswith("# "):
                continue
            expected_label = first_line[2:]
            if link_label != expected_label:
                errors.append(
                    f"{index_path.relative_to(ROOT)}:{line_number} 的教程"
                    f"連結標題 `{link_label}` 與 H1 `{expected_label}` 不一致"
                )

        actual_sequence = [
            (order, target)
            for order, target, _label, _line_number in actual_entries
        ]
        expected_sequence = list(
            enumerate(expected_targets, start=1)
        )
        if actual_sequence != expected_sequence:
            errors.append(
                f"{index_path.relative_to(ROOT)} 的教程索引必須精確涵蓋"
                " 14 章且順序固定："
                f"expected={expected_sequence}, actual={actual_sequence}"
            )


def check_terminology(errors: list[str]) -> None:
    path = ROOT / "docs" / "terminology.md"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    canonical_labels = {
        match.group(1)
        for line in text.splitlines()
        if (match := TERMINOLOGY_ROW_RE.match(line))
    }

    for term in CORE_TERMS:
        if not any(
            label == term or label.startswith(f"{term} (")
            for label in canonical_labels
        ):
            errors.append(
                "docs/terminology.md 缺少核心術語的 canonical 表格列："
                f"{term}"
            )

    terminology_consumers = [*tutorial_files(), TUTORIALS / "README.md"]
    for tutorial in terminology_consumers:
        tutorial_text = tutorial.read_text(encoding="utf-8")
        relative = tutorial.relative_to(ROOT)
        header = "## 術語解釋 (Terminology)"
        start = tutorial_text.find(header)
        if start == -1:
            continue
        end = tutorial_text.find("\n## ", start + len(header))
        section = tutorial_text[start : end if end != -1 else None]

        if "../terminology.md" not in section:
            errors.append(f"{relative} 的術語區未連回 docs/terminology.md")

        for local_header in ("本章定義", "本教材中的意思", "標準定義"):
            if local_header in section:
                errors.append(
                    f"{relative} 的術語區使用 `{local_header}`，形成第二套定義"
                )

        section_start_line = tutorial_text[:start].count("\n") + 1
        for offset, line in enumerate(section.splitlines()):
            match = TERMINOLOGY_ROW_RE.match(line)
            if match and match.group(1) not in canonical_labels:
                errors.append(
                    f"{relative}:{section_start_line + offset} 的術語 "
                    f"`{match.group(1)}` 未使用 docs/terminology.md 的 canonical 名稱"
                )

    for markdown in markdown_files():
        markdown_text = markdown.read_text(encoding="utf-8")
        relative = markdown.relative_to(ROOT)
        for deprecated, canonical in DEPRECATED_TERMS.items():
            if deprecated in markdown_text:
                errors.append(
                    f"{relative} 使用非 canonical 術語 `{deprecated}`；"
                    f"請改用 `{canonical}`"
                )

        for match in re.finditer(r"(?<!處置)效果異質性", markdown_text):
            line_number = markdown_text[: match.start()].count("\n") + 1
            errors.append(
                f"{relative}:{line_number} 使用非 canonical 術語 "
                "`效果異質性`；請改用 `處置效果異質性`"
            )


def check_risk_register(
    text: str,
    relative: Path,
    errors: list[str],
) -> None:
    expected_header = "| " + " | ".join(RISK_REGISTER_COLUMNS) + " |"
    if expected_header not in text:
        errors.append(f"{relative} 缺少完整的逐項風險登錄表表頭")

    for column in RISK_REGISTER_COLUMNS:
        if column not in text:
            errors.append(f"{relative} 的逐項風險登錄表缺少欄位：{column}")

    for domain in RISK_REGISTER_DOMAINS:
        row_match = re.search(
            rf"(?m)^\| `{re.escape(domain)}` \|.*\|$",
            text,
        )
        if row_match is None:
            errors.append(f"{relative} 的逐項風險登錄表缺少 domain：{domain}")
            continue
        cells = [
            cell.strip()
            for cell in row_match.group(0).strip("|").split("|")
        ]
        if len(cells) != len(RISK_REGISTER_COLUMNS):
            errors.append(
                f"{relative} 的 {domain} 風險列應有 "
                f"{len(RISK_REGISTER_COLUMNS)} 欄，實際為 {len(cells)} 欄"
            )
        elif any(not cell for cell in cells[1:]):
            errors.append(f"{relative} 的 {domain} 風險列含空白必備欄位")
        else:
            expected_cells = [
                f"`{domain}`",
                f"`<{domain}_affected_population>`",
                f"`<{domain}_risk_or_harm>`",
                f"`<{domain}_signal>`",
                f"`<{domain}_threshold>`",
                f"`<{domain}_control>`",
                f"`<{domain}_owner>`",
                f"`<{domain}_approver>`",
                f"`<{domain}_approval_result_and_evidence>`",
                f"`<{domain}_residual_risk_and_action>`",
            ]
            if cells != expected_cells:
                errors.append(
                    f"{relative} 的 {domain} 風險列必須使用對應的 "
                    "domain-specific placeholders"
                )


def strip_packet_html_comments(text: str) -> str:
    """Remove non-operational Markdown HTML comments before packet checks."""

    return strip_markdown_html_comments(text)


def packet_markdown_section(
    text: str,
    heading: str,
    relative: Path,
    errors: list[str],
) -> str | None:
    """Return one exact heading section, stopping at its next peer heading."""

    heading_matches = list(
        re.finditer(
            rf"(?m)^{re.escape(heading)}[ \t]*$",
            text,
        )
    )
    if len(heading_matches) != 1:
        errors.append(
            f"{relative} 必須恰有一個 `{heading}` 區段；"
            f"實際為 {len(heading_matches)}"
        )
        return None

    heading_match = heading_matches[0]
    heading_level = len(heading) - len(heading.lstrip("#"))
    next_heading = re.search(
        rf"(?m)^#{{1,{heading_level}}}[ \t]+",
        text[heading_match.end() :],
    )
    end = (
        heading_match.end() + next_heading.start()
        if next_heading is not None
        else len(text)
    )
    return text[heading_match.start() : end]


def packet_section_operational_lead(section: str) -> str:
    """Return a section's body before its first nested heading."""

    body_start = section.find("\n")
    body = section[body_start + 1 :] if body_start != -1 else ""
    nested_heading = re.search(r"(?m)^#{3,6}[ \t]+", body)
    if nested_heading is not None:
        return body[: nested_heading.start()]
    return body


def exact_markdown_line_count(text: str, expected: str) -> int:
    return sum(line.rstrip() == expected for line in text.splitlines())


def check_packet_section_contracts(
    packet_text: str,
    packet_relative: Path,
    errors: list[str],
) -> None:
    """Keep operational packet inputs and decision rules in their owners."""

    assignment_heading = "## 4. 隨機指派、曝露與干擾"
    decision_heading = "## 11. 決策、發布與學習"
    assignment_section = packet_markdown_section(
        packet_text,
        assignment_heading,
        packet_relative,
        errors,
    )
    decision_section = packet_markdown_section(
        packet_text,
        decision_heading,
        packet_relative,
        errors,
    )

    if assignment_section is not None:
        assignment_lead = packet_section_operational_lead(
            assignment_section
        )
        for row in PACKET_ASSIGNMENT_OPERATIONAL_ROWS:
            document_count = exact_markdown_line_count(packet_text, row)
            section_count = exact_markdown_line_count(assignment_lead, row)
            if document_count != 1 or section_count != 1:
                errors.append(
                    f"{packet_relative} 的 assignment operational row "
                    f"必須恰有一列且位於 `{assignment_heading}` 的主輸入表："
                    f"{row}（document={document_count}, "
                    f"section={section_count}）"
                )

    if decision_section is None:
        return

    decision_lead = packet_section_operational_lead(decision_section)
    document_block_count = packet_text.count(PACKET_DECISION_INPUT_BLOCK)
    section_block_count = decision_lead.count(PACKET_DECISION_INPUT_BLOCK)
    if document_block_count != 1 or section_block_count != 1:
        errors.append(
            f"{packet_relative} 的 Section 11 decision input block "
            "必須恰有一份且位於該節的主輸入區；"
            f"document={document_block_count}, section={section_block_count}"
        )

    for line in PACKET_DECISION_INPUT_LINES:
        document_count = exact_markdown_line_count(packet_text, line)
        section_count = exact_markdown_line_count(decision_lead, line)
        if document_count != 1 or section_count != 1:
            errors.append(
                f"{packet_relative} 的 decision operational input "
                f"必須恰有一列且位於 Section 11 主輸入區：{line}"
                f"（document={document_count}, section={section_count}）"
            )

    for rule in PACKET_DECISION_RULES:
        section_count = decision_section.count(rule)
        if section_count != 1:
            errors.append(
                f"{packet_relative} 的 Section 11 operational rule "
                f"必須恰出現一次：{rule}（section={section_count}）"
            )


def check_breadth_gate_and_packet(errors: list[str]) -> None:
    gate_path = TUTORIALS / "1.8.0-breadth-integration-gate.md"
    gate_text = gate_path.read_text(encoding="utf-8")
    gate_relative = gate_path.relative_to(ROOT)

    critical_match = re.search(
        r"Critical scenarios 為 `([^`]+)`",
        gate_text,
    )
    if critical_match is None:
        errors.append(f"{gate_relative} 缺少 Critical scenarios 明細")
    else:
        critical_scenarios = {
            int(value)
            for value in re.findall(r"\d+", critical_match.group(1))
        }
        expected_critical_scenarios = {2, 3, 4, 6, 7, 11, 12}
        if critical_scenarios != expected_critical_scenarios:
            errors.append(
                f"{gate_relative} 的 Critical scenarios 應為 "
                "`2、3、4、6、7、11、12`"
            )

    scenario_2 = (
        "Workspace 內每位成員各自隨機，"
        "卻可共同看到彼此建立的 notes。"
    )
    scenario_2_diagnosis = (
        "| 2 | 成員間 spillover，個人指派違反無干擾假設 | "
        "回到 1.2，以 workspace 或合適 cluster 指派 |"
    )
    for required_scenario_text in (scenario_2, scenario_2_diagnosis):
        if required_scenario_text not in gate_text:
            errors.append(
                f"{gate_relative} 缺少 critical scenario 2 契約："
                f"{required_scenario_text}"
            )

    pass_rule = re.compile(
        r"若 score >= 80\s*\n"
        r"且 critical scenarios 全部正確\s*\n"
        r"且 critical-failure checklist 全部為 NO 且證據完整\s*\n"
        r"且八份章節產出均存在且一致"
    )
    if pass_rule.search(gate_text) is None:
        errors.append(
            f"{gate_relative} 的同一 PASS 規則必須同時核對 "
            "critical scenarios 與 critical-failure checklist"
        )

    required_gate_phrases = [
        "錯誤率控制程序留到 `2.2`",
        "Assignment、exposure、outcome event 與 metric 的 join 是否唯一無歧義",
        "power planning mode 是否明示 `SOLVE_FOR_N` 或 `SOLVE_FOR_MDE`",
    ]
    for phrase in required_gate_phrases:
        if phrase not in gate_text:
            errors.append(f"{gate_relative} 缺少 Breadth Gate 契約：{phrase}")

    route_path = TUTORIALS / "1.7.0-validity-ethics-and-advanced-map.md"
    check_risk_register(
        route_path.read_text(encoding="utf-8"),
        route_path.relative_to(ROOT),
        errors,
    )

    packet_path = TUTORIALS / "templates" / "experiment-packet.md"
    packet_text = strip_packet_html_comments(
        packet_path.read_text(encoding="utf-8")
    )
    packet_relative = packet_path.relative_to(ROOT)
    check_risk_register(packet_text, packet_relative, errors)
    check_packet_section_contracts(
        packet_text,
        packet_relative,
        errors,
    )

    for field in REQUIRED_PACKET_FIELDS:
        if field not in packet_text:
            errors.append(f"{packet_relative} 缺少必要欄位：{field}")

    for input_line in REQUIRED_PACKET_INPUT_LINES:
        if input_line not in packet_text:
            errors.append(f"{packet_relative} 缺少必要輸入列：{input_line}")

    if RESULTS_TABLE_HEADER not in packet_text:
        errors.append(
            f"{packet_relative} 的結果表頭必須使用 "
            "`CI（level／method）`"
        )
    if RESULTS_CI_DESCRIPTION not in packet_text:
        errors.append(
            f"{packet_relative} 的每列 CI 必須明示 level 與 method"
        )
    for line_number, line in enumerate(
        packet_text.splitlines(), start=1
    ):
        if line.startswith("|") and "95% CI" in line:
            errors.append(
                f"{packet_relative}:{line_number} 禁止將 `95% CI` "
                "硬寫成結果表頭"
            )

    if APPLICABILITY_LEDGER_HEADER not in packet_text:
        errors.append(f"{packet_relative} 缺少完整 applicability ledger 表頭")
    for ledger_row in APPLICABILITY_LEDGER_ROWS:
        if ledger_row not in packet_text:
            errors.append(f"{packet_relative} 缺少 applicability ledger 列：{ledger_row}")

    claim_section_start = packet_text.find(
        "### 主張適用性清單 (Claim Applicability Ledger)"
    )
    claim_section_end = packet_text.find(
        "\n### Rollout",
        claim_section_start,
    )
    if claim_section_start == -1 or claim_section_end == -1:
        errors.append(
            f"{packet_relative} 缺少可界定的主張適用性清單輸入區段"
        )
    else:
        claim_section = packet_text[
            claim_section_start:claim_section_end
        ]
        claim_lines = claim_section.splitlines()
        for input_line in CLAIM_LEDGER_OPERATIONAL_INPUT_LINES:
            if claim_lines.count(input_line) != 1:
                errors.append(
                    f"{packet_relative} 的主張適用性清單區段必須恰有"
                    f"一列 operational input：{input_line}"
                )

    required_veto_and_lineage_rules = [
        "`sample-size=PASS AND SRM=PASS AND primary=PASS AND every required guardrail=PASS`",
        "`data-quality=PASS`、`platform-contract=PASS`、`governance veto=CLEAR` 與 `reversibility=PASS`",
        "`data-lineage=PASS AND platform-context=PASS AND security-hard-stop=PASS AND claim-applicability=PASS`",
        "`governance veto=CLEAR`",
        "`VETO` 優先於 primary 結果",
        "lineage 無法唯一重建",
        "platform context 不可重建",
        "主張超出 ledger 支持範圍",
        "未完成的 `CONDITIONAL`",
    ]
    for rule in required_veto_and_lineage_rules:
        if rule not in packet_text:
            errors.append(f"{packet_relative} 缺少 veto／lineage 規則：{rule}")

    required_breadth_probe_rules = [
        "`<trigger_contract_status>` 只能填 `APPLICABLE` 或 `NOT_APPLICABLE`",
        "補集效果未知時必須填 `NOT_ALLOWED`",
        "`<time_to_event_contract_status>` 只能填 `APPLICABLE` 或 `NOT_APPLICABLE`",
        "未成熟或設限單位不得直接記為未發生事件",
        "不得只填 `version_allowlist=PASS`",
        "無法重建共同曝露時必須 `HOLD`",
        "空清單沒有 snapshot 時仍為 `FAIL`",
        "不等待 primary、p-value、一般 guardrail 或會議核准",
        "形成 security veto",
        "四個 component 全部 `PASS`",
    ]
    for rule in required_breadth_probe_rules:
        if rule not in packet_text:
            errors.append(f"{packet_relative} 缺少廣度探針規則：{rule}")
    if packet_text.count("本節不得填 `NOT_APPLICABLE` 或 `UNKNOWN`") < 2:
        errors.append(
            f"{packet_relative} 的併發實驗與 security 契約"
            "都必須禁止 `NOT_APPLICABLE`／`UNKNOWN`"
        )


def check_capstone_cross_references(errors: list[str]) -> None:
    capstone_path = (
        TUTORIALS / "3.0.0-capstone-end-to-end-experiment.md"
    )
    raw_capstone_text = capstone_path.read_text(encoding="utf-8")
    check_capstone_hidden_operational_comments(
        raw_capstone_text,
        errors,
    )
    capstone_text = strip_markdown_html_comments(raw_capstone_text)

    rows: dict[str, dict[str, str]] = {}
    try:
        with CAPSTONE_DATA_PATH.open(
            newline="", encoding="utf-8"
        ) as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames != CAPSTONE_EXPECTED_COLUMNS:
                errors.append(
                    "Capstone CSV 欄位漂移："
                    f"expected={CAPSTONE_EXPECTED_COLUMNS}, "
                    f"actual={reader.fieldnames}"
                )
                return
            for line_number, row in enumerate(reader, start=2):
                if None in row:
                    errors.append(
                        f"Capstone CSV 第 {line_number} 列含欄位外的"
                        f"額外 cell：{row[None]}"
                    )
                    continue
                missing_fields = [
                    field for field, value in row.items() if value is None
                ]
                if missing_fields:
                    errors.append(
                        f"Capstone CSV 第 {line_number} 列缺少欄位值："
                        f"{missing_fields}"
                    )
                    continue
                metric_id = row["metric_id"]
                if not metric_id:
                    errors.append(
                        f"Capstone CSV 第 {line_number} 列缺少 metric_id"
                    )
                    continue
                if metric_id in rows:
                    errors.append(
                        f"Capstone CSV metric_id 重複：{metric_id}"
                    )
                    continue
                rows[metric_id] = row
    except OSError as error:
        errors.append(f"Capstone CSV 無法讀取：{error}")
        return

    expected_ids = set(CAPSTONE_ROW_CONTRACT)
    actual_ids = set(rows)
    if actual_ids != expected_ids:
        errors.append(
            "Capstone CSV metric_id 漂移："
            f"missing={sorted(expected_ids - actual_ids)}, "
            f"extra={sorted(actual_ids - expected_ids)}"
        )
    for metric_id, expected in CAPSTONE_ROW_CONTRACT.items():
        row = rows.get(metric_id)
        if row is None:
            continue
        actual = tuple(
            row[field] for field in CAPSTONE_ROW_CONTRACT_FIELDS
        )
        if actual != expected:
            errors.append(
                f"Capstone CSV {metric_id} 完整語義契約漂移："
                f"fields={CAPSTONE_ROW_CONTRACT_FIELDS}, "
                f"expected={expected}, actual={actual}"
            )

    for metric_id, expected in CAPSTONE_GUARDRAILS.items():
        row = rows.get(metric_id)
        if row is None:
            errors.append(f"Capstone CSV 缺少 guardrail：{metric_id}")
            continue
        expected_fields = {
            "planning_baseline_rate": expected["baseline"],
            "alpha": "0.05",
            "power": "0.80",
            "interval_method": "newcombe",
            "confidence_level": "0.90",
        }
        for field, expected_value in expected_fields.items():
            if row.get(field) != expected_value:
                errors.append(
                    f"Capstone CSV {metric_id}.{field} 應為 "
                    f"`{expected_value}`，實際為 `{row.get(field)}`"
                )

    fixed_case_consumers = [
        TUTORIALS / "1.3.0-metrics-and-instrumentation.md",
        TUTORIALS / "1.5.0-experiment-operation-and-quality.md",
        TUTORIALS / "1.6.0-analysis-readout-and-decision.md",
        TUTORIALS / "2.2.0-estimation-testing-and-multiplicity.md",
        TUTORIALS / "3.0.0-capstone-end-to-end-experiment.md",
    ]
    for path in fixed_case_consumers:
        text = path.read_text(encoding="utf-8")
        if "90% Newcombe" not in text:
            errors.append(
                f"{path.relative_to(ROOT)} 未同步固定案例的 "
                "90% Newcombe guardrail contract"
            )

    check_capstone_fixed_case_doc_contract(capstone_text, errors)
    check_capstone_step9_doc_contract(capstone_text, errors)
    check_capstone_platform_doc_contract(capstone_text, errors)
    capstone_lines = capstone_text.splitlines()
    for prefix, expected_line in CAPSTONE_FIXED_DOC_ROWS.items():
        matching_lines = [
            line for line in capstone_lines if line.startswith(prefix)
        ]
        if matching_lines != [expected_line]:
            errors.append(
                "3.0.0 capstone 的固定 metric／gate row 漂移："
                f"prefix={prefix}, expected={[expected_line]}, "
                f"actual={matching_lines}"
            )
    decision_algebra = (
        "statistical_recommendation = SHIP_B\n"
        "AND data_quality_premises = PASS\n"
        "AND governance_gate = PASS\n"
        "AND platform_contract_gate = PASS\n"
        "→ decision = SHIP_B\n"
        "otherwise\n"
        "→ decision = HOLD"
    )
    if decision_algebra not in capstone_text:
        errors.append(
            "3.0.0 capstone 的最終條件式決策 algebra 漂移"
        )
    if "預定 SRM threshold = 0.001" not in capstone_text:
        errors.append(
            "3.0.0 capstone 的 SRM_ALPHA 契約必須固定為 0.001"
        )
    for expected in CAPSTONE_GUARDRAILS.values():
        if expected["minimum_per_arm"] not in capstone_text:
            errors.append(
                "3.0.0 capstone 未同步 guardrail 每組樣本需求："
                f"{expected['minimum_per_arm']}"
            )
        if expected["upper_bound"] not in capstone_text:
            errors.append(
                "3.0.0 capstone 未同步 guardrail 區間上界："
                f"{expected['upper_bound']}"
            )

    all_tutorial_text = "\n".join(
        path.read_text(encoding="utf-8") for path in tutorial_files()
    )
    for stale_value in ("+0.419pp", "+0.280pp", "+0.482pp"):
        if stale_value in all_tutorial_text:
            errors.append(
                f"教程仍含固定案例的舊 95% Wald 上界：{stale_value}"
            )


def main() -> int:
    errors: list[str] = []
    check_required_files(errors)
    check_markdown_style(errors)
    check_tutorial_contract(errors)
    check_curriculum_sequence_and_sources(errors)
    check_required_concept_markers(errors)
    check_local_links(errors)
    check_curriculum_index_titles(errors)
    check_terminology(errors)
    check_breadth_gate_and_packet(errors)
    check_contract_reversal_detector(errors)
    check_critical_contract_reversals(errors)
    check_capstone_cross_references(errors)
    check_capstone_evidence_manifest(errors)
    check_reproducer_source_contract(errors)
    check_reproducer_runtime_contract(errors)

    if errors:
        print("A/B 教材驗證失敗：", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(
        "A/B 教材驗證通過："
        f"{len(tutorial_files())} 篇教程、"
        f"{len(markdown_files())} 份 Markdown、"
        f"{len(CORE_TERMS)} 個核心術語。"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
