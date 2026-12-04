# GitHub repository setup — copy/paste

## Recommended new repository name

`breast-evolution-source-audit`

## Short description (repository About field)

Source-attribution audit and causal-evidence figure for a critical commentary on Pawłowski & Żelaźniewicz (2021), with reproducible PDF and source materials.

## Suggested repository topics (8)

`breast-evolution`, `evolutionary-biology`, `sexual-selection`, `methodological-critique`, `source-audit`, `reproducibility`, `endocrinology`, `science-critique`

## Repository opening blurb

This repository documents the source-level evidence audit underlying Shannon L. Walsh's critical commentary on Pawłowski and Żelaźniewicz (2021), *The evolution of perennially enlarged breasts in women*. It supplies the manuscript, a vector causal-evidence diagram and its generating script, a structured summary of the 12 principal citation issues, and reproducible PDF build instructions. It contains no copyrighted source PDFs and does not claim to reproduce the original paper's underlying data or evolutionary history.

## Recommended upload procedure

1. Create a public GitHub repository named `breast-evolution-source-audit` under the intended account. Do not initialize with a conflicting README.
2. Extract the package ZIP and upload the **contents** of its top-level folder into the repository root.
3. Check `README.md` and `SHA256SUMS.txt`; run the build once locally if possible.
4. Approve a suitable license (e.g. CC BY 4.0 for the commentary; MIT for figure-generation code, if desired). No license has been assigned by this package.
5. Copy the actual repository URL into the aiXiv metadata/comment field **after** it exists. Do not use a guessed URL as if already live.

## Suggested one-paragraph release note

Initial public reproducibility release for *Reassessing the Evolution of Permanently Enlarged Human Breasts*. Includes the full critical commentary, a causal-evidence figure with its generation code, a structured table tracing the principal primary-source questions, and a Pandoc/XeLaTeX build script. The package is a qualitative source audit, not a quantitative replication, and does not redistribute copyrighted third-party research.
