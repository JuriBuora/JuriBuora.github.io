---
layout: post
title: "Shared an AI Agent's Files Through Links That Expire and Notice Tampering"
summary: "When my AI agent finishes a report, someone may need that one file, not my whole disk. I built links that open one file, expire, can be cancelled and refuse to serve a changed file."
date: 2026-07-18
categories: portfolio-material
tags: [Cybersecurity, Integrity, SecureDelivery, Hashing, Authorization]
number: 2
---

My AI agent sometimes produces a file: a report, say, or a PDF. Somebody needs to get it. The lazy way is to give them access to the folder. But then they also have access to everything else that's in it, today and next month.

It's the difference between handing somebody a parcel and handing them the key to the warehouse. I wanted to build the parcel.

## How it works

Each finished file gets its own link. The link has a long random code in it, and that code is good for:

- **one file.** Not the folder, not the logs, not the backups.
- **a limited time.** After that it's dead. The file itself stays where it is.
- **as long as I like it to be.** I can cancel it early.

Two details matter more than they look.

**I don't store the code itself.** I store its *hash*, a fingerprint calculated from it. If somebody stole my database, they'd have a list of fingerprints and not one working link. It's the same reason websites shouldn't store your password.

**The file has a fingerprint too.** It's taken when the job is finished, and taken again at every download. If a single character has changed in between, the two don't match and the download is refused. I'd rather send nothing than send something that isn't what was approved.

## How I tested it

I tried to get in as somebody who shouldn't:

- With a valid link: I got exactly the same file, byte for byte.
- With an invented link, an expired one and a cancelled one: refused, all three.
- With a crash in the middle of sending: the recipient didn't get the file twice.

After this step the project had 219 automatic tests, all passing. They ran on sample files. The links weren't open to the public.

## What I learned

"The link expires" sounds safe, and on its own it isn't. An expiring link to the entire folder is still a link to the entire folder. What makes it safe is a handful of dull answers: to which file, for how long, who can cancel it, and what happens if the file isn't the same any more.

*Built with AI coding tools. I set the requirements and checked the results.*
