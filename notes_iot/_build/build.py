"""Build step for the notes.

1. Finds every block written as
       <!-- fig ID | Caption -->
       ```mermaid
       ...
       ```
       <!-- /fig -->
   renders the Mermaid code to assets/ID.png (via mmdc + installed Chrome), and
   rewrites the block as: image + caption + collapsible <details> with the source.
   Safe to re-run: blocks already in that form are re-read, not doubled.
2. Checks every image link and every .md link/anchor; reports broken ones.

Usage (IoT notes):  python build.py [--force]      (needs MMDC env var or default path)
"""
import hashlib, os, re, subprocess, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.dirname(HERE)
ASSETS = os.path.join(NOTES, "assets")
SRC = os.path.join(ASSETS, "mermaid_src")
MMDC = os.environ.get("MMDC", "")
PCFG = os.path.join(HERE, "pcfg.json")
MCFG = os.path.join(HERE, "mermaid_config.json")
FORCE = "--force" in sys.argv

BLOCK = re.compile(r"<!-- fig (\S+) \| (.*?) -->\n(.*?)<!-- /fig -->", re.S)
CODE = re.compile(r"```mermaid\n(.*?)```", re.S)


def render(fid, code):
    os.makedirs(SRC, exist_ok=True)
    mmd = os.path.join(SRC, fid + ".mmd")
    png = os.path.join(ASSETS, fid + ".png")
    old = open(mmd, encoding="utf8").read() if os.path.exists(mmd) else None
    if old == code and os.path.exists(png) and not FORCE:
        return True
    open(mmd, "w", encoding="utf8").write(code)
    if not MMDC:
        print("  !! MMDC not set; cannot render", fid); return False
    r = subprocess.run([MMDC, "-p", PCFG, "-c", MCFG, "-i", mmd, "-o", png, "-b", "white",
                        "-s", "2", "-q"], capture_output=True, text=True,
                       shell=MMDC.endswith(".cmd"))
    ok = r.returncode == 0 and os.path.exists(png)
    print(("  rendered " if ok else "  !! FAILED ") + fid, "" if ok else r.stderr[-600:])
    return ok


def process(path):
    text = open(path, encoding="utf8").read()
    rel = os.path.relpath(ASSETS, os.path.dirname(path)).replace("\\", "/")
    fails = []

    def repl(m):
        fid, cap, body = m.group(1), m.group(2).strip(), m.group(3)
        cm = CODE.search(body)
        if not cm:
            fails.append(fid + " (no mermaid code)"); return m.group(0)
        code = cm.group(1)
        if not render(fid, code):
            fails.append(fid)
        return (f"<!-- fig {fid} | {cap} -->\n"
                f"![{cap}]({rel}/{fid}.png)\n\n*{cap}*\n\n"
                f"<details><summary>Mermaid source ({fid})</summary>\n\n"
                f"```mermaid\n{code}```\n\n</details>\n<!-- /fig -->")

    new = BLOCK.sub(repl, text)
    if new != text:
        open(path, "w", encoding="utf8").write(new)
    return fails


def slug(h):
    h = h.strip().lower()
    h = re.sub(r"[^\w\- ]", "", h, flags=re.U)
    return h.replace(" ", "-")


def anchors(path):
    out, seen = set(), {}
    in_code = False
    for line in open(path, encoding="utf8"):
        if line.startswith("```"):
            in_code = not in_code
        if in_code:
            continue
        for a in re.findall(r'<a id="([^"]+)"', line):
            out.add(a)
        m = re.match(r"#{1,6}\s+(.*)", line)
        if m:
            s = slug(m.group(1))
            n = seen.get(s, 0); seen[s] = n + 1
            out.add(s if n == 0 else f"{s}-{n}")
    return out


def check_links(files):
    bad = []
    for f in files:
        d = os.path.dirname(f)
        txt = open(f, encoding="utf8").read()
        txt = re.sub(r"```.*?```", "", txt, flags=re.S)
        targets = [m.group(1) for m in re.finditer(r"!?\[[^\]]*\]\(([^)\s]+)\)", txt)]
        targets += re.findall(r'<img[^>]+src="([^"]+)"', txt)
        for tgt in targets:
            if tgt.startswith(("http", "mailto:")):
                continue
            file, _, anc = tgt.partition("#")
            fp = os.path.normpath(os.path.join(d, file)) if file else f
            if not os.path.exists(fp):
                bad.append(f"{os.path.relpath(f, NOTES)} -> {tgt} (missing file)")
            elif anc and fp.endswith(".md") and anc not in anchors(fp):
                bad.append(f"{os.path.relpath(f, NOTES)} -> {tgt} (missing anchor)")
    return bad


if __name__ == "__main__":
    files = sorted(glob.glob(os.path.join(NOTES, "*.md")) +
                   glob.glob(os.path.join(NOTES, "PYQ_Solutions", "*.md")))
    allfail = []
    for f in files:
        fl = process(f)
        allfail += [f"{os.path.basename(f)}: {x}" for x in fl]
    bad = check_links(files)
    print("\nMermaid failures:", len(allfail)); [print("  ", x) for x in allfail]
    print("Broken links:", len(bad)); [print("  ", x) for x in bad]
    imgs = [p for p in os.listdir(ASSETS) if p.endswith(".png")]
    print("PNG images in assets:", len(imgs))
