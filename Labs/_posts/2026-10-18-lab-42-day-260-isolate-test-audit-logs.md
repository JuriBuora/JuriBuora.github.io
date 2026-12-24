---
layout: post
title: "🧪 Lab 42 – Keeping Pretend Errors Out of a Real Log"
date: 2026-10-18
categories: labs
tags:
  - Cybersecurity
  - Auditability
  - Testing
  - DataIntegrity
  - Observability
  - Labs
  - LearningProcess
summary: "Build a tiny calendar helper, watch its own test write a fake error into the real log, then fix it and break the fix on purpose. Two short Python files, nothing to install."
lab: lab
---

Somewhere in my AI assistant's log there are timeouts that never happened. My own tests put them there, and I only noticed when I read the log and thought that the calendar was broken. (The whole story is in the Day 260 post.)

In this lab you make the same mistake on purpose, in a folder where it can't hurt anybody. Then you repair it, and then you attack your own repair to see if it holds.

**You need:** Python 3 and a new, empty folder. Nothing to install. Don't use the log of a program that you actually depend on.

## The idea in one minute

An **audit log** is a program's diary: what it did, when, and whether it worked. When something goes wrong, that's where you look first.

A **test** is a small piece of code that checks another piece of code. To check how a program copes with trouble, a test fakes the trouble: "act as if the calendar weren't answering".

Put the two together and you have the problem. The trouble is fake, but the diary is real.

## Step 1: Build a helper that keeps a diary

This little program pretends to look in a calendar, and writes one line in `audit.jsonl` each time. Save it as `helper.py`:

```python
import json
from datetime import datetime
from pathlib import Path

LOG = Path(__file__).parent / "audit.jsonl"

def ask_calendar():
    return "10:00 dentist"

def write_down(operation, result):
    line = {"time": datetime.now().isoformat(timespec="seconds"),
            "operation": operation, "result": result}
    with open(LOG, "a") as book:
        book.write(json.dumps(line) + "\n")

def agenda():
    try:
        answer = ask_calendar()
        write_down("agenda", "ok")
        return answer
    except TimeoutError:
        write_down("agenda", "timeout")
        return "The calendar is not answering."

if __name__ == "__main__":
    print(agenda())
```

The interesting part is `agenda()`. If the calendar answers, it writes `ok`. If the calendar takes too long, Python raises a `TimeoutError`, and the helper writes `timeout`.

Run it and look at the diary:

```bash
python3 helper.py
cat audit.jsonl
```

```text
10:00 dentist
{"time": "...", "operation": "agenda", "result": "ok"}
```

One question, one honest line. (Your lines will show the real time where I have put dots.)

## Step 2: Write a test that seems fine

Does the helper really write down a timeout? We can't wait for the calendar to break, so we fake it. Save this as `test_helper.py`:

```python
import json
import unittest
from unittest.mock import patch
import helper

class TestTimeout(unittest.TestCase):
    def test_timeout_is_written_down(self):
        with patch("helper.ask_calendar", side_effect=TimeoutError):
            helper.agenda()
        last = json.loads(helper.LOG.read_text().splitlines()[-1])
        self.assertEqual(last["operation"], "agenda")
        self.assertEqual(last["result"], "timeout")
```

`patch` is a stunt double. While the test runs, it replaces `ask_calendar` with something that always times out. Then the test reads the last line of the diary and checks what it says.

```bash
python3 -m unittest
```

It says `OK`. This is the moment when you would normally go and have a coffee. Look in the diary first:

```text
{"time": "...", "operation": "agenda", "result": "ok"}
{"time": "...", "operation": "agenda", "result": "timeout"}
```

The second line is a lie. No calendar failed. And nothing in that line tells you so: anyone who reads it next month will see a real problem. Run the test ten times and you'll have ten of them.

## Step 3: Give the test its own diary

You could let the test clean up after itself and delete its line. I wouldn't. You would then own a program that deletes lines from the real log, and if it crashed halfway, the fake line would stay.

It's easier never to write there. Save this new version as `test_helper.py`:

```python
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import helper

REAL_LOG = helper.LOG

class TestTimeout(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        drill = patch("helper.LOG", Path(folder.name) / "drill.jsonl")
        self.addCleanup(patch.stopall)
        drill.start()
        self.assertNotEqual(helper.LOG, REAL_LOG, "This is the real log!")

    def test_timeout_is_written_down(self):
        with patch("helper.ask_calendar", side_effect=TimeoutError):
            helper.agenda()
        last = json.loads(helper.LOG.read_text().splitlines()[-1])
        self.assertEqual(last["operation"], "agenda")
        self.assertEqual(last["result"], "timeout")
```

`setUp` runs before each test, and it does three things:

1. It creates a temporary folder, which is deleted when the test ends.
2. It points the helper's diary to a file in that folder.
3. It checks that the diary is *not* the real one. If it is, the test stops there, before it can write anything.

Now count the lines in the real diary, run the test twice, and count again:

```bash
wc -l audit.jsonl
python3 -m unittest
python3 -m unittest
wc -l audit.jsonl
```

Two lines before, two lines after, and both runs say `OK`. The timeout was written down and checked, in a diary that no longer exists.

## Step 4: Now break it

So far we've only seen the repair work on a good day. Let's give it two bad ones.

**Forget to switch diaries.** Put a `#` in front of `drill.start()` and run the test again:

```text
AssertionError: ... : This is the real log!
```

It fails, loudly, and `wc -l` still says two. The check in `setUp` stopped it in time. Remove the `#`.

**Forget to write.** In `helper.py`, replace `write_down("agenda", "timeout")` with `pass`, which means "do nothing". The test fails again, this time with `FileNotFoundError`: it opened the drill diary and there wasn't one. That's good news. We moved the test away from the real log, and it still notices when the helper stops keeping its diary. Put the line back.

## Did it work?

You're done if you can say yes to all four:

- The real diary has the same number of lines before and after the tests.
- The test still proves that a timeout gets written down.
- The test fails if somebody points it at the real diary.
- The test fails if the helper forgets to write.

One thing is left over: the fake line from Step 2 is still in your diary. Here you can delete it, because you know exactly which one it is. In my real log I couldn't be sure which lines were fake, so I left them all, and I know from which date on the log is clean.

## Where else this happens

Anywhere a test can touch something that people later believe: alerts, support tickets, backup reports, sales figures. Before you run a test, ask it one question: *where are you going to write that?*

**What this lab doesn't cover:** we moved one file, used by one program. If a program starts other programs, or sends its log to another machine, each of those needs its own answer to that question.
