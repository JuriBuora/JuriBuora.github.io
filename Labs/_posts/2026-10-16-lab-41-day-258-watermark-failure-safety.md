---
layout: post
title: "🧪 Lab 41 – Telling “No Post” from “I Couldn't Open the Letterbox”"
date: 2026-10-16
categories: labs
tags:
  - Cybersecurity
  - DataIntegrity
  - SecureAutomation
  - Testing
  - Labs
  - LearningProcess
summary: "A program loses fourteen messages and reports a quiet day. Build it in Python, watch it happen, then teach it to keep its bookmark, try again, and give up out loud."
lab: lab
---

"Any post?"

"No."

Behind that "no" there are two very different stories. Either somebody went to the letterbox and it was empty, or somebody couldn't find the key.

I had a program that said "no" to both. It reads messages, and an AI looks for appointments in them. One day the AI returned nothing at all, three times in a row, and my program moved on, quite content. Fourteen messages were never looked at. I told the story on Day 256. Now you're going to lose some messages too, invented ones.

**You need:** Python 3.

## Step 1: The program with one kind of nothing

So that it doesn't read anything twice, the program has a **bookmark**: *I've got as far as here.* Save this as `reader1.py`:

```python
import json

messages = {1: "pizza on Friday", 2: "ok", 3: "dentist on Monday"}


def ai(texts, broken):
    if broken:
        return ""                                   # it fails and says nothing
    return json.dumps([t for t in texts if " on " in t])


def run(bookmark, broken):
    new = [n for n in messages if n > bookmark]
    if not new:
        return bookmark, "nothing new"
    try:
        found = json.loads(ai([messages[n] for n in new], broken))
    except ValueError:
        found = []                                  # looks reasonable, doesn't it?
    return max(new), f"found: {found}"


bookmark = 0
for day, broken in (("Monday", True), ("Tuesday", False)):
    bookmark, result = run(bookmark, broken)
    print(f"{day:8} {result:14} bookmark: {bookmark}")
```

```bash
python3 reader1.py
```

```text
Monday   found: []      bookmark: 3
Tuesday  nothing new    bookmark: 3
```

On Monday the AI was broken. On Tuesday it was fine again. But the pizza and the dentist are *behind* the bookmark now, and nobody will ever look at them again.

And from outside? Two quiet days. Nothing red, no error.

The line `found = []` did it. It turns "I couldn't read it" into "I read it, and there was nothing there". And then the bookmark moves on. It seems like housekeeping, but it's the strongest sentence that this program can say: *everything before this point has been dealt with.*

## Step 2: Two kinds of nothing

So if reading fails, the bookmark has to stay where it is. Shall we just do that?

There's a trap. What if there's a message in the pile that makes the AI fail *every* time? Then the program stands in front of it for ever, and everything new piles up behind it. We'd have swapped three lost messages for all future ones.

So it needs a limit. Save this as `reader2.py`:

```python
import json

MAX_TRIES = 3


class Reader:
    def __init__(self, ai):
        self.ai, self.bookmark, self.failed, self.found = ai, 0, 0, []

    def run(self, messages):
        new = [n for n in messages if n > self.bookmark]
        if not new:
            return "nothing new"
        try:
            found = json.loads(self.ai([messages[n] for n in new]))
        except ValueError:
            self.failed += 1
            if self.failed < MAX_TRIES:
                return f"COULD NOT READ {len(new)} messages, try {self.failed} of {MAX_TRIES}"
            self.failed, self.bookmark = 0, max(new)
            return f"GIVING UP on messages {min(new)} to {max(new)}, please look yourself"
        self.failed, self.bookmark = 0, max(new)
        self.found += found
        return f"read {len(new)} messages, found {found}"
```

Three ways out, and each has its own sentence. It worked: move the bookmark. It failed: leave the bookmark, count, try again later. It's failed three times: move on, *but say so*.

## Step 3: A bad day, and a poisoned one

Save this as `week.py`:

```python
import json
from reader2 import Reader


def ai(texts):
    if ai.broken or any("%%%" in t for t in texts):
        return ""
    return json.dumps([t for t in texts if " on " in t])


ai.broken = True
messages = {1: "pizza on Friday", 2: "ok", 3: "dentist on Monday"}
reader = Reader(ai)
print("Monday   ", reader.run(messages))
ai.broken = False
print("Tuesday  ", reader.run(messages))
print("Tuesday  ", reader.run(messages))

messages[4] = "%%% something that no AI can digest %%%"
for day in ("Wednesday", "Thursday ", "Friday   "):
    print(day, reader.run(messages))
messages[5] = "cinema on Sunday"
print("Saturday ", reader.run(messages))
```

```bash
python3 week.py
```

```text
Monday    COULD NOT READ 3 messages, try 1 of 3
Tuesday   read 3 messages, found ['pizza on Friday', 'dentist on Monday']
Tuesday   nothing new
Wednesday COULD NOT READ 1 messages, try 1 of 3
Thursday  COULD NOT READ 1 messages, try 2 of 3
Friday    GIVING UP on messages 4 to 4, please look yourself
Saturday  read 1 messages, found ['cinema on Sunday']
```

On Tuesday it catches up, and the pizza is saved. On Friday it gives up on the indigestible message, and on Saturday life goes on.

The first version gave up as well. The difference is that this one *tells you*.

## Step 4: Does the test test anything?

I like to check this. Take the repair out again, and see if you'd notice. In this copy, the program moves the bookmark even after the first failure:

```bash
mkdir sabotage
sed 's/MAX_TRIES = 3/MAX_TRIES = 1/' reader2.py > sabotage/reader2.py
cp week.py sabotage/
python3 sabotage/week.py | head -2
```

```text
Monday    GIVING UP on messages 1 to 3, please look yourself
Tuesday   nothing new
```

There it is again, the lost pizza. If the output had been the same as before, our test would've been a very pretty decoration.

## Did it work?

- [ ] The first version lost two appointments and reported nothing.
- [ ] The second one found them a day later.
- [ ] One bad message couldn't stop the good ones for ever.

## What this lab doesn't cover

If a new message arrives while the program is failing, it lands in the same pile, and "giving up" then covers that one as well. It'd be better to try the messages one at a time after the third failure, so that only the bad one gets left behind. That's a good evening's exercise.

And our reader forgets everything when it's switched off. A real one has to store its bookmark, and the counter with it.

Since then I've been seeing the two kinds of nothing everywhere. The virus scanner that says "no threats found": did it look at all the files, or could it not open half of them?

"No news is good news" is a comforting saying. I'd add something to it: *if somebody's been to the letterbox.* So ask about the key.
