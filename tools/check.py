"""Check links and build the single merged file for one notes folder.
Usage: python tools/check.py notes_cloud "Cloud Computing"
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.join(ROOT, sys.argv[1])
NAME = sys.argv[2]
OUT = os.path.join(NOTES, NAME.replace(" ", "_").replace("&", "and") + "_Complete_Notes.md")


def slug(h):
    return re.sub(r"[^\w\- ]", "", h.strip().lower(), flags=re.U).replace(" ", "-")


def rel(p):
    return os.path.relpath(p, NOTES).replace("\\", "/")


files = [f for f in glob.glob(os.path.join(NOTES, "*.md")) if f != OUT and not f.endswith("_Complete_Notes.md")]
files += glob.glob(os.path.join(NOTES, "PYQ_Solutions", "*.md"))
order = sorted((rel(f) for f in files), key=lambda r: ("" if r == "README.md" else "zz" + r if "/" in r else r))


def anchors(path):
    out, seen = set(), {}
    for line in open(path, encoding="utf8"):
        out.update(re.findall(r'<a id="([^"]+)"', line))
        m = re.match(r"#{1,6}\s+(.*)", line)
        if m:
            s = slug(m.group(1)); n = seen.get(s, 0); seen[s] = n + 1
            out.add(s if n == 0 else f"{s}-{n}")
    return out


bad, used = [], set()
for f in files:
    for m in re.finditer(r'\]\(([^)\s]+)\)|src="([^"]+)"', re.sub(r"```.*?```", "", open(f, encoding="utf8").read(), flags=re.S)):
        t = m.group(1) or m.group(2)
        if t.startswith(("http", "mailto:")):
            continue
        file, _, anc = t.partition("#")
        fp = os.path.normpath(os.path.join(os.path.dirname(f), file)) if file else f
        if not os.path.exists(fp) and fp != OUT:
            bad.append(f"{rel(f)} -> {t} (missing file)")
        elif anc and fp.endswith(".md") and anc not in anchors(fp):
            bad.append(f"{rel(f)} -> {t} (missing anchor)")
        if fp.endswith(".png"):
            used.add(os.path.basename(fp))
unused = sorted(set(os.listdir(os.path.join(NOTES, "assets"))) - used)


def prefix(r):
    b = os.path.basename(r)
    return "readme" if b == "README.md" else ("paper" if "/" in r else "u" + b[:2])


parts, toc = [], []
for r in order:
    text = open(os.path.join(NOTES, r), encoding="utf8").read()
    p = prefix(r)
    text = re.sub(r'<a id="([^"]+)"></a>', lambda m: f'<a id="{p}-{m.group(1)}"></a>', text)
    text = text.replace("](../assets/", "](assets/").replace('src="../assets/', 'src="assets/')

    def fix(m, r=r, p=p):
        t = m.group(2)
        if t.startswith(("http", "mailto:")) or "assets/" in t:
            return m.group(0)
        file, _, anc = t.partition("#")
        tgt = os.path.normpath(os.path.join(os.path.dirname(r), file)).replace("\\", "/") if file else r
        if tgt not in order:
            return m.group(0)
        return f"{m.group(1)}(#{prefix(tgt)}-{anc or 'start'})"

    text = re.sub(r"((?<!!)\[[^\]]*\])\(([^)\s]+)\)", fix, text)
    first = re.search(r"^#\s+(.*)$", text, re.M)
    toc.append(f"- [{first.group(1) if first else r}](#{p}-start)")
    parts.append(f'<a id="{p}-start"></a>\n\n{text.strip()}\n')

open(OUT, "w", encoding="utf8", newline="\n").write(
    f"# {NAME}: Complete Notes (single file)\n\nAll the notes of this subject in one document.\n\n## Contents\n\n"
    + "\n".join(toc) + "\n\n---\n\n" + "\n\n---\n\n".join(parts))
print(f"{sys.argv[1]}: {len(files)} files, {len(used)} images used, broken links: {len(bad)}, unused images: {unused}")
for b in bad:
    print("  ", b)
