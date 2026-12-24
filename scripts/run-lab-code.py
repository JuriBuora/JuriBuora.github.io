#!/usr/bin/env python3
"""Run the code printed in a lab draft and compare it with the printed output.

    run-lab-code.py [--docker IMAGE] [-v] DRAFT.md ...

In order, inside one new folder:
  a code block after "... as `name`:"       is saved as that file
  ```bash                                   is run
  ```text                                   every line must appear in the output so far of the
                                            last bash block ("..." stands for anything)
  <!--run COMMAND-->                        is run, but is not published
Blocks marked ```sh, or with no language, are neither run nor checked.
"""
import re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BLOCK = re.compile(r"^<!--run (?P<hidden>.*?)-->$|^```(?P<lang>\w*)\n(?P<code>.*?)^```$", re.M | re.S)


def check(draft, image, verbose):
    text = draft.read_text(encoding="utf-8")
    folder = Path(tempfile.mkdtemp(prefix=f"lab-{draft.stem}-"))
    box = None
    if image:
        box = subprocess.run(["docker", "run", "-d", "--rm", image, "sleep", "900"],
                             check=True, capture_output=True, text=True).stdout.strip()
    where = "/tmp" if box else str(folder)

    def run(code):
        nonlocal where
        shell = ["docker", "exec", "-i", "-w", where, box, "bash"] if box else ["bash"]
        out = subprocess.run(shell, input="exec 2>&1; umask 002\n" + code + "\necho \"@@$PWD\"\n", cwd=None if box else where, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60).stdout
        out, _, there = out.rpartition("@@")
        where = there.strip() or where
        if verbose:
            print(f"$ {code.strip()}\n{out}")
        return out

    output, runs, matched, bad, end = "", 0, 0, [], 0
    for m in BLOCK.finditer(text):
        before = text[end:m.start()].strip().split("\n")[-1]
        end = m.end()
        if m["hidden"]:
            output = run(m["hidden"])
            continue
        name = re.search(r"\bas `([^`]+)`[^`]*:$", before)
        if name and m["lang"] != "bash":
            if box:
                subprocess.run(["docker", "exec", "-i", "-w", where, box, "bash", "-c", f"umask 002; cat > {name[1]}"], input=m["code"],
                               text=True, stdout=subprocess.DEVNULL, check=True)
            else:
                (Path(where) / name[1]).write_text(m["code"])
        elif m["lang"] == "bash":
            output, runs = run(m["code"]), runs + 1
        elif m["lang"] == "text":
            for line in filter(None, map(str.strip, m["code"].splitlines())):
                want = r"\s+".join(re.escape(w).replace(r"\.\.\.", ".*") for w in line.split())
                if re.search(want, output):
                    matched += 1
                else:
                    bad.append(line)
        elif m["lang"] in ("python", "c", "sql"):
            bad.append(f"block never saved: {m['code'][:50]!r}")
    if box:
        subprocess.run(["docker", "kill", box], capture_output=True)
    print("\n".join([f"{'FAIL' if bad else 'ok'} {draft.stem}: {runs} blocks run, {matched} output lines matched"]
                    + [f"   not in the output: {line}" for line in bad]))
    return bool(bad)


if __name__ == "__main__":
    args, image, verbose = sys.argv[1:], None, False
    if args[:1] == ["--docker"]:
        image, args = args[1], args[2:]
    if args[:1] == ["-v"]:
        verbose, args = True, args[1:]
    with ThreadPoolExecutor(1 if verbose else 4) as pool:
        sys.exit(max(pool.map(lambda a: check(Path(a), image, verbose), args)))
