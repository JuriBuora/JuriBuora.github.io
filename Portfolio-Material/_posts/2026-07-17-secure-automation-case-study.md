---
layout: post
title: "Built a Supervisor That Makes an AI Agent Ask Before It Acts"
summary: "An AI agent that can change files needs a boss. I built one that writes every job down, asks me before risky steps and survives a crash. Tested on sample jobs here; the live trial came later."
date: 2026-07-17
categories: portfolio-material
tags: [Cybersecurity, AutomationSecurity, LeastPrivilege, Approvals, Auditability]
number: 1
---

An AI agent is a program that takes a request in plain words and then does things: writes files, changes code, starts and stops services. Mine runs on my own computer. That makes it useful, and it also means that a misunderstood sentence can delete something.

So I built it a supervisor. This is a second program that stands between the agent and anything sensitive, a bit like the person at a building site who has to sign before anybody starts drilling.

## The questions I couldn't answer before

When the agent simply worked away in a chat window, I had no good answer to any of these:

- What exactly did I ask for, and how will I know it's done?
- Which steps should have waited for my yes?
- If I send the same message twice, does it do the job twice?
- If the computer crashes halfway through, what happens to the job?

## What I built

- **A job sheet, written first.** Before the first risky step, the task is saved to a small database: what was asked, what counts as done, what the agent may touch.
- **A sorting step.** Questions go straight through. Anything that creates or changes something becomes a supervised job.
- **Approvals.** Sensitive steps stop and wait for me, and my answer is recorded too.
- **A memory for repeats.** A message that arrives twice doesn't start two jobs, and a notification isn't sent twice after a crash.
- **A side door for me.** I can look at jobs and stop them from the command line or a private page, even if the chat isn't working.

It was all behind a switch that was off by default. Until I flipped it, my normal setup didn't change at all.

## How I tested it

I started a job in one program, closed it, and checked that a completely fresh one could read the job sheet *before* the first change was made. I restarted things in the middle of tasks and looked for duplicates. There were none. At this stage 186 automatic tests passed, and 201 after I had added a backup route.

All of that was with sample jobs. No real work had gone through it yet, and I said so.

## What happened next

The next day I started a live trial, and it was humbling. In 17 days, two different real tasks were finished. On 3 August I switched it off. [The supervisor's own page](https://juribuora.com/workstation/supervisor/) tells that story with all the numbers.

I'm leaving this case study here because the controls did what they were built to do. It's the usefulness that wasn't there.

## What I learned

186 passing tests told me that the brakes worked. They didn't tell me whether the car was going anywhere. These days I measure both.

*Built with AI coding tools. I decided on the rules, the tests and when to stop.*
