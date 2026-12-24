---
layout: post
title: "🧪 Lab 48 – Building a Black Box That Refuses to Guess"
date: 2026-10-29
categories: labs
tags:
  - Cybersecurity
  - DataIntegrity
  - Privacy
  - Labs
  - LearningProcess
summary: "After a crash, was that message answered or not? Record it with a seal, an expiry date and a sender, try five ways to cheat, and leave the unclear cases on a tray called “on hold”."
lab: lab
---

After an air accident, people look for the black box. It doesn't fly the plane and it doesn't repair anything. It just knows, reliably, what happened.

On Day 271 I built something like that for Hermes, my AI assistant, for the moment when it crashes with a message in its hand. It wakes up again and finds "Please send the money". Has that been done, or hasn't it?

- *Do it again, to be on the safe side?* Then perhaps the money goes out twice.
- *Throw it away, to be on the safe side?* Then somebody waits for ever.

To choose, you'd have to know what happened. Let's build the thing that knows, and then try to lie to it.

**You need:** Python 3.

## Step 1: The box

Save this as `blackbox.py`:

```python
import hashlib
import hmac
import sqlite3

SEAL_KEY = b"only the box knows this"
VALID_SECONDS = 3600
SPACE = 3


def seal(number, sender, text, time):
    content = repr((number, sender, text, time)).encode()
    return hmac.new(SEAL_KEY, content, hashlib.sha256).hexdigest()


class Box:
    def __init__(self, path):
        self.trusted = {"juri", "anna"}
        self.db = sqlite3.connect(path)
        self.db.execute("""CREATE TABLE IF NOT EXISTS box
            (number INTEGER PRIMARY KEY, sender TEXT, text TEXT, time INTEGER, seal TEXT)""")

    def record(self, number, sender, text, time):
        if sender not in self.trusted:
            return "refused: unknown sender"
        old = self.db.execute("SELECT sender, text FROM box WHERE number = ?", (number,)).fetchone()
        if old:
            return "already here" if old == (sender, text) else "refused: same number, other content"
        if self.db.execute("SELECT count(*) FROM box").fetchone()[0] >= SPACE:
            return "refused: the box is full"
        with self.db:                      # completely, or not at all
            self.db.execute("INSERT INTO box VALUES (?, ?, ?, ?, ?)",
                            (number, sender, text, time, seal(number, sender, text, time)))
        return "recorded"

    def look(self, now):
        for number, sender, text, time, mark in self.db.execute("SELECT * FROM box"):
            if not hmac.compare_digest(mark, seal(number, sender, text, time)):
                yield number, "BROKEN SEAL: don't believe a word"
            elif sender not in self.trusted:
                yield number, f"NO LONGER TRUSTED: {sender}"
            elif now - time > VALID_SECONDS:
                yield number, f"EXPIRED: {text}"
            else:
                yield number, f"ON HOLD, a person must decide: {text}"
```

The **seal** is a fingerprint of the content, made with a secret key. If anyone changes a letter afterwards, the seal doesn't fit any more, and without the key you can't make a new one.

## Step 2: Try to cheat

Save this as `cheat.py`. The times are seconds, beginning at 0:

```python
from blackbox import Box

box = Box("box.db")
print("a message:           ", box.record(1, "juri", "send the money", 0))
print("the same once more:  ", box.record(1, "juri", "send the money", 500))
print("same number, changed:", box.record(1, "juri", "send ALL the money", 0))
print("a stranger:          ", box.record(2, "nobody", "hello", 0))
print("an old question:     ", box.record(3, "anna", "coming to lunch?", 100))
print("a fresh one:         ", box.record(4, "anna", "please call Mum", 5000))
print("one too many:        ", box.record(5, "anna", "and one more", 5000))
```

```bash
python3 cheat.py
```

```text
a message:            recorded
the same once more:   already here
same number, changed: refused: same number, other content
a stranger:           refused: unknown sender
an old question:      recorded
a fresh one:          recorded
one too many:         refused: the box is full
```

The second line has a small trap in it. The same message comes in again, 500 seconds later. Does that make it younger? It mustn't! Otherwise you could keep an old order alive for ever, just by sending it over and over again.

A full box refuses as well. That's unpleasant. But if it threw out the oldest one to make room, a flood of nonsense would be enough to wipe out the evidence.

## Step 3: After the crash

The program ends, and starts again. All it has is the file. It's now second 5,400, an hour and a half after the first message:

```bash
python3 -c "
from blackbox import Box
for number, verdict in Box('box.db').look(now=5400):
    print(number, verdict)
"
```

```text
1 EXPIRED: send the money
3 EXPIRED: coming to lunch?
4 ON HOLD, a person must decide: please call Mum
```

Good! Lunch is over, and nobody sends money because of an old note.

## Step 4: Forge the copy

Somebody gets hold of a copy of the file, and changes the text in it, directly in the database, past our program:

```bash
cp box.db copy.db
python3 -c "
import sqlite3
db = sqlite3.connect('copy.db')
db.execute(\"UPDATE box SET text = 'please send 500 euros to Marco' WHERE number = 4\")
db.commit()
"
python3 -c "
from blackbox import Box
for number, verdict in Box('copy.db').look(now=5400):
    print(number, verdict)
"
```

```text
1 EXPIRED: send the money
3 EXPIRED: coming to lunch?
4 BROKEN SEAL: don't believe a word
```

Marco gets nothing.

And if I've stopped trusting Anna in the meantime? Then her old messages don't count any longer either, although their seal is perfect:

```bash
python3 -c "
from blackbox import Box
box = Box('box.db')
box.trusted.remove('anna')
print(dict(box.look(now=5400))[4])
"
```

```text
NO LONGER TRUSTED: anna
```

*Genuine*, *fresh* and *allowed* are three different questions. A message in the box is a piece of evidence. It's not a permission.

## The button that isn't there

Look through `blackbox.py` once more. There's `record` and there's `look`. There's no `try_again` and no `delete`.

It feels unfinished. A clever program ought to be able to sort that out by itself! But think what it would have to decide. "Coming to lunch?" is worthless after three hours. "Please call Mum" isn't. To know that, you have to know what lunch is.

If something's unclear, the most careful thing a machine can do is to say so, and put it down in front of somebody. *On hold* is a proper decision. It's the only one of the three that you can still take back tomorrow.

## Did it work?

- [ ] Sending it twice didn't make a message younger.
- [ ] The changed copy was found out.
- [ ] Nothing in the box was carried out or thrown away by itself.

## What this lab doesn't cover

- The key is in the program here. Whoever can read the program can make seals. In real life it's kept apart from it.
- If somebody deletes a whole line, no seal is broken. Our box doesn't notice that something's *missing*. How would you do it? (Hint: what if each seal also included the one before?)
- My real box, too, was only a model on the workbench at that point, tested with invented messages. I wrote that at the top of my notes. A good test result has a habit of growing. By evening it's "works", and by Friday it's "is in use".

Every desk could do with a tray like that, for the letters you don't know what to do with. *On hold.* It'd be the most honest object on the desk, and probably the fullest.
