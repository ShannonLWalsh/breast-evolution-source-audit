#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python scripts/generate_figure1.py
pandoc manuscript/Walsh_Breast_Evolution_aiXiv_Source.md \
    --from markdown+raw_tex+autolink_bare_uris \
    --standalone \
    --pdf-engine=xelatex \
    --resource-path=".:manuscript:figures" \
    -H manuscript/header.tex \
    -V fontsize=10pt \
    -V colorlinks=true \
    -V linkcolor=blue \
    -V urlcolor=blue \
    -V papersize=letter \
    -o manuscript/Walsh_Breast_Evolution_aiXiv_Preprint.pdf
