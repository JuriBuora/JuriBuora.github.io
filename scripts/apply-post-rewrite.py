#!/usr/bin/env python3
"""Apply rewritten post bodies to Blog/_posts and the Obsidian mirror, byte-identical.

    apply-post-rewrite.py DRAFT.md ...            drafts named NNN.md
    apply-post-rewrite.py --labs DRAFT.md ...     the same for Labs/_posts

Draft: "T: title", "S: one-sentence summary", "---", then the body. Lines
"<!--run ...-->" are for run-lab-code.py and are left out of the published text.
Date, tags, layout and category are kept from the existing post. Refuses when the
Obsidian note differs from the current post, so an edit made there is never lost.
"""
import json, os, re, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDY = Path.home() / ("Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian Vault/"
                       "z STUDYING/CYBERSECURITY")
PRIVATE = [r"(?<![\d.])(?!10\.211\.|127\.|10\.0\.|192\.168\.|172\.(?:1[6-9]|2\d|3[01])\.|0\.0\.0\.0|255\.255\.|8\.8\.|192\.0\.2\.|198\.51\.100\.|203\.0\.113\.)\d{1,3}(?:\.\d{1,3}){3}(?![\d.])",
           r"(?i)\.ts\.net|@lid|/Users/juribuora|/home/juri\b", r"(?i)\b(girlfriend|aurora|antonella|reika)\b",
           r"\+39|gho_|ghp_|sk-[A-Za-z0-9]{8}", r"(?i)webcheckup|nuntorium", r"[\w.]+@(?:gmail|icloud|outlook)\.\w+"]


def write(path, text):
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".rewrite-")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


def main(files):
    labs = files[:1] == ["--labs"]
    files = files[labs:]
    kind, source, mask = (("lab", "Labs/_posts", "LABS/*/notes/*.md") if labs
                          else ("day", "Blog/_posts", "z DAILY/**/*-day-*.md"))
    LEDGER = ROOT / f"handoff/{'lab' if labs else 'blog'}-rewrite-ledger.json"
    posts = {int(re.search(kind + r"-(\d+)", p.name)[1]): p for p in (ROOT / source).glob("*.md")}
    notes = {}
    for p in STUDY.glob(mask):
        notes.setdefault(p.name, []).append(p)
    ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {"done": []}
    bad = 0
    for f in map(Path, files):
        day = int(f.stem)
        head, body = f.read_text(encoding="utf-8").split("\n---\n", 1)
        body = re.sub(r"^<!--run .*?-->\n+", "", body, flags=re.M | re.S)
        title = re.search(r"^T: (.+)$", head, re.M)[1].strip()
        summary = re.search(r"^S: (.+)$", head, re.M)[1].strip()
        post = posts[day]
        old = post.read_text(encoding="utf-8")
        front = old.split("---", 2)[1]
        mirror = notes.get(post.name, [])
        problems = [m[0] for p in PRIVATE for m in re.finditer(p, title + summary + body)]
        if '"' in title + summary:
            problems.append("double quote in title or summary")
        if len(summary) > 220:
            problems.append(f"summary {len(summary)} > 220")
        if len(mirror) != 1 or mirror[0].read_text(encoding="utf-8") != old:
            problems.append("Obsidian note missing or different")
        if body.count("```") % 2:
            problems.append("unclosed code block")
        if problems:
            bad += 1
            print(f"REFUSED {day}: {problems}")
            continue
        date = re.search(r"^date:.*$", front, re.M)[0].rstrip()
        tags = re.search(r"^tags:.*(?:\n[ \t]+-.*)*", front, re.M)[0].rstrip()
        label = f"🧪 Lab {day:02d} –" if labs else f"📅 Day {day} —"
        new = (f'---\nlayout: post\ntitle: "{label} {title}"\n{date}\n'
               f'categories: {"labs" if labs else "blog"}\n{tags}\nsummary: "{summary}"\n'
               f'{"lab: lab" + chr(10) if labs else ""}---\n\n{body.strip()}\n')
        write(post, new)
        write(mirror[0], new)
        ledger["done"] = sorted(set(ledger["done"]) | {day})
        print(f"ok {day} {len(body.split())} words")
    ledger["remaining"] = len(posts) - len(ledger["done"])
    write(LEDGER, json.dumps(ledger) + "\n")
    print(f"done {len(ledger['done'])} of {len(posts)}")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
