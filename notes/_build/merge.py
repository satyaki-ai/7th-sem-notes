"""Merge all E-Commerce & ERP notes into one file (originals untouched).
Only link targets are rewritten so they still work inside one document:
  - file.md#id  -> #<prefix>-id     (anchors made unique per source file)
  - file.md     -> #<file start anchor>
  - ../assets/  -> assets/
"""
import os, re

NOTES = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ["README.md", "00_PYQ_Analysis.md", "01_Overview_CyberLaws.md",
         "02_Technologies_Networking_WAP.md", "03_Business_Models.md", "04_E-Strategy.md",
         "05_Four_Cs.md", "06_Supply_Chain_Management.md", "07_E-Payment.md",
         "08_E-Marketing.md", "09_EDI.md", "10_Risk_Security.md", "11_ERP.md",
         "99_Last_Minute_Revision.md", "PYQ_Solutions/PYQ_2024-25.md"]
OUT = os.path.join(NOTES, "E-Commerce_ERP_Complete_Notes.md")


def prefix(f):
    b = os.path.basename(f)
    return "readme" if b == "README.md" else ("pyq" if b.startswith("PYQ") else "u" + b[:2])


def slug(h):
    h = re.sub(r"[^\w\- ]", "", h.strip().lower(), flags=re.U)
    return h.replace(" ", "-")


def resolve(src, target):
    """Map a link target written in file `src` to an in-document anchor (or None to keep)."""
    if target.startswith(("http", "mailto:")) or "assets/" in target:
        return None
    file, _, anc = target.partition("#")
    if file:
        fp = os.path.normpath(os.path.join(os.path.dirname(src), file)).replace("\\", "/")
        if fp not in ORDER:
            return None
    else:
        fp = src
    p = prefix(fp)
    return f"#{p}-{anc}" if anc else f"#{p}-start"


parts = []
toc = []
for f in ORDER:
    text = open(os.path.join(NOTES, f), encoding="utf8").read()
    p = prefix(f)
    # explicit anchors
    text = re.sub(r'<a id="([^"]+)"></a>', lambda m: f'<a id="{p}-{m.group(1)}"></a>', text)
    # give every heading an explicit prefixed anchor matching its old slug (for #slug links)
    out, in_code, seen = [], False, {}
    for line in text.split("\n"):
        if line.startswith("```"):
            in_code = not in_code
        m = None if in_code else re.match(r"(#{1,6})\s+(.*)", line)
        if m:
            sl = slug(m.group(2)); k = seen.get(sl, 0); seen[sl] = k + 1
            out.append(f'<a id="{p}-{sl if k == 0 else f"{sl}-{k}"}"></a>')
        out.append(line)
    text = "\n".join(out)
    # image paths from PYQ_Solutions
    text = text.replace("](../assets/", "](assets/").replace('src="../assets/', 'src="assets/')
    # links (skip images: they start with '!')
    def fix(m):
        new = resolve(f, m.group(2))
        return m.group(0) if new is None else f"{m.group(1)}({new})"
    text = re.sub(r"((?<!!)\[[^\]]*\])\(([^)\s]+)\)", fix, text)
    first = re.search(r"^#\s+(.*)$", text, re.M)
    toc.append(f"- [{first.group(1) if first else f}](#{p}-start)")
    parts.append(f'<a id="{p}-start"></a>\n\n{text.strip()}\n')

header = ("# E-Commerce & ERP: Complete Notes (single file)\n\n"
          "All notes merged in one document, in this order: index, PYQ analysis, Units 1–11, "
          "last-minute revision, solved 2024-25 paper. The separate topic files are unchanged.\n\n"
          "## Contents\n\n" + "\n".join(toc) + "\n")
open(OUT, "w", encoding="utf8").write(header + "\n\n---\n\n" + "\n\n---\n\n".join(parts))
print("wrote", OUT)
