#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../../.."
source_pdf=sizes/lastEdition.pdf
dest=assets/study/floor
# A1.1 and A2.1 are both plotted at 1/4 inch to the foot. At 200 dpi,
# 50 pixels in either axis correspond to a foot. Leave the sheet notes intact in the PDF.
for page in 2 6; do
    sheet=A2.1
    if [[ $page == 2 ]]; then sheet=A1.1; fi
    pdftocairo -f "$page" -l "$page" -r 200 -x 2640 -y 616 -W 2790 -H 3390 -singlefile -png "$source_pdf" "$dest/$sheet"
done
