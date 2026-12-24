---
layout: post
title: "Restored My Backup on a Second Computer to Prove It Works"
summary: "Most backups are only tested on the day you need them. I encrypted mine, sent it to another machine, brought it back to life there and counted: 2,606 files, 21 tables, 64,977 rows."
date: 2026-09-02
categories: portfolio-material
tags: [Cybersecurity, BackupRecovery, Encryption, SQLite, IncidentResponse, Validation]
number: 7
---

Almost everybody who has lost their data had a backup. It just didn't open.

My personal AI assistant keeps its memory in a database: conversations, tasks, settings. If my laptop falls into the bath, that's gone. So I set up a backup. And then I did what I'd normally have put off until the day of the bath: I restored it.

## A trap at the very beginning

The simplest backup is to copy the database file. I tried it, and the copy was faulty.

The reason is that the database is in use. While my copy is running, the assistant's writing in it. It's like photographing a page while someone is still turning it. The database has a function of its own that produces a clean snapshot, everything from a single moment. I used that, and the snapshot was sound.

## Where it goes

The backup is encrypted and stored on a different computer. Encrypted, because it contains private conversations. Elsewhere, because a backup on the same laptop is in the same bath.

## The rehearsal

I restored everything on the second machine, *not* over the version that was running, and then looked at it:

- 2,606 files read back
- 14 checks, all completed
- 21 tables with 64,977 rows, all readable

There was one warning, about a search index. That's a sort of table of contents the database can rebuild from the real data. I noted it separately, so that "the contents page needs redoing" wasn't mixed up with "pages are missing".

And one thing I was careful *not* to do: start the restored copy. It includes the login for my messaging account. Two assistants with the same login, both answering my friends, would have been a new problem and not a restored one. Before and after, I checked that the running version hadn't been disturbed.

Since then it's been running to a timetable. I tested that one too, as a job started by a timer finds itself in a much emptier environment than one I start by hand.

## What I learned

"Backup completed" means that something's been copied. It doesn't mean you can get it back. The only test for that is getting it back, and it's much more pleasant to do on an ordinary Wednesday with a cup of tea.

The [restore-drill report](https://juribuora.com/report/6/) has the complete procedure.

*Set up with the help of AI tools. I chose what had to be proven.*
