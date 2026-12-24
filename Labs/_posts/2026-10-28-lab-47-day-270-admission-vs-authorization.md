---
layout: post
title: "🧪 Lab 47 – Losing a Message Between “Seen” and “Done”"
date: 2026-10-28
categories: labs
tags:
  - Cybersecurity
  - Authorization
  - Audit
  - Labs
  - LearningProcess
summary: "Build a tiny post office, let the program crash at the worst moment, and find a receipt for a message nobody read. Then change the order of two lines and lose nothing."
lab: lab
---

You send a registered letter and get a slip back with a signature. What does it prove?

That somebody signed. Not that the letter was read, and certainly not that anybody's doing anything about it. If you've ever dealt with a public office, you know how long the road is from the slip to the answer.

Hermes, my AI assistant, has slips like that too. On Day 270 I wanted to know what I'm allowed to conclude from them, and gave it an artificial postman. You'll build one too, and then crash the program on purpose.

**You need:** Python 3. No internet, no real messages.

## Step 1: The post office

Many messaging services work like this. You ask, "anything from number 1 on?" You get a batch. The next time you ask, "anything from number 3 on?", and with that you've said *I've got everything before 3, you can throw it away.*

Save this as `postoffice.py`:

```python
import json
from pathlib import Path

shelf = Path("shelf.json")


def fill():
    shelf.write_text(json.dumps({"1": "buy milk", "2": "call Mum"}))


def fetch(start):
    letters = {int(n): t for n, t in json.loads(shelf.read_text()).items() if int(n) >= start}
    shelf.write_text(json.dumps(letters))      # everything before "start" is thrown away
    return letters
```

It isn't being careless. It was told that the letters had arrived.

## Step 2: A program that signs quickly

This one fetches, signs, confirms, and *then* gets to work. If you add the word `crash`, the power goes off just before the work. Save it as `quick.py`:

```python
import sys
from pathlib import Path
from postoffice import fetch

slips, done = Path("slips.txt"), Path("done.txt")
start = 1 + len(slips.read_text().splitlines()) if slips.exists() else 1

letters = fetch(start)
for number, text in letters.items():
    with slips.open("a") as f:
        f.write(f"{number} seen\n")
fetch(start + len(letters))                    # "I've got them all, thank you"

if "crash" in sys.argv:
    sys.exit("*** power cut ***")

for number, text in letters.items():
    with done.open("a") as f:
        f.write(f"{number} {text}\n")
print("done:", list(letters.values()) or "nothing to do")
```

The first run crashes. Then the power's back, and it starts again:

```bash
python3 -c "import postoffice; postoffice.fill()"
python3 quick.py crash
python3 quick.py
cat slips.txt
ls done.txt 2>/dev/null || echo "nothing was ever done"
cat shelf.json
```

```text
*** power cut ***
done: nothing to do
1 seen
2 seen
nothing was ever done
{}
```

Nobody has bought milk, and nobody has called Mum. The post office has thrown the letters away, because we confirmed them. The program doesn't know them any more. And the slips say, in good order: *seen, seen.*

Seen, indeed. That was true.

## Step 3: What does the slip prove?

Take a sheet of paper and make two columns, before you read on. *The slip proves* and *the slip doesn't prove*.

...

It proves that a message with this number was noticed. It doesn't prove that

- it was allowed to come from that sender,
- it was stored anywhere safe,
- anybody did something with it,
- anybody answered.

I'd have assumed all four without a second thought. Nobody had claimed them. The word "receipt" just sounds so finished.

## Step 4: First put it away, then sign

We hardly need any new code. We need a different *order*. First write the letters into our own drawer, then confirm. And in the drawer, note how far we've got. Save this as `careful.py`:

```python
import sqlite3
import sys
from postoffice import fetch

db = sqlite3.connect("drawer.db")
db.execute("CREATE TABLE IF NOT EXISTS letters (number INTEGER PRIMARY KEY, text TEXT, state TEXT)")


def power_cut(moment):
    if moment in sys.argv:
        db.close()
        sys.exit(f"*** power cut {moment} ***")


start = db.execute("SELECT coalesce(max(number), 0) + 1 FROM letters").fetchone()[0]
letters = fetch(start)
power_cut("before-drawer")
with db:                                       # all of them or none of them
    for number, text in letters.items():
        db.execute("INSERT OR IGNORE INTO letters VALUES (?, ?, 'waiting')", (number, text))
power_cut("before-confirm")
fetch(start + len(letters))                    # only now: "thank you"
power_cut("before-work")

for number, text in db.execute("SELECT number, text FROM letters WHERE state = 'waiting'").fetchall():
    print("doing:", text)
    with db:
        db.execute("UPDATE letters SET state = 'done' WHERE number = ?", (number,))
print("states:", db.execute("SELECT number, state FROM letters").fetchall())
```

Now cut the power at three different moments, and start it again each time:

```bash
for moment in before-drawer before-confirm before-work; do
  rm -f drawer.db
  python3 -c "import postoffice; postoffice.fill()"
  python3 careful.py $moment
  python3 careful.py
done
```

```text
*** power cut before-drawer ***
doing: buy milk
doing: call Mum
states: [(1, 'done'), (2, 'done')]
*** power cut before-confirm ***
doing: buy milk
doing: call Mum
states: [(1, 'done'), (2, 'done')]
*** power cut before-work ***
doing: buy milk
doing: call Mum
states: [(1, 'done'), (2, 'done')]
```

Whenever the lights go out, the milk gets bought. Before the drawer, the letters are still at the post office. After it, they're with us. There's no moment any more at which *nobody* has them.

And the word "seen" has gone. There's `waiting` and there's `done`, and you can tell them apart.

## Step 5: The moment that's left

There's one place where I haven't cut the power: between "doing" and "done". There, the milk has been bought, and the book still says *waiting*. After the restart, it's bought again.

With milk that's fine. With "transfer 500 euros" it isn't. No order of the lines gets rid of this moment. For such things, the shop at the other end has to recognise the number of the order and say, "you've already had that one".

## Did it work?

- [ ] The quick version had two slips and not one thing done.
- [ ] The careful one survived three power cuts.
- [ ] You know the one moment in which something can still happen twice.

## What this lab doesn't cover

Our post office is a toy. In my real assistant there may be a safety net that I'd left out of the experiment. So I didn't write "messages are being lost" in my notes. I wrote: *at this point they could be, and the receipt wouldn't tell us.*

Since then I've been reading slips more carefully. "Your request has been received." "Your message has been delivered." They're all true, probably. They just answer a different question from the one you've got.
