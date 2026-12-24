---
layout: post
title: "Read a Network Recording in Wireshark and Wrote It Up for the Next Analyst"
slug: "wireshark-packet-triage-case-study"
date: 2026-10-05
categories: portfolio-material
number: 11
tags:
  - cybersecurity
  - wireshark
  - packet-analysis
  - network-security
  - incident-response
  - evidence
status: "training-complete"
portfolio: true
lab_type: "network-triage"
summary: "A training exercise: 200 lines of recorded network traffic, and a colleague who needs to know what matters. I wrote down what I saw, what I think it means, and what the recording can't tell me."
---

Computers talk to each other in small packets, and you can record them. **Wireshark** is the program that lets you read the recording. For my Google Cybersecurity Certificate I was given one, `sample.pcap`, and I decided to treat it as if I had to hand it over to a colleague at the end of a shift.

It was a prepared practice file, not a real incident.

## Two hundred lines, and now?

The first time you open such a file you see a table with hundreds of lines in cheerful colours, and you understand nothing. The trick is to choose *one* line and look at it properly.

I took one that belonged to **SSH**, which is the way to log in to a computer from a distance and control it. Wireshark opens a packet like a set of nested envelopes: the outer one says which device on the local network it's going to, the next has the internet addresses, the next the connection, and innermost is the SSH conversation itself. That part's encrypted. You see *that* they're talking, not what about.

## Three drawers

It's very easy at this point to write "suspicious login found". So I sorted everything I had into three drawers:

- **What I saw.** A packet with these envelopes, and port 22, the usual door for SSH.
- **What I make of it.** These two computers had an SSH connection.
- **What I don't know.** Whether that person was allowed to. Whom the computers belong to. Whether anybody meant any harm.

The third drawer was the fullest. The recording shows that somebody came through the door. It doesn't show whether it was the burglar or the caretaker.

## What I handed over

A short note: the name of the file, the number of the packet, the time, who with whom, which port, and what was happening shortly before and after. In addition, the two questions somebody should follow up: what do the login records say, and whose machine is that?

With that, a colleague can find the same line in a minute and carry on. They don't have to believe me. They can look.

## What I learned

The program is honest. It says "SSH". It's the person in front of it who's tempted to turn that into "attack", because it makes a better story.

I've since found that the sentence "the recording can't tell us that" is one of the most useful in a report. It tells the next person exactly where to continue.

The [full write-up](https://juribuora.com/report/10/) is among my reports.
