#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
project_dir="$(cd "${script_dir}/.." && pwd)"
chapter_list="$(mktemp)"
chapter_base_list="$(mktemp)"
chapter_sequence_list="$(mktemp)"
link_list="$(mktemp)"
readme_chapter_list="$(mktemp)"
trap 'rm -f "${chapter_list}" "${chapter_base_list}" "${chapter_sequence_list}" "${link_list}" "${readme_chapter_list}"' EXIT

failures=0
chapter_count=0

required_chapters=(
    '1.0.0-cross-border-wealth-foundations.md'
    '1.1.0-client-mandate-and-provider-scope.md'
    '1.2.0-fact-find-and-ownership-map.md'
    '1.3.0-cdd-beneficial-ownership-and-source-evidence.md'
    '1.4.0-tax-residency-crs-and-carf.md'
    '1.5.0-sanctions-and-jurisdiction-risk.md'
    '1.6.0-goals-risk-liquidity-and-investment-policy.md'
    '2.0.0-asset-allocation-and-product-gates.md'
    '2.1.0-cash-deposits-and-liquidity.md'
    '2.1.1-payments-treasury-and-cash-management.md'
    '2.2.0-bonds-and-fixed-income.md'
    '2.2.1-sukuk-and-islamic-fixed-income.md'
    '2.3.0-public-equities.md'
    '2.3.1-funds-and-etfs.md'
    '2.4.0-private-equity-and-private-credit.md'
    '2.4.1-hedge-funds-and-alternative-funds.md'
    '2.4.2-commodities-and-precious-metals.md'
    '2.4.3-digital-assets-and-custody.md'
    '2.4.4-art-collectibles-and-passion-assets.md'
    '2.5.0-direct-real-estate.md'
    '2.6.0-insurance-and-annuities.md'
    '2.6.1-premium-financing.md'
    '2.6.2-takaful-and-islamic-risk-protection.md'
    '2.7.0-structured-products.md'
    '2.8.0-derivatives-and-total-return-swaps.md'
    '2.9.0-foreign-exchange-and-leverage.md'
    '2.9.1-securities-backed-lending-and-lombard-loans.md'
    '2.9.2-mortgages-guarantees-and-credit-lines.md'
    '2.9.3-securities-lending-and-short-selling.md'
    '2.9.4-islamic-financing-and-shariah-controls.md'
    '2.10.0-retirement-pensions-and-portability.md'
    '2.11.0-philanthropy-charitable-giving-and-impact.md'
    '2.12.0-family-enterprise-financing-and-owner-liquidity.md'
    '3.0.0-family-holding-structure-selection.md'
    '3.1.0-trust-roles-and-reserved-powers.md'
    '3.2.0-trust-feasibility-and-creditor-risks.md'
    '3.3.0-singapore-labuan-trusts-and-foundations.md'
    '3.4.0-trust-document-package.md'
    '3.5.0-asset-settlement-and-ownership-transfer.md'
    '3.6.0-investment-and-distribution-governance.md'
    '3.7.0-family-business-succession.md'
    '3.8.0-ongoing-trust-administration.md'
    '3.9.0-variation-revocation-and-termination.md'
    '3.10.0-estate-wills-probate-and-incapacity.md'
    '4.0.0-overseas-identity-and-tax-planning.md'
    '4.1.0-singapore-residency-income-and-filing.md'
    '4.1.1-singapore-licensing-ai-and-suitability.md'
    '4.1.2-singapore-sfo-13o-and-13u.md'
    '4.1.3-singapore-beneficial-ownership-substance-and-trust-tax.md'
    '4.2.0-malaysia-residency-income-and-filing.md'
    '4.2.1-malaysia-financial-regulation-and-fep.md'
    '4.2.2-malaysia-beneficial-ownership-and-labuan.md'
    '4.2.3-malaysia-family-office-and-exit-controls.md'
    '4.3.0-tax-residency-evidence-and-migration.md'
    '4.4.0-treaties-withholding-and-tax-credits.md'
    '4.5.0-crs-fatca-and-change-events.md'
    '4.6.0-anti-deferral-wealth-transfer-and-exit-tax-gates.md'
    '4.7.0-immigration-status-application-and-renewal-controls.md'
    '5.0.0-execution-readiness-and-professional-signoff.md'
    '5.1.0-provider-selection-and-licence-verification.md'
    '5.2.0-account-opening-and-onboarding.md'
    '5.3.0-document-signing-and-instruction-controls.md'
    '5.4.0-funding-and-cross-border-transfer.md'
    '5.5.0-trade-order-and-product-execution.md'
    '5.6.0-settlement-custody-and-reconciliation.md'
    '5.7.0-tax-regulatory-and-ownership-filings.md'
    '5.8.0-post-implementation-review-and-handover.md'
    '6.0.0-operating-controls-and-evidence-chain.md'
    '6.1.0-roles-and-segregation-of-duties.md'
    '6.2.0-mandate-fact-find-and-data-room.md'
    '6.3.0-decision-jurisdiction-and-sign-off.md'
    '6.4.0-execution-four-eyes-and-reconciliation.md'
    '6.5.0-reporting-trigger-review-and-exit.md'
    '6.6.0-state-machine-and-gates.md'
    '6.7.0-evidence-exceptions-and-hard-stops.md'
    '6.8.0-end-to-end-control-testing.md'
    '7.0.0-integrated-case-method.md'
    '7.1.0-onshore-offshore-portfolio-case.md'
    '7.2.0-family-trust-and-business-succession-case.md'
    '7.3.0-singapore-malaysia-relocation-case.md'
    '7.4.0-liquidity-leverage-and-margin-stress-case.md'
    '7.5.0-cross-border-property-and-private-assets-case.md'
    '7.6.0-provider-failure-and-fraud-red-flags-case.md'
    '7.7.0-end-to-end-evidence-binder-case.md'
    '8.0.0-maintenance-exit-and-incident-framework.md'
    '8.1.0-annual-review-and-rule-refresh.md'
    '8.2.0-client-family-and-entity-change.md'
    '8.3.0-provider-bank-and-custodian-failure.md'
    '8.4.0-structure-unwind-and-transfer.md'
    '8.5.0-market-liquidity-and-counterparty-incident.md'
    '8.6.0-data-cyber-and-instruction-incident.md'
    '8.7.0-complaint-dispute-and-legal-hold.md'
    '8.8.0-record-retention-and-case-closure.md'
)

fail() {
    printf 'ERROR: %s\n' "$*" >&2
    failures=$((failures + 1))
}

metadata_present() {
    local chapter="$1"
    local key="$2"

    grep -Eq \
        "^([[:space:]]*-[[:space:]]*)?${key}：|^[[:space:]]*\\|[[:space:]]*${key}[[:space:]]*\\|" \
        "${chapter}"
}

find "${project_dir}" -maxdepth 1 -type f \
    -name '[0-9]*.[0-9]*.[0-9]*-*.md' \
    -print | LC_ALL=C sort >"${chapter_list}"

find "${project_dir}" -maxdepth 1 -type f \
    -name '[0-9]*.[0-9]*.[0-9]*-*.md' \
    -print | sort -V >"${chapter_sequence_list}"

if [[ ! -s "${chapter_list}" ]]; then
    fail "no versioned chapters found"
fi

sed 's#^.*/##' "${chapter_list}" >"${chapter_base_list}"

if [[ ! -f "${project_dir}/README.md" ]]; then
    fail "README.md is missing"
fi

if [[ ! -f "${project_dir}/docs/terminology.md" ]]; then
    fail "docs/terminology.md is missing"
fi

if [[ ! -f "${project_dir}/README.todo" ]]; then
    fail "README.todo is missing"
fi

if [[ ! -d "${project_dir}/docs/memory" ]] ||
    ! find "${project_dir}/docs/memory" -maxdepth 1 -type f -name '*.md' -print -quit |
        grep -q .; then
    fail "docs/memory must contain at least one Markdown record"
fi

duplicate_versions="$(
    sed -E 's#^.*/([0-9]+\.[0-9]+\.[0-9]+)-.*#\1#' "${chapter_list}" |
        sort |
        uniq -d
)"

if [[ -n "${duplicate_versions}" ]]; then
    fail "duplicate chapter versions: ${duplicate_versions}"
fi

for major in 1 2 3 4 5 6 7 8; do
    if ! grep -q "^${major}\\." "${chapter_base_list}"; then
        fail "major ${major} has no versioned chapter"
    fi
done

for required_chapter in "${required_chapters[@]}"; do
    if ! grep -Fxq "${required_chapter}" "${chapter_base_list}"; then
        fail "required chapter is missing: ${required_chapter}"
    fi
done

perl -ne '
    while (/\]\(([0-9]+\.[0-9]+\.[0-9]+-[a-z0-9-]+\.md)(?:#[^)]*)?\)/g) {
        print "$1\n";
    }
' "${project_dir}/README.md" |
    LC_ALL=C sort -u >"${readme_chapter_list}"

missing_from_catalog="$(
    comm -23 "${chapter_base_list}" "${readme_chapter_list}"
)"
if [[ -n "${missing_from_catalog}" ]]; then
    fail "chapters missing from README catalog: ${missing_from_catalog}"
fi

missing_chapter_files="$(
    comm -13 "${chapter_base_list}" "${readme_chapter_list}"
)"
if [[ -n "${missing_chapter_files}" ]]; then
    fail "README catalog points to missing chapters: ${missing_chapter_files}"
fi

chapter_sequence=()
while IFS= read -r sequenced_chapter; do
    chapter_sequence[${#chapter_sequence[@]}]="${sequenced_chapter}"
done <"${chapter_sequence_list}"
for ((index = 0; index < ${#chapter_sequence[@]} - 1; index++)); do
    chapter="${chapter_sequence[index]}"
    expected_next="$(basename "${chapter_sequence[index + 1]}")"
    next_metadata="$(
        grep -m1 -E \
            '^([[:space:]]*-[[:space:]]*)?下一步：|^[[:space:]]*\|[[:space:]]*下一步[[:space:]]*\|' \
            "${chapter}" || true
    )"

    if [[ "${next_metadata}" != *"(${expected_next})"* ]]; then
        fail "$(basename "${chapter}"): next chapter must link to ${expected_next}"
    fi
done

last_chapter="${chapter_sequence[${#chapter_sequence[@]} - 1]}"
last_next_metadata="$(
    grep -m1 -E \
        '^([[:space:]]*-[[:space:]]*)?下一步：|^[[:space:]]*\|[[:space:]]*下一步[[:space:]]*\|' \
        "${last_chapter}" || true
)"
if [[ "${last_next_metadata}" != *'(README.md)'* ]]; then
    fail "$(basename "${last_chapter}"): final next step must link to README.md"
fi

required_metadata_keys=(
    '層級'
    '前置章節'
    '適用法域'
    '資料日期'
    '執行者邊界'
    '下一步'
)

required_content=(
    '本章成果'
    '適用情境'
    '不適用情境'
    '分析框架'
    '實際操作'
    '執行者'
    '證據'
    '預期結果'
    '停止條件'
    '風險與失敗模式'
    '退出或重評'
    '術語解釋'
    '官方來源'
)

while IFS= read -r chapter; do
    chapter_count=$((chapter_count + 1))
    base="$(basename "${chapter}")"
    version="${base%%-*}"

    if [[ ! "${base}" =~ ^[0-9]+\.[0-9]+\.[0-9]+-[a-z0-9]+(-[a-z0-9]+)*\.md$ ]]; then
        fail "${base}: filename must use semantic version plus ASCII kebab-case"
    fi

    if ! grep -Eq "^# ${version}([[:space:]]+—)?[[:space:]]+" "${chapter}"; then
        fail "${base}: H1 version does not match filename"
    fi

    if ! grep -Eq \
        "^([[:space:]]*-[[:space:]]*)?版本：\`${version}\`|^[[:space:]]*\\|[[:space:]]*版本[[:space:]]*\\|[[:space:]]*\`${version}\`[[:space:]]*\\|" \
        "${chapter}"; then
        fail "${base}: metadata version does not match filename"
    fi

    if awk -v prefix="${version}." '
        /^#{2,6} [0-9]+(\.[0-9]+)+/ {
            heading_number = $2
            sub(/[^0-9.].*$/, "", heading_number)
            if (index(heading_number, prefix) != 1) {
                bad = 1
            }
        }
        END { exit bad }
    ' "${chapter}"; then
        :
    else
        fail "${base}: numbered subheading must start with full chapter version"
    fi

    for key in "${required_metadata_keys[@]}"; do
        if ! metadata_present "${chapter}" "${key}"; then
            fail "${base}: missing metadata '${key}'"
        fi
    done

    if ! grep -Eq \
        '^([[:space:]]*-[[:space:]]*)?資料日期：`2026-07-23`|^[[:space:]]*\|[[:space:]]*資料日期[[:space:]]*\|[[:space:]]*`2026-07-23`[[:space:]]*\|' \
        "${chapter}"; then
        fail "${base}: data date must be 2026-07-23"
    fi

    for marker in "${required_content[@]}"; do
        if ! grep -Fq "${marker}" "${chapter}"; then
            fail "${base}: missing required content '${marker}'"
        fi
    done

    if [[ "${version}" == 2.* ]]; then
        for lifecycle_marker in \
            '授權|核准' \
            '交割|成立|生效|落帳' \
            '申報|報告|通知' \
            '監控|監測|複核' \
            '事故|失敗|違約'; do
            if ! grep -Eq "${lifecycle_marker}" "${chapter}"; then
                fail "${base}: incomplete financial lifecycle marker '${lifecycle_marker}'"
            fi
        done
    fi

    if ! grep -Eq 'https://[^ )]+' "${chapter}"; then
        fail "${base}: no official HTTPS source found"
    fi

    if ! grep -Fq '查閱日期' "${chapter}"; then
        fail "${base}: official sources must record an access date"
    fi

    if ! grep -Eq \
        '來源資料日期|文件日期|頁面日期|發布日期|生效日期' \
        "${chapter}"; then
        fail "${base}: official sources must record a source date or status"
    fi

    if grep -nE '\*\*|__[^_]+__|[[:blank:]]+$' "${chapter}" >/dev/null; then
        fail "${base}: bold syntax or trailing whitespace found"
    fi

    if awk '
        (/-->/ || /-.->/) &&
        /\|[^|]+\|/ &&
        $0 !~ /\|"[^"]+"\|/ {
            bad = 1
        }
        END { exit bad }
    ' "${chapter}"; then
        :
    else
        fail "${base}: Mermaid edge label is not wrapped in double quotes"
    fi

    : >"${link_list}"
    perl -ne '
        while (/\]\(([^)#]+\.md)(?:#[^)]*)?\)/g) {
            print "$1\n" unless $1 =~ m{^https?://};
        }
    ' "${chapter}" >"${link_list}"

    while IFS= read -r relative_link; do
        [[ -z "${relative_link}" ]] && continue
        if [[ ! -f "$(dirname "${chapter}")/${relative_link}" ]]; then
            fail "${base}: broken relative link '${relative_link}'"
        fi
    done <"${link_list}"

done <"${chapter_list}"

: >"${link_list}"
perl -ne '
    while (/\]\(([^)#]+\.md)(?:#[^)]*)?\)/g) {
        print "$1\n" unless $1 =~ m{^https?://};
    }
' "${project_dir}/README.md" >"${link_list}"

while IFS= read -r relative_link; do
    [[ -z "${relative_link}" ]] && continue
    if [[ ! -f "${project_dir}/${relative_link}" ]]; then
        fail "README.md: broken relative link '${relative_link}'"
    fi
done <"${link_list}"

: >"${link_list}"
perl -ne '
    while (/\]\(([^)#]+\.md)(?:#[^)]*)?\)/g) {
        print "$1\n" unless $1 =~ m{^https?://};
    }
' "${project_dir}/docs/terminology.md" >"${link_list}"

while IFS= read -r relative_link; do
    [[ -z "${relative_link}" ]] && continue
    if [[ ! -f "${project_dir}/docs/${relative_link}" ]]; then
        fail "docs/terminology.md: broken relative link '${relative_link}'"
    fi
done <"${link_list}"

duplicate_terms="$(
    sed -n -E 's/^\| `([^`]+)` \|.*$/\1/p' \
        "${project_dir}/docs/terminology.md" |
        sort |
        uniq -d
)"
if [[ -n "${duplicate_terms}" ]]; then
    fail "docs/terminology.md: duplicate canonical terms: ${duplicate_terms}"
fi

if grep -nE '\*\*|__[^_]+__|[[:blank:]]+$' \
    "${project_dir}/README.md" \
    "${project_dir}/README.todo" \
    "${project_dir}/docs/terminology.md" >/dev/null; then
    fail "canonical project documentation contains bold syntax or trailing whitespace"
fi

if ((failures > 0)); then
    printf 'FAILED: %d issue(s) across %d chapter(s)\n' \
        "${failures}" "${chapter_count}" >&2
    exit 1
fi

printf 'OK: %d versioned chapter(s) verified\n' "${chapter_count}"
