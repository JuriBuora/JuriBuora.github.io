---
layout: post
title: "🧪 Lab 43 – Making a Backup That Beeps When It Gets Old"
date: 2026-10-19
categories: labs
tags:
  - Cybersecurity
  - Backups
  - Integrity
  - Labs
  - LearningProcess
summary: "A copy that stopped weeks ago looks just like a fresh one. Give each copy a receipt, check its age and a few samples, and make every kind of failure say its own name."
lab: lab
---

There's a kind of clock that's worse than a broken one: a clock that has stopped at a plausible time. If it says three in the middle of the night, you notice. If it stopped at twenty past four and you look at half past, you believe it, and you miss your train.

Backups are like that. I keep a second copy of my AI assistant's most important files in the cloud. The folders are there and have the right names. Whether it's from this morning or from March, you can't see.

So on Day 261 I built something that looks for me. Let's do it with five files.

**You need:** Python 3 on a Mac or Linux.

## Step 1: Something to lose

```bash
mkdir important
for n in 1 2 3 4 5; do echo "chapter $n of my novel" > important/chapter$n.txt; done
ls important
```

```text
chapter1.txt
chapter2.txt
chapter3.txt
chapter4.txt
chapter5.txt
```

## Step 2: Copy, and write a receipt

Save this as `backup.py`. At the end, and *only* at the end, it writes a receipt: when it was, and what was copied, with a fingerprint of every file:

```python
import hashlib
import json
import shutil
import time
from pathlib import Path

source, copy = Path("important"), Path("copy")
copy.mkdir(exist_ok=True)

files = {}
for path in sorted(source.iterdir()):
    try:
        shutil.copy2(path, copy / path.name)
        files[path.name] = hashlib.sha256((copy / path.name).read_bytes()).hexdigest()
    except OSError as error:
        raise SystemExit(f"FAILED at {path.name}: {error.strerror}")

receipt = {"finished": time.time(), "files": files}
(copy / "receipt.json").write_text(json.dumps(receipt))
print("copied", len(files), "files")
```

```bash
python3 backup.py
```

```text
copied 5 files
```

## Step 3: The guard

How do you check a copy? I had two ideas at first, and both were bad.

*Look whether the folder is there.* That's quick and proves nothing. The stopped clock is hanging on the wall as well.

*Compare everything.* That's certain. But with many files it takes ages, and it means that the guard reads through all my private things on every round.

So we take the middle: look at the age of the receipt, and compare a few files. Save this as `guard.py`:

```python
import hashlib
import json
import sys
import time
from pathlib import Path

MAX_HOURS = 24
SAMPLE = ["chapter1.txt", "chapter5.txt"]
copy = Path("copy")


def check():
    try:
        receipt = json.loads((copy / "receipt.json").read_text())
    except FileNotFoundError:
        return "NO COPY: the place or the receipt is missing"
    except ValueError:
        return "UNREADABLE: the receipt is damaged"
    hours = (time.time() - receipt["finished"]) / 3600
    if hours > MAX_HOURS:
        return f"TOO OLD: the last good copy is {hours / 24:.0f} days old"
    for name in SAMPLE:
        try:
            now = hashlib.sha256((copy / name).read_bytes()).hexdigest()
        except OSError as error:
            return f"UNREADABLE: {name}: {error.strerror}"
        if now != receipt["files"].get(name):
            return f"DAMAGED: {name} isn't what was copied"
    return (f"FRESH: {hours:.0f} hours old, {len(SAMPLE)} of "
            f"{len(receipt['files'])} files compared")


result = check()
print(result)
sys.exit(0 if result.startswith("FRESH") else 1)
```

```bash
python3 guard.py
```

```text
FRESH: 0 hours old, 2 of 5 files compared
```

Look at the end of that sentence. *2 of 5 files compared.* It's a sample, and it says so. I don't want to read a "fine" one day and think it meant everything.

## Step 4: Now make it beep

Let's stop the clock. We pretend that the backup last ran nine days ago:

```bash
python3 -c "
import json, time
r = json.load(open('copy/receipt.json'))
r['finished'] = time.time() - 9 * 24 * 3600
json.dump(r, open('copy/receipt.json', 'w'))
"
ls copy | head -3
python3 guard.py
```

```text
chapter1.txt
chapter2.txt
chapter3.txt
TOO OLD: the last good copy is 9 days old
```

The folder looks exactly as it did before. Only the guard noticed.

Three more accidents. A damaged file, a locked file, and a disk that isn't there:

```bash
python3 backup.py
echo "oops" > copy/chapter5.txt
python3 guard.py
python3 backup.py
chmod 000 copy/chapter5.txt
python3 guard.py
chmod 644 copy/chapter5.txt
mv copy somewhere-else
python3 guard.py
```

```text
copied 5 files
DAMAGED: chapter5.txt isn't what was copied
copied 5 files
UNREADABLE: chapter5.txt: Permission denied
NO COPY: the place or the receipt is missing
```

## Why so many words?

My old program had one message for all of this: *backup failed.* Thank you! And now?

Each cause has its own cure. If it's too old, find out why the timer isn't running. If permission is missing, change it. If the disk's gone, look for the cable. The program *knew* which one it was, because the operating system tells it. (`error.strerror` is exactly that.) It just hadn't thought it worth mentioning.

If you ring a plumber and say "it's broken", he'll bring everything he owns. If you say "it's dripping under the sink, on the left", he'll bring one part.

## Break it

The guard looks at chapters 1 and 5. So damage chapter 3:

```bash
mv somewhere-else copy
python3 backup.py
echo "oops" > copy/chapter3.txt
python3 guard.py
```

```text
copied 5 files
FRESH: 0 hours old, 2 of 5 files compared
```

It didn't see it. It couldn't, and it told us so. How would you improve that? One idea is to choose different files at random on every round (`random.sample`). After a few days, everything has had its turn.

## Did it work?

- [ ] The old copy looked just like a fresh one, and the guard could tell them apart.
- [ ] Each accident had its own message.
- [ ] You found an accident that the guard misses.

## What this lab doesn't cover

Two things. This proves that the copy is *alive*. It doesn't prove that you could bring everything back from it. For that you have to do it, once, on an empty machine. (Lab 20 does it with a database.)

And who guards the guard? If it doesn't run, it doesn't beep. It should be on a different computer from the backup, or send you a short "all fresh" from time to time, so that you notice when that stops coming.

Smoke alarms beep when the battery is getting low. Maddeningly, always at night, every forty seconds. I used to curse that. Today I'd say that whoever came up with it had understood something.
