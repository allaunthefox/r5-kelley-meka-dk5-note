#!/usr/bin/env bash
# Local build and spot-check script. Requires Python 3 and pdflatex (or tectonic).
set -euo pipefail
python3 -B spot_check.py | tee spot_check_output.txt
pdflatex -interaction=nonstopmode -halt-on-error R5_dk5_note.tex
pdflatex -interaction=nonstopmode -halt-on-error R5_dk5_note.tex
rm -f R5_dk5_note.aux R5_dk5_note.log R5_dk5_note.out
