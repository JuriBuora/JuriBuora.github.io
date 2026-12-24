---
layout: post
title: "Someone Switched Off My Mac by WhatsApp. I Closed the Door They Came Through"
summary: "A WhatsApp message made my computer shut down, and nothing could tell me why. I couldn't name the exact cause, so I found the path that allowed it, locked it, and logged every attempt since."
date: 2026-08-18
categories: portfolio-material
tags: [Cybersecurity, AccessControl, DefaultDeny, Authentication, ChangeManagement]
number: 6
---

In August my Mac switched itself off. A WhatsApp message had arrived, and then the computer was gone.

Some background. I run a personal AI assistant that can do things on my computer, and one of them is switching it off, which is handy when I'm not sitting at it. The same assistant also answers some of my WhatsApp chats. These two abilities should never have been able to meet.

## The suspect with the alibi

The obvious suspect was the assistant itself. I went through the logs, and it had an alibi: at the time of the shutdown it hadn't produced a single word of its answer, and hadn't used any tool. It wasn't that.

I'd have liked to finish this paragraph with the culprit. I never found it. Nothing had written down who had called the shutdown command.

So I changed the question. Not "who did it?" but "**how was it possible at all?**" That one had an answer: a small program which passes messages to the AI model was treating a WhatsApp chat as though it had the same rights as me at my desk.

## What I changed

1. **Closed the path.** The program in the middle no longer gives WhatsApp chats that ability. This was the real repair.
2. **A guest list for the shutdown.** The shutdown script now wants to know who's calling. If the caller isn't on the list, or doesn't say, the answer's no.
3. **A visitors' book.** Every attempt is recorded with the whole chain of programs behind it. If it ever happens again, I'll have a name.
4. **Repaired the shutdown itself.** One of its steps had failed every time it was tried, three out of three, and nobody had noticed. Others waited only 20 seconds and then began closing programs by force. They now wait 45 to 60 seconds, and look to see whether it's done.

**What's still open:** somebody who's already logged in to my Mac could go round my script and use the system's own shutdown command. Closing that needs a further step that I haven't taken.

## The day after

This is the part I tell people about. The next day I merged two versions of the project that had drifted 70 changes apart. Both repairs were in only one of them. The *other* was the one I'd have installed from, and there the hole was still wide open. One routine update and the problem would have been back, along with my firm belief that I'd fixed it.

I went through it file by file and then checked, in the merged version, that the lock was really there. 788 tests passed.

## What I learned

"It's fixed" and "the fix is installed" are two different sentences. I now check the second one separately.

And if something can't be undone, "no" has to be the normal answer. My computer should need a reason to switch off, not a reason to stay on.

There's a more formal [incident report](https://juribuora.com/report/5/) with the timeline.

*Investigated with the help of AI tools. I decided what to lock and what to leave open.*
