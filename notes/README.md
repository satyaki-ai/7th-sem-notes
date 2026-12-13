# E-Commerce & ERP: Exam Notes (MAKAUT B.Tech AIML, Sem 7)

**Paper:** PEC-AIML 702A · 70 marks · 3 hours · Group A 10×1, Group B 3×5, Group C 3×15
**Built from:** the official syllabus (`sem720.pdf`) and the **2024-25 question paper** (the only E-Commerce & ERP paper on file).

📱 **How to read:** open this folder in VS Code and press **Ctrl + Shift + V** for preview (images show). On GitHub or any Markdown viewer, the PNGs display directly; each Mermaid diagram's source is in a collapsible "Mermaid source" box.

![Fig 0.2: marks vs hours](assets/00_unit_marks_vs_hours.png)

---

## Start here

1. 📊 [**00 · PYQ Analysis**](00_PYQ_Analysis.md): every question mapped, frequency table, tiers, 1-day / 3-day / 1-week plans.
2. ✅ [**PYQ 2024-25, fully solved**](PYQ_Solutions/PYQ_2024-25.md): all 31 answer parts, with diagrams.
3. ⚡ [**99 · Last-minute revision**](99_Last_Minute_Revision.md): one block per unit + Group A rapid-fire.

## Units (in syllabus order)

| # | File | Tier | Marks in 2024-25 | Must-draw figures |
|---|---|---|---|---|
| 1 | [Overview, threats, rules & cyber laws](01_Overview_CyberLaws.md) | 🔴 | 23 | Fig 1.2 framework, 1.6 cyber-crime types |
| 2 | [Technologies, Internet/intranet/extranet, WAP, infrastructure](02_Technologies_Networking_WAP.md) | 🔴 | 16 | Fig 2.3 WAP architecture, 2.4 WAP stack, 2.8 infrastructure |
| 3 | [Business models (B2B, B2C, C2B, C2C, e-gov)](03_Business_Models.md) | 🟠 | 2 | Fig 3.2 party models |
| 4 | [E-strategy](04_E-Strategy.md) | 🟠 | 1 | Fig 4.2 strategy cycle |
| 5 | [Four C's (convergence, collaboration, content, call center)](05_Four_Cs.md) | 🔴 (call center) | 6 | Fig 5.6 call center |
| 6 | [Supply chain management](06_Supply_Chain_Management.md) | 🔴 | 6 | Fig 6.2 SC flows, 6.6 SCE framework |
| 7 | [E-payment (cards, SET, e-cheque, e-cash, EFT, risks)](07_E-Payment.md) | 🔴🔴 | **26** | Fig 7.5 dual signature, 7.7 e-cash flow |
| 8 | [E-marketing, home shopping, tele-marketing](08_E-Marketing.md) | 🟠 | 2 | Fig 8.2 channels |
| 9 | [EDI (model, layers, agreement, EDIFACT/X12, DES, RSA)](09_EDI.md) | 🔴 | 15 | Fig 9.2, 9.4 layers, 9.9 RSA |
| 10 | [Risk & security (firewall, crypto, keys, signatures, certificates)](10_Risk_Security.md) | 🔴 | 15 | Fig 10.9 firewall types, 10.10 DMZ, 10.6 digital signature |
| 11 | [ERP (features, BPR, DW, modules, vendors, EAI, future)](11_ERP.md) | 🟠 (10 lecture hours) | 0 | Fig 11.2 ERP wheel, 11.7 EAI |

## Tier map

- 🔴 **Tier 1, the "20%" that carried ~85% of marks:** e-payment (e-cash, SET, EFT, risks) · e-commerce definition & pros/cons · cyber law & regulation · firewall · EDI · WAP/handheld/infrastructure · call center · SCM challenges.
- 🟠 **Tier 2:** business models, e-strategy, e-marketing, **ERP**, **cryptography / digital signature / certificates**.
- 🟢 **Tier 3:** Internet/intranet/extranet, mobile computing, wireless web, e-governance, convergence, collaborative computing, content management, e-logistics, SC portal, SCP/SCE, EDIFACT vs X12, key management, passwords.

## Study plans (details in [00 · PYQ Analysis](00_PYQ_Analysis.md#6-study-plans))

| Time | Plan |
|---|---|
| **1 day** | Units 7 → 10 → 9 → 1 → 2, then call center + SCM, then the revision sheet |
| **3 days** | Day 1: Units 7, 10, 9 · Day 2: Units 1, 2, 5, 6, 3 · Day 3: Unit 11 core + Units 4, 8 + 3-hour mock |
| **1 week** | Two units a day in pairs (1+3, 2+4, 7+8, 9+10, 5+6), Unit 11, then a mock exam |

## Common comparison tables (where to find them)

| Comparison | Location |
|---|---|
| Internet vs intranet vs extranet | [Unit 2](02_Technologies_Networking_WAP.md#t-internet-intranet-extranet) |
| B2B vs B2C (and C2C, C2B) | [Unit 3](03_Business_Models.md#t-party) |
| E-cash vs e-cheque | [Unit 7](07_E-Payment.md#t-ecash) |
| UN/EDIFACT vs ANSI X12 | [Unit 9](09_EDI.md#t-protocols) |
| DES vs RSA | [Unit 9](09_EDI.md#t-rsa) |
| Symmetric vs asymmetric | [Unit 10](10_Risk_Security.md#t-crypto) |
| Digital signature vs digital certificate | [Unit 10](10_Risk_Security.md#t-dcert) |
| SCP vs SCE | [Unit 6](06_Supply_Chain_Management.md#t-scp) |
| SAP vs Oracle vs PeopleSoft vs BAAN vs JD Edwards | [Unit 11](11_ERP.md#t-market) |
| BPR vs TQM | [Unit 11](11_ERP.md#t-bpr) |
| OLTP vs OLAP | [Unit 11](11_ERP.md#t-dw) |

## Folder layout

```
notes/
  README.md  00_PYQ_Analysis.md  01_ ... 11_ unit files  99_Last_Minute_Revision.md
  PYQ_Solutions/PYQ_2024-25.md
  assets/              all images (PNG; matplotlib figures also as SVG)
  assets/mermaid_src/  Mermaid sources (.mmd)
  _build/              scripts that regenerate every image and check links
```

**Rebuild images:** `cd notes/_build && python figs_XX.py` (matplotlib) and `MMDC=<path to mmdc> python build.py` (Mermaid + broken-link check).
