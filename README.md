# Reassessing the Evolution of Permanently Enlarged Human Breasts

Repository: https://github.com/ShannonLWalsh/breast-evolution-source-audit

**Shannon L. Walsh** · Independent Researcher · [ORCID](https://orcid.org/0009-0009-7755-0223)

**Manuscript:** *Reassessing the Evolution of Permanently Enlarged Human Breasts: A Critical Response to Pawłowski and Żelaźniewicz (2021)*

**Target study:** Pawłowski, B., & Żelaźniewicz, A. (2021). *The evolution of perennially enlarged breasts in women: A critical review and a novel hypothesis.* *Biological Reviews*, 96(6), 2794–2809. [DOI: 10.1111/brv.12778](https://doi.org/10.1111/brv.12778).

## What the commentary contributes

The paper evaluates how a prominent evolutionary hypothesis for permanently enlarged human breasts is supported by its cited sources. It separates source-attribution errors from defensible empirical observations, indirect mechanistic evidence, and unresolved historical hypotheses. It is a **critical commentary**, not a new experiment, a systematic review, or a quantitative meta-analysis.

The central argument is narrower than either proving or disproving sexual selection: modern endocrinology and associations between adiposity and breast volume do not, on their own, identify the historical causal sequence or rule out co-occurring mate-choice selection. The paper also distinguishes empirical findings from the evolutionary implications attributed to Ford and Beach, Treilleux, Thijssen, James, Blevins, and other cited sources.

## Materials

| Path | Purpose |
|---|---|
| `manuscript/Walsh_Breast_Evolution_aiXiv_Preprint.pdf` | Complete single-file revised preprint, including Figure 1, Table 1 and in-PDF audit protocol |
| `manuscript/Walsh_Breast_Evolution_aiXiv_Source.md` | Editable source of the submitted manuscript |
| `manuscript/header.tex` | LaTeX typesetting configuration |
| `figures/figure1_causal_evidence.pdf` | Vector figure embedded in the manuscript |
| `figures/figure1_causal_evidence.png` | High-resolution figure preview |
| `scripts/generate_figure1.py` | Reproduces Figure 1 |
| `data/source_audit_table.csv` | Original structured inventory of twelve source issues |
| `data/source_audit_traceable.csv` | Expanded twelve-claim audit ledger: review pages, primary-source locators, materiality, and limitations |
| `data/AUDIT_METHOD.md` | Audit selection method, coverage, verification status, and reproducibility limits |
| `build/build_pdf.sh` | Rebuilds the figure and preprint PDF |
| `submission/aiXiv_submission_metadata.md` | Ready-to-paste aiXiv metadata and upload decisions |
| `submission/GitHub_setup.md` | Repository description, topics, upload and release notes |
| `SHA256SUMS.txt` | Original release checksums (excluding checksum file itself) |

## Rebuild the manuscript

**Requirements:** Python 3, Matplotlib, Pandoc, XeLaTeX (TeX Live), and system fonts Noto Serif + Noto Sans.

From the repository root:

```bash
bash build/build_pdf.sh
```

This recreates the diagram from code and compiles the PDF. PDF binary hashes may differ between builds because compilation timestamps and PDF metadata can change. To check the included release files before rebuilding, run:

```bash
sha256sum -c SHA256SUMS.txt
```

**Figure 1 is conceptual**, not an estimated structural causal model. Labels identify source-level evidence quality and unresolved historical links. No hypothetical numerical effect is presented as an empirical estimate.

## Reproducibility boundary

The repository allows independent regeneration of the manuscript and its figure and provides a structured map of the citation questions. It **does not** independently reproduce every primary paper's data, verify every archived book page, replicate the evolutionary sequence, or supply individual-level data. The primary studies remain the appropriate authorities for those questions. They can be located through the references and DOIs in the manuscript.

The paper includes an AI-assistance declaration. The commentary was developed with substantive ChatGPT assistance in source comparisons, drafting, editing, figure design, and technical packaging, under human direction. It has not undergone independent human peer review.

## Copyright and reuse

The original papers, book chapters, and copyrighted supplements discussed in the commentary are **not included**. This package does not grant any rights to those materials. The author should select and approve a license before public publication; no blanket license is asserted here. See `LICENSE_NOTE.txt`.

## Citation

Walsh, S. L. (2026). *Reassessing the Evolution of Permanently Enlarged Human Breasts: A Critical Response to Pawłowski and Żelaźniewicz (2021)*. Preprint / critical commentary. The original study addressed is [Pawłowski & Żelaźniewicz (2021)](https://doi.org/10.1111/brv.12778). Posted on aiXiv.science as **aixiv.261204.000004** (v1.0, 4 December 2026). This package prepares a targeted revised preprint; do not treat it as posted v1.1 until the platform confirms that version.

## aiXiv v1.0 review and targeted revision

The first aiXiv submission (aixiv.261204.000004) received an official AI review with rating 7. The revised manuscript gives an in-PDF summary of the audit selection method and source anchors, distinguishes the implications for three evolutionary-origin accounts, shortens an unsupported inference about Dettwyler-to-P&Ż textual transmission, and simplifies the Richelsen discussion without changing the quantitative comparisons. The full audit is in `data/source_audit_traceable.csv` and `data/AUDIT_METHOD.md`. **A reader does not need the repository to follow the paper’s central source-level claims.**

## Figure 1 readability revision

The evidence-status boxes in Figure 1 are sized to provide bottom text clearance. To regenerate the corrected vector figure and manuscript, run `bash build/build_pdf.sh` from the repository root.

## Layout quality assurance

See `LAYOUT_QA.md` for the December 2026 pagination and hyperlink checks. The current PDF is 18 pages; scientific text and citations are unchanged.
