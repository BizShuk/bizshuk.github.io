#!/bin/bash
#
# pre-push.d/40-npm-deploy: 推 master 時在背景跑 pnpm run deploy (package.json 有宣告才跑)。
#
# 邏輯集中在 `inf hooks run pre-push/npm-deploy` (~/.config/inf/hooks/)；
# 在 30-npm-install 之後依序執行。
#
# opt-in: 預設不勾選, container 服務必裝。一個 repo 只留一條自動部署路徑:
# 裝了本腳本就不裝 pre-push/deploy, 兩支都裝會部署兩次。

set -uo pipefail

command -v inf >/dev/null 2>&1 || exit 0
inf hooks run pre-push/npm-deploy "$@" || true
exit 0
