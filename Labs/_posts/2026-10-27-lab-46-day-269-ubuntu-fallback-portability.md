---
layout: post
title: "🧪 Lab 46 – Moving a Tool to Linux and Finding a Phantom on the Guest List"
date: 2026-10-27
categories: labs
tags:
  - Cybersecurity
  - Linux
  - Authorization
  - Labs
  - LearningProcess
summary: "A small script moves from a Mac to a server and brings its habits along. Find the wrong folder it trusts, and the two quotation marks that keep a removed guest on the list."
lab: lab
---

An Italian who moves to England soon notices that he hasn't only brought his suitcase. He's also brought what he considers normal: when dinner is, what counts as coffee.

Programs are no different. On my Mac I had a small tool that controls who my AI assistant may answer on WhatsApp by itself. On Day 269 the assistant had moved to a Linux server, so the tool had to follow. Copy the file, done.

It was a file full of habits. One of them had put a person on the list who doesn't exist. We'll meet them in a minute.

**You need:** a terminal on a Mac or Linux, and Python 3. We play both computers in two folders.

## Step 1: Two homes

`old-home` is the Mac, with a guest list that nobody has looked after since. `new-home` is the server, with the real one:

```bash
mkdir old-home new-home
echo 'GUESTS=1111' > old-home/settings
echo 'GUESTS="4711,4712,4713"' > new-home/settings
```

The numbers are invented. Did you see the quotation marks in the second list? You may write them or leave them out, in files like this one it means the same. At least for programs that know the rule.

## Step 2: The tool with its habits

Save this as `guests1.py`:

```python
import sys
from pathlib import Path

settings = Path("old-home/settings")      # "it's always been there"


def read():
    return settings.read_text().strip().removeprefix("GUESTS=").split(",")


def remove(guest):
    guests = read()
    if guest in guests:
        guests.remove(guest)
        settings.write_text("GUESTS=" + ",".join(guests) + "\n")
    print(guest, "has been removed")


if sys.argv[1] == "list":
    print(read())
else:
    remove(sys.argv[2])
```

```bash
python3 guests1.py list
```

```text
['1111']
```

It works! No error, a neat list. It's just the wrong one, from a home that nobody lives in any more. If the old folder had been missing, we'd have got an error, and that would've been much better. An old, forgotten copy is worse than none.

## Step 3: The phantom

Repair the folder, and look again:

```bash
sed 's/old-home/new-home/' guests1.py > guests2.py
python3 guests2.py list
```

```text
['"4711', '4712', '4713"']
```

Look very closely at the first and the last guest. They've got a quotation mark on their head. Our tool thinks that it's part of the name.

Funny? This is a *guest list*. Let's throw out number 4711:

```bash
python3 guests2.py remove 4711
cat new-home/settings
```

```text
4711 has been removed
GUESTS="4711,4712,4713"
```

"4711 has been removed." And there he is, in the list, as before. The tool looked for `4711`, found only `"4711`, and shrugged. Then it reported success anyway.

Does it matter? How does the *other* program read this file, the one that opens the door? Ask the shell:

```bash
. ./new-home/settings
echo "$GUESTS"
```

```text
4711,4712,4713
```

That one knows the rule about the quotation marks. So for the doorman, 4711 is a welcome guest, while you've got it in writing that he's been removed. Two programs, one file, two opinions.

## Step 4: A tool without habits

Save this as `guests3.py`:

```python
import shlex
import sys
from pathlib import Path

if len(sys.argv) < 3:
    sys.exit("usage: guests3.py HOME list | HOME remove NUMBER")
settings = Path(sys.argv[1]) / "settings"


def read():
    line = shlex.split(settings.read_text())[0]       # reads quotes as the shell does
    guests = line.removeprefix("GUESTS=").split(",")
    strange = [g for g in guests if not g.isdigit()]
    if strange:
        sys.exit(f"STOP: this isn't a number: {strange}")
    return guests


def remove(guest):
    guests = read()
    if guest not in guests:
        sys.exit(f"{guest} wasn't on the list, nothing changed")
    guests.remove(guest)
    settings.write_text('GUESTS="' + ",".join(guests) + '"\n')
    if guest in read():
        sys.exit(f"FAILED: {guest} is still there")
    print(f"{guest} is gone, I looked again. Left: {', '.join(read())}")


if sys.argv[2] == "list":
    print(f"{settings}: {', '.join(read())}")
else:
    remove(sys.argv[3])
```

```bash
python3 guests3.py new-home list
python3 guests3.py new-home remove 4711
python3 guests3.py new-home remove 4711
. ./new-home/settings
echo "$GUESTS"
```

```text
new-home/settings: 4711, 4712, 4713
4711 is gone, I looked again. Left: 4712, 4713
4711 wasn't on the list, nothing changed
4712,4713
```

What's changed:

- **You have to tell it which home.** It has no opinion of its own any more, and it says which file it's reading.
- **It reads the file as everybody else does.** One kind of file, one way of reading. `shlex` is a part of Python that knows the rules of the shell.
- **It looks again.** Only when 4711 is really gone does it say so.
- **It's allowed to say "nothing changed".** The old one was too polite for that.

## Step 5: Break it

Smuggle in a guest who isn't a number:

```bash
echo 'GUESTS="4712,everybody"' > new-home/settings
python3 guests3.py new-home list
```

```text
STOP: this isn't a number: ['everybody']
```

Better to stop than to let "everybody" in.

## The generator in the wrong cellar

I noticed one more habit that day, and it wasn't in the file. If the AI on the internet fails, a smaller one at home steps in. I made the big one fail on purpose, and the substitute took over. Lovely!

Only that the substitute runs on the Mac. I'd moved the assistant to the server so that it doesn't need the Mac any more, and its emergency generator is still in the Mac's cellar. That helps if the *provider* has a problem. It doesn't help if the laptop is in my bag.

A test only shows you what you've tested. So write down next to it what you haven't.

## Did it work?

- [ ] The first tool read the wrong home and didn't complain.
- [ ] The second one reported a success that hadn't happened.
- [ ] The third one says which file it read, and checks its own work.

If a tool has been running somewhere for years without trouble, it needn't be robust. It may just be at home. Everything that it believes happens to be true there, and so nobody sees it.

You only find out what you believed when you're somewhere else. Ask any Italian who's ordered his first coffee abroad.
