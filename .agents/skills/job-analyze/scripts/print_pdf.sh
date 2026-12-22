#!/usr/bin/env bash
# print_pdf.sh - print customized cover letter / resume HTML beside a JD into a PDF with the same stem.
#
# Usage: print_pdf.sh <jd_dir>/<stem>.{coverletter,resume}.html [max_pages]
# Writes <stem>.{coverletter,resume}.pdf next to the HTML, prints the page count,
# exits 2 when the PDF has more pages than max_pages (default: 1 for coverletter, 2 for resume).
set -euo pipefail

CHROME_BIN="${CHROME_BIN:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
html="${1:?usage: print_pdf.sh <file.html> [max_pages]}"
[[ -f "$html" ]] || { echo "ERROR: not found: $html" >&2; exit 1; }
[[ -x "$CHROME_BIN" ]] || { echo "ERROR: Google Chrome not found at $CHROME_BIN" >&2; exit 1; }

case "$html" in
  *.coverletter.html) default_max=1 ;;
  *.resume.html) default_max=2 ;;
  *) echo "ERROR: expected <stem>.coverletter.html or <stem>.resume.html: $html" >&2; exit 1 ;;
esac
max_pages="${2:-$default_max}"

abs="$(cd "$(dirname "$html")" && pwd)/$(basename "$html")"
pdf="${abs%.html}.pdf"

"$CHROME_BIN" --headless --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=5000 --print-to-pdf="$pdf" "file://$abs" 2>/dev/null

pages="$(python3 -c 'import re,sys;print(len(re.findall(rb"/Type\s*/Page[^s]",open(sys.argv[1],"rb").read())))' "$pdf")"
echo "pdf: $pdf"
echo "pages: $pages (max $max_pages)"
if (( pages > max_pages )); then
  echo "ERROR: $pages pages exceeds $max_pages; trim content, do not shrink margins below the print CSS floor" >&2
  exit 2
fi
