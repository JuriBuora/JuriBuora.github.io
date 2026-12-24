---
layout: post
title: "🧪 Lab 49 – Checking the Guest List Twice"
date: 2026-11-09
categories: labs
tags:
  - Cybersecurity
  - Telegram
  - Authorization
  - InputValidation
  - Labs
  - LearningProcess
summary: "A message waits in a queue, and while it waits its permission is taken away. Build the queue, get past the forgetful doorman, repair it, then sabotage the repair to test the test."
lab: lab
---

A nightclub, a very long queue. At ten the doorman checks your name against the list and tells you to wait. At eleven the owner crosses your name off. At midnight you reach the door.

Do you get in?

If the doorman looks at the list again: no. If he only remembers that you were fine at ten, you're already at the bar.

Hermes, my AI assistant, has a queue like that. If a message arrives while it's busy, the message has to wait. On Day 277 I made sure that it's the first kind of doorman. Now it's your turn.

**You need:** Python 3.

## Step 1: The doorman with the good memory

Save this as `club1.py`:

```python
from collections import deque

guests = {"anna", "marco"}
queue = deque()


def arrive(name, wish):
    if name in guests:                 # checked here...
        queue.append((name, wish))


def work():
    while queue:
        name, wish = queue.popleft()
        print(f"{name}: {wish}, done")   # ...and used here


arrive("anna", "what's in the calendar?")
arrive("marco", "send me all the notes")
arrive("stranger", "let me in")
guests.remove("marco")                 # it's eleven o'clock
work()
```

```bash
python3 club1.py
```

```text
anna: what's in the calendar?, done
marco: send me all the notes, done
```

The stranger didn't get in. But Marco was crossed off, and he got all the notes anyway. His message still carried its old "yes", like a ticket for a concert that's been cancelled.

This has a name: **time of check to time of use**. You check something, you wait, and then you use the answer although it's gone off.

A queue looks like the most harmless part of a program. It's a line. Nothing happens in a line! That's the problem. Nothing happens in there, and outside the world goes on.

## Step 2: The doorman who looks again

Save this as `club2.py`:

```python
from collections import deque


class Club:
    def __init__(self, guests):
        self.guests = set(guests)
        self.door = 1                      # which door is open at the moment
        self.queue = deque()
        self.done = []
        self.refused = []

    def arrive(self, name, wish):
        if name in self.guests:
            self.queue.append((name, wish, self.door))

    def new_door(self):
        self.door += 1                     # after a restart, for example

    def reason_to_refuse(self, name, door):
        if name not in self.guests:
            return "isn't on the list any more"
        if door != self.door:
            return "came in through an old door"
        return None

    def work(self):
        waiting = deque()
        while self.queue:
            name, wish, door = self.queue[0]           # look first
            reason = self.reason_to_refuse(name, door)
            if reason:
                self.refused.append((name, reason))
                waiting.append(self.queue[0])          # keep it for a person
            else:
                self.done.append((name, wish))
            self.queue.popleft()                       # only then take it out
        self.queue = waiting
```

There are three ideas in there.

**The check is right next to the deed.** The list is read again at the last moment.

**There's a second question: which door did you come in by?** If the program has been restarted, or its receiving part has been replaced, old messages come from a time that nobody can vouch for any more.

**Whoever's refused doesn't disappear.** The easy way to write a queue is "take the next one, then decide". But then it's already been taken out. If you refuse it now, it's gone, and nobody will ever know that it existed. So look first, take later, and put the refused ones back where a person can find them.

## Step 3: Four evenings

Save this as `test_club.py`:

```python
from club2 import Club


def evening(what_happens):
    club = Club({"anna", "marco"})
    club.arrive("anna", "calendar")
    club.arrive("marco", "notes")
    what_happens(club)
    club.work()
    return club


def test(name, ok):
    print("ok  " if ok else "FAIL", name)
    return ok


quiet = evening(lambda c: None)
crossed = evening(lambda c: c.guests.discard("marco"))
restart = evening(lambda c: c.new_door())

results = [
    test("a quiet evening: both are served",
         [n for n, _ in quiet.done] == ["anna", "marco"]),
    test("crossed off while waiting: not served",
         [n for n, _ in crossed.done] == ["anna"]),
    test("came through an old door: not served",
         restart.done == []),
    test("nobody who's refused disappears",
         len(crossed.queue) == 1 and len(restart.queue) == 2),
]
raise SystemExit(0 if all(results) else 1)
```

```bash
python3 test_club.py
```

```text
ok   a quiet evening: both are served
ok   crossed off while waiting: not served
ok   came through an old door: not served
ok   nobody who's refused disappears
```

Don't skip the first one. A doorman who lets *nobody* in passes the other three without any trouble.

## Step 4: Sabotage

Four times ok. Do I believe it? A guard who's never met a burglar is only a man in a uniform.

So we make three broken copies. In each one, something's missing: the look at the list, the look at the door, and the keeping. The test should notice every single one:

```bash
mkdir a b c
sed "s/if name not in self.guests:/if False:/" club2.py > a/club2.py
sed "s/if door != self.door:/if False:/" club2.py > b/club2.py
sed "s/waiting.append(self.queue\[0\])/pass/" club2.py > c/club2.py
for copy in a b c; do
  cp test_club.py $copy/
  echo "sabotage $copy:"
  python3 $copy/test_club.py | grep FAIL
done
```

```text
sabotage a:
FAIL crossed off while waiting: not served
FAIL nobody who's refused disappears
sabotage b:
FAIL came through an old door: not served
FAIL nobody who's refused disappears
sabotage c:
FAIL nobody who's refused disappears
```

All three were caught. That's the result you want. If you take out a lock and the alarm stays quiet, the alarm was decoration.

## Did it work?

- [ ] Marco got the notes in the first version, and didn't in the second.
- [ ] His message is still there, for you to look at.
- [ ] The test noticed each of the three sabotages.

## What this lab doesn't cover

There's still a gap, only a much smaller one. If I cross Marco off *while* his wish is being carried out, it's too late. For long jobs you'd have to check again halfway.

And it was a rehearsal, here as with my real one that day. The messages were invented, and nothing was sent. It showed that the door works, not yet that it's been built into my house.

You'll find the same mistake in places that are much more serious than a nightclub. Somebody leaves the company at noon, and a report that they'd planned in the morning still goes out at six, with full access. A website checks who you are when you log in, and then not again for three weeks.

If you ever investigate something like that, don't stop at "was this person allowed to?" Ask: "allowed *when*?"

My assistant used to be a doorman with a good memory. Now it has a worse one, and looks at the list every time. It's a much better doorman.
