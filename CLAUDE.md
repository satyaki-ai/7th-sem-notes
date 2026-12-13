# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this folder is

Not a code repository (no git, no tests). It is a study workspace for a B.Tech AIML 7th-semester student at MAKAUT (West Bengal), whose goal is 90% in the end-semester exam. Work only inside `C:\Projects\7th Semester`; the user has said not to touch anything outside it (the session scratchpad is fine for temp files).

## Files

- `sem720.pdf`: official MAKAUT 7th-sem AIML syllabus (2020-21 session), with text. It covers Quantum Computing, Computer Vision, Multi-agent Systems, Information Theory & Coding, DSP, Social Network Analysis (PECAIML701A), E-Commerce & ERP (PEC-AIML 702A), Internet of Things (OEC-AIML701A), Bioinformatics, Robotics, Compiler Design, Project Management & Entrepreneurship (HSMC701) and Project-I. Some characters are in a legacy encoding (e.g. dashes show as U+FFFD).
- `AIML 7th SEM.pdf`: four 2024-25 question papers (70 marks, 3 h): HSMC701 Project Mgmt & Entrepreneurship, IoT, Computer Vision, E-Commerce & ERP (last pages). Has a text layer.
- `2025-26.pdf`: 3-page scanned 2025-26 Social Network Analysis paper (PECAIML701A). No text layer; diagram-heavy.
- `SNA_Notes.md` + `sna_diagrams/`: finished SNA notes (earlier session).
- `notes/`: **E-Commerce & ERP notes project** (see below).
- `project_context.txt` (earlier IoT handoff notes) is referenced in older notes but is **no longer in the folder**.

## Reading the PDFs on this machine

- The `Read` tool cannot open PDFs here (`pdftoppm` missing). Use Git Bash `pdftotext -layout "<file>.pdf" "<out>.txt"` into the scratchpad, then read the `.txt`. `pdftotext` here is xpdf 4.00 (no `-bbox`).
- For marks columns that misalign in `-layout` output, use `pypdf` `extract_text(visitor_text=...)` to get coordinates.
- For the scanned `2025-26.pdf`: no OCR (no tesseract). Extract page images with `pypdf` (`page.images`), convert with PIL, view the PNGs with `Read`. `pypdf` imports only without `python -I`.
- `pdfinfo`, `pandoc`, `dot` (graphviz) are not installed. `matplotlib` was installed into `C:\Python313` (the `python` on PATH).

## Subject map and paper format

- Every MAKAUT paper: Group A = 12 one-mark questions (answer 10), Group B = five 5-mark questions (answer 3), Group C = five 15-mark questions (answer 3). Papers say answers must be "in their own words".
- Past papers on file: IoT, Computer Vision, E-Commerce & ERP, Project Management (all 2024-25), Social Network Analysis (2025-26). Only **one** paper per subject.
- Computer Vision and SNA papers include numericals; show steps and the final value.

## How to teach and write answers for this student

- Simplest language ("kid language") but detailed, so a non-technical reader can follow.
- End every topic with a small quiz.
- Ready-made exam answers the student can restate in their own words, plus mnemonics, short stories or examples and simple diagram ideas.
- Student often reads on the Claude mobile app: keep formatting scannable (short paragraphs, tables, bullets).
- Teach one unit at a time, in syllabus order, unless told otherwise. Past-paper questions decide what carries the 15-mark weight (80/20 rule).
- Student likes image-rich notes: every major topic gets a diagram, with figure numbers and "draw this in the exam" hints.
- The IoT "IoT-A" expansion is unverified (probably IoT Architecture Reference Model); check before stating it as fact.

---

## E-Commerce & ERP notes project (started 2026-12-13)

**Goal:** complete, image-rich, exam-focused Markdown notes for E-Commerce & ERP (PEC-AIML 702A), 80/20 ordered by the 2024-25 PYQ, plus every PYQ solved. Accuracy first (Kalakota & Whinston, Bharat Bhaskar terminology; IT Act 2000/2008 sections; DPDP Act 2023).

### Layout

```
notes/
  README.md                    index + tier map + study plans
  00_PYQ_Analysis.md           question map, frequency table, tiers, study plans
  01_Overview_CyberLaws.md ... 11_ERP.md   one file per syllabus unit
  99_Last_Minute_Revision.md   1 dense page per unit
  PYQ_Solutions/PYQ_2024-25.md every question of the paper solved
  assets/                      all images (<unit>_<topic>.png, matplotlib ones also .svg)
  assets/mermaid_src/          .mmd sources of rendered Mermaid diagrams
  _build/                      figlib.py (drawing helpers), figs_XX.py (matplotlib figures),
                               build.py (renders Mermaid + checks links), pcfg/mermaid_config
```

### Build commands (Git Bash)

- Matplotlib figures: `cd notes/_build && python figs_XX.py`
- Mermaid: write blocks as `<!-- fig ID | Fig N.M: caption -->` + mermaid fence + `<!-- /fig -->`, then
  `MMDC=<scratchpad>/mmdc/node_modules/.bin/mmdc.cmd python build.py` (mermaid-cli was npm-installed in the session scratchpad with `PUPPETEER_SKIP_DOWNLOAD=1`; it uses installed Chrome via `pcfg.json`). If the scratchpad was wiped, reinstall the same way. `build.py` also reports broken image/anchor links.
- Topic anchors use `<a id="t-...">`; PYQ anchors use `<a id="qN">`.

### Key findings

- Only the 2024-25 paper exists. Group C marks: 7a=8, 7b=7, 9a=2+3, all other parts 5.
- Units 1, 2, 7, 9, 10 = 36% of lecture hours but 85% of marks. ERP (10 L) got 0 marks: flagged 🟠.

### Progress log

- [x] Phase 0: explored folder, read syllabus + paper, tools set up
- [x] Phase 1: `00_PYQ_Analysis.md` + `pyq_frequency.png` + `00_unit_marks_vs_hours.png`
- [x] Unit 01 (cyber law, IT Act sections, DPDP) · [x] Unit 02 (WAP, handheld, infrastructure)
- [x] Unit 03 (models, e-gov) · [x] Unit 04 (e-strategy) · [x] Unit 05 (4 C's, call center)
- [x] Unit 06 (SCM) · [x] Unit 07 (e-payment: SET, e-cash, EFT, risks) · [x] Unit 08 (e-marketing) · [x] Unit 09 (EDI, DES, RSA numeric)
- [x] Unit 10 (firewall, crypto, dsig, X.509, PKI) · [x] Unit 11 (ERP, BPR, DW, modules, vendors, EAI)
- Lesson: Mermaid subgraph `direction TB` is ignored if nodes link across subgraphs; link subgraph-to-subgraph instead. Self-messages in sequence diagrams overlap lifelines; use `Note over X:`.
- Lesson: Mermaid fan-outs wider than ~4 branches render as huge tall/wide images; use a matplotlib card grid instead.
- [x] PYQ_Solutions/PYQ_2024-25.md (31 answer parts; Group C answers 700-800 words)
- [x] 99_Last_Minute_Revision.md, README.md
- [x] build.py check: 0 Mermaid failures, 0 broken image/anchor links; 77 PNGs (35 matplotlib + SVG, 42 Mermaid)
- [ ] PDF export skipped: pandoc not installed (could be done via python-markdown + Chrome --print-to-pdf if asked)
- [x] Single merged file `notes/E-Commerce_ERP_Complete_Notes.md` (regenerate with `python notes/_build/merge.py` after editing any unit file; topic files stay the source)
- Next ideas: add more years' E-Com papers to the folder and redo 00_PYQ_Analysis tiers.
