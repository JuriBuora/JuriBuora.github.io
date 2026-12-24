---
layout: post
title: "🧪 Lab 45 – Giving Every Errand Its Own Key"
date: 2026-10-21
categories: labs
tags:
  - Cybersecurity
  - Authorization
  - Telegram
  - Labs
  - LearningProcess
summary: "Two chat channels under one roof, and a reply that goes out through the wrong one. Replace the shared key hook with a small keyring per task, then learn why shouting “stop” twice breaks things."
lab: lab
---

Many homes have a hook by the door with *all* the keys on it. Cellar, bicycle, grandmother's flat. If you go out, you take the bunch. That's practical, until somebody takes out the rubbish with grandma's flat in their pocket.

Hermes, my AI assistant, had a hook like that. It talks through Telegram and through WhatsApp. Both parts run in one program, and when one of them needed to know where to send a reply, it looked at the hook: *what's hanging here at the moment? I'll take that.*

I noticed it on Day 263. Let's build the hook, take the wrong key, and then do it properly.

**You need:** Python 3. "Sending" here means printing a line. Nobody gets a message.

## Step 1: The hook

Save this as `hook.py`:

```python
import asyncio

current = {}                       # the hook by the door


def send(text):
    print(f"[{current['channel']}] to {current['chat']}: {text}")


async def errand(channel, chat, text, takes):
    current["channel"], current["chat"] = channel, chat
    await asyncio.sleep(takes)     # the work takes a moment
    send(text)


async def main():
    await asyncio.gather(
        errand("telegram", "juri", "Your report for the tax office", takes=0.2),
        errand("whatsapp", "football group", "See you on Sunday!", takes=0.1),
    )

asyncio.run(main())
```

Each errand notes down where the answer has to go, works for a while, and answers. Taken one by one, that's correct. (`asyncio` lets a program do several things at the same time. While one errand waits, the other gets on with it.)

```bash
python3 hook.py
```

```text
[whatsapp] to football group: See you on Sunday!
[whatsapp] to football group: Your report for the tax office
```

Oh dear. My tax report is in the football group.

Nobody broke in, and there's no error. While the Telegram errand was working, the other one hung its key on the hook. And the first one took what was hanging there.

"But it's all the same program" isn't an answer to the question whether it's *allowed* to do that.

## Step 2: A keyring for each errand

Now every errand gets a small package at the start: this is your channel, this is your chat. It never looks anywhere else. Save this as `keyring.py`:

```python
import asyncio
from dataclasses import dataclass

ALLOWED = {("telegram", "juri"), ("whatsapp", "football group")}


@dataclass(frozen=True)
class Keyring:
    channel: str
    chat: str

    def __post_init__(self):
        if (self.channel, self.chat) not in ALLOWED:
            raise PermissionError(f"no way to {self.channel}/{self.chat}")

    def send(self, text):
        print(f"[{self.channel}] to {self.chat}: {text}")


async def errand(keys, text, takes):
    await asyncio.sleep(takes)
    keys.send(text)


async def main():
    await asyncio.gather(
        errand(Keyring("telegram", "juri"), "Your report for the tax office", takes=0.2),
        errand(Keyring("whatsapp", "football group"), "See you on Sunday!", takes=0.1),
    )
    for channel, chat in (("whatsapp", "juri"), ("", "juri"), ("pigeon", "grandma")):
        try:
            await errand(Keyring(channel, chat), "hello?", takes=0)
        except PermissionError as error:
            print("refused before anything happened:", error)

if __name__ == "__main__":
    asyncio.run(main())
```

```bash
python3 keyring.py
```

```text
[whatsapp] to football group: See you on Sunday!
[telegram] to juri: Your report for the tax office
refused before anything happened: no way to whatsapp/juri
refused before anything happened: no way to /juri
refused before anything happened: no way to pigeon/grandma
```

Three things make the difference:

- **The keyring belongs to the errand.** There's no hook any more that somebody else could change.
- **It's sealed.** `frozen=True` means that nobody can swap a key later on.
- **If something's missing, it stops.** Look at the second refusal: no channel was given. The old version would've said "I expect they mean the usual one", and the usual one was WhatsApp.

In technical language, how far a permission reaches is called its **scope**. I used to think that you give permission and that's that. But a permission without a limit is like that bunch of keys. It's always bigger than what it was for.

## Step 3: The door that closed too early

The hardest mistake of that day was somewhere else. While an errand is running, its door is locked, so that no other errand gets in between. At the end it tidies up and unlocks. But what if it's *cancelled* halfway?

My code shouted "stop!". If it took too long, it shouted "stop!" again. Save this as `stop.py`:

```python
import asyncio
import sys


async def errand(door):
    door["locked"] = True
    try:
        await asyncio.sleep(10)        # a long errand
    finally:
        await asyncio.sleep(0.2)       # tidying up takes a moment
        door["locked"] = False


async def main(patient):
    door = {}
    task = asyncio.create_task(errand(door))
    await asyncio.sleep(0.1)
    task.cancel()                      # "stop!"
    if not patient:
        await asyncio.sleep(0.1)
        task.cancel()                  # "STOP, I said!"
    await asyncio.wait([task])         # wait until it has really left
    print("the door is", "still locked, for ever" if door["locked"] else "open again")

asyncio.run(main(patient=sys.argv[1] == "patient"))
```

```bash
python3 stop.py impatient
python3 stop.py patient
```

```text
the door is still locked, for ever
the door is open again
```

After the first "stop!" the errand did the right thing. It was already tidying up! The second shout interrupted the *tidying*, and the line that would've unlocked the door was never reached.

So the solution was the opposite of what I'd have done by instinct. Don't shout louder. **Wait.**

Everybody who has ever hurried a child putting on its shoes knows this principle.

## Did it work?

- [ ] The tax report went to the football group, and you know why.
- [ ] With keyrings, both messages arrived where they belong.
- [ ] An errand without a channel was refused, not guessed.
- [ ] The door opened again when you were patient.

## What this lab doesn't cover

What if the tidying itself gets stuck? Then waiting for ever isn't clever either. A real program waits patiently for a fixed time, and after that it reports the door as *stuck*. It doesn't quietly call it open.

And everything here was tried with invented messages, as it was with my real one. So I can say that the limits hold in the tests.

It looks less cosy now, with several hooks. But whoever takes out the rubbish has the key to the rubbish.
