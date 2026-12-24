---
layout: post
title: "Stopped an AI Agent from Saying “Done” Without Proof"
summary: "AI agents like to report success. I built checks that want to see the changed file and the test results first. The checker said no 36 times before it accepted a result."
date: 2026-07-21
categories: portfolio-material
tags: [Cybersecurity, FailClosed, Verification, Automation, Integrity]
number: 3
---

If a program crashes, you know about it. It's the job that reports "all done" and isn't that costs you a week.

I run AI agents that attempt real work on code and documents on my own computer. They're cheerful, and they're good at writing summaries. A summary that says a bug has been fixed looks just the same whether or not it has been.

So I made a rule for the program that supervises them: **nobody gets to say "done" without showing something.**

## What counts as proof

For a code change, three things have to be there: a file that has really changed, tests that have really been run, and a result that fits what was asked. If one is missing, the job has failed. It isn't "probably fine".

A few other rules came out of real annoyances:

- **Explaining isn't fixing.** An agent that describes the repair beautifully and changes nothing doesn't pass.
- **Everyone gets their own copy.** Each job works in a separate copy of the project. If it fails, the copy is thrown away and nothing else has been touched. Only checked work is merged.
- **Every change has a name on it:** which job, which agent, when.
- **New decision rules watch before they act.** When I change how jobs are handed out, the new version first runs next to the old one and only writes down what it *would* have done. I compare, and then I decide.

## Did it work?

An audit of the checker itself turned up **five** different ways to register a success without proof. I closed each one and gave it a test, so that it stays closed.

In one run it turned down **36 results in a row** and accepted number 37. That sounds like a stubborn program, and it's my favourite number in this project. A checker that never says no isn't checking.

It was wrong as well. For a while it raised false alarms, because it was looking at files that had nothing to do with the job. I narrowed it down to the job's own files, and then tested it with an old, really broken case to make sure that it could still catch one.

And when I practised undoing a change by following my own instructions, a step was missing. I'd read that document several times. It read very convincingly.

## What I learned

The most useful question I know for reviewing anything is: "How could this be lying to me?" Not out of malice. It's just that a green tick is easy to produce, and somebody has to ask what's behind it.

*Built with AI coding tools. I decided what counts as proof.*
