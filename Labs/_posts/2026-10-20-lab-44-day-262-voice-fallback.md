---
layout: post
title: "🧪 Lab 44 – Teaching My Assistant to Say “I've Lost My Voice”"
date: 2026-10-20
categories: labs
tags:
  - Cybersecurity
  - Availability
  - FailSafe
  - Labs
  - LearningProcess
summary: "The part that speaks is on another computer, and that one is sometimes off. Ask before you start, write if you may, leave nothing running, and never tick “spoken” for something written."
lab: lab
---

You ask somebody a question. They take a breath, open their mouth, and nothing comes out. You wait. Politely, at first.

My AI assistant was in danger of doing this. It lives on a small server that's always on. But its *voice*, the program that turns text into spoken messages, runs on my Mac, which has the necessary horsepower. When I close the lid of the Mac, I've got an assistant with a brain and no vocal cords.

On Day 262 I taught it what to do then. We'll do the same with a voice made of cardboard.

**You need:** Python 3 on a Mac or Linux.

## Step 1: A voice that needs a Mac

Our voice "speaks" for as long as the Mac is on. If the Mac is off, it waits, and waits. A file named `mac-is-on` is the switch. Save this as `voice.py`:

```python
import sys
import time
from pathlib import Path

while not Path("mac-is-on").exists():
    time.sleep(0.2)
Path("message.audio").write_text("la la " + sys.argv[1])
```

## Step 2: The first version, the optimistic one

Save this as `reply1.py`:

```python
import subprocess
import sys

subprocess.Popen([sys.executable, "voice.py", "Hello Anna!"],
                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("spoken: Hello Anna!")
```

The Mac is off (we haven't made the file). Run it, and then look for the audio:

```bash
python3 reply1.py
ls message.audio 2>/dev/null || echo "there's no audio"
pgrep -f "[v]oice.py Hello" > /dev/null && echo "somebody's still trying to speak"
```

```text
spoken: Hello Anna!
there's no audio
somebody's still trying to speak
```

(`pgrep` looks for running programs. The square brackets are an old trick, so that the search doesn't find itself.)

Three lines, three problems. It claims that it has spoken. There's nothing to hear. And in the background sits a program that will wait until the end of the world. Do that a hundred times and you've got a hundred of them.

The mistake is in the bookkeeping. A program that's been *started* has produced nothing yet. The taxi's been ordered, but nobody's at the station.

Free the poor thing:

```bash
pkill -f "[v]oice.py Hello"
```

## Step 3: Ask first

Now the good version. Save it as `reply2.py`:

```python
import subprocess
import sys
import time
from pathlib import Path

AUDIO = Path("message.audio")


def voice_is_there():
    return Path("mac-is-on").exists()


def reply(text, may_write, seconds=2):
    if not voice_is_there():
        return instead(text, may_write, "the voice isn't there")
    AUDIO.unlink(missing_ok=True)
    try:
        subprocess.run([sys.executable, "voice.py", text], timeout=seconds, check=True)
    except subprocess.TimeoutExpired:
        return instead(text, may_write, "the voice took too long")
    except subprocess.CalledProcessError:
        return instead(text, may_write, "the voice broke down")
    if not AUDIO.exists():
        return instead(text, may_write, "the voice made no sound")
    return f"SPOKEN: {text}"


def instead(text, may_write, why):
    if may_write:
        return f"WRITTEN, because {why}: {text}"
    return f"NOT SENT, because {why}"


if __name__ == "__main__":
    start = time.time()
    print(reply("Hello Anna!", may_write=True))
    print(reply("Happy birthday song", may_write=False))
    print("that took", round(time.time() - start), "seconds")
```

With the Mac off, and then with the Mac on:

```bash
python3 reply2.py
touch mac-is-on
python3 reply2.py
```

```text
WRITTEN, because the voice isn't there: Hello Anna!
NOT SENT, because the voice isn't there
that took 0 seconds
SPOKEN: Hello Anna!
SPOKEN: Happy birthday song
that took 0 seconds
```

It's called **fail fast**. It sounds pessimistic, but it's a kindness. A "no" at once leaves you time to do something else. A "no" after two minutes has cost you two minutes, and you'd been hoping.

There are two kinds of "instead", because it depends on the message. "Hello Anna" can be written. A birthday song in writing is just sad, so it'd rather not send that, and it tells me.

## Step 4: Close the lid in the middle

The nastiest case: we ask, the voice says "here!", and *then* the Mac goes off. To play that, we make the question lie:

```bash
rm mac-is-on
python3 -c "
import reply2
reply2.voice_is_there = lambda: True
print(reply2.reply('Hello Anna!', may_write=True))
"
pgrep -f "[v]oice.py Hello" > /dev/null || echo "nobody's left running"
```

```text
WRITTEN, because the voice took too long: Hello Anna!
nobody's left running
```

After two seconds it gives up, clears away the voice program (`subprocess.run` does that for us when the time is up), and writes. So asking first doesn't replace the time limit. You need both, because between the question and the answer somebody can always close a lid.

## Step 5: Read your own records

Suppose that your assistant has done this for a week, and you look into its book. With the first version you'd have seen:

```sh
spoken  spoken  spoken  spoken  spoken  spoken  spoken
```

With the second one:

```sh
SPOKEN  SPOKEN  WRITTEN  WRITTEN  WRITTEN  WRITTEN  WRITTEN
```

It's been hoarse since Wednesday! That's something I'd like to know.

This is where many well-meant emergency solutions go wrong. They work so smoothly that nobody notices the emergency. People have been driving on the spare wheel for two years, and it's going splendidly.

## Did it work?

- [ ] The first version said "spoken" and there was nothing to hear.
- [ ] The second one never says SPOKEN if there's no audio.
- [ ] After every failure, nobody is left running.

## What this lab doesn't cover

`message.audio` exists, so we say SPOKEN. Whether there's a voice on it or two seconds of noise, we didn't check. And even a perfect file hasn't been *listened to* yet. Strictly, the entry should say "audio made", and "delivered" only when the messaging service has confirmed it.

What I like about the result is its manner. It doesn't croak its way through the evening. It holds up a sign: *lost my voice, I'll write it down for you.*

Then you know where you stand. You might even bring it some tea.
