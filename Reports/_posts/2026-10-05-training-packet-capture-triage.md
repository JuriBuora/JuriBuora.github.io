---
layout: post
title: "Training Report: What a 200-Packet Network Recording Shows, and What It Doesn’t"
summary: "A short analyst report on a practice network recording. It shows an SSH connection between two computers. It doesn’t show whether anyone did anything wrong, and the report says what to check next."
date: 2026-10-05
categories: reports
tags: [Cybersecurity, Reports, Wireshark, PacketAnalysis, NetworkSecurity, IncidentResponse, Evidence]
number: 10
---

## Summary in plain language

I was given a recording of network traffic, `sample.pcap`, as part of my cybersecurity course, and looked at it in Wireshark, a program for reading such recordings. It shows two computers connected by SSH, the usual way to log in to a machine from a distance.

That's all it shows. **There's no evidence in it of a break-in**, and none that rules one out. To find out more, you'd need the login records of the two computers.

This was a training exercise with a prepared file. No live network, real company or real person was involved.

| Item | Detail |
| --- | --- |
| What I looked at | One supplied recording, 200 packets |
| Main observation | An SSH connection between two computers |
| Security finding | None. The recording can't answer that question |
| Next step | Compare with the login records |

## What I saw

1. The file contains 200 packets, the small pieces in which data travels over a network.
2. Some of them belong to SSH.
3. I opened one of these and read it layer by layer: which devices on the local network, which internet addresses, which ports (the numbered doors of a computer), and then the SSH part itself.
4. Below that, Wireshark shows the raw bytes, so anyone can check its reading against the original.

## What I make of it

It looks like an ordinary SSH connection. System administrators use dozens of those every day. It's worth a second look only if one of these is true: nobody was supposed to be working at that time, the two computers shouldn't know each other, or the account belongs to somebody who has left.

The recording doesn't say anything about any of this.

## What I can't tell from it

- who owns the two computers
- whether the connection was allowed
- what was done in it, since SSH is encrypted
- whether anything happened before or after the recording

## What I'd check next

In this order, and with permission:

1. **The login records** on the computer that was contacted. Who logged in, and did it work the first time?
2. **The owner** of that account. Were they working then?
3. **The list of devices.** What are these two machines for?
4. **The clocks.** If they're a few minutes apart, the recording and the login records won't fit together, and you'd be looking for a burglar who's only a time difference.
5. **The traffic around it.** Did one of the two computers contact many others shortly before?

Every answer goes into the timeline, with a note of where it came from.

## Lessons

- **"SSH" is an observation. "Attack" is a claim.** There's a lot of work between the two.
- **A report without a finding is still useful** if the next person knows where to continue.
- **Write down the packet number.** Then nobody has to believe you, they can look.

## Limits of this report

I worked from a file supplied by the course and from what Wireshark displayed. I didn't make the recording myself, so I can't say what's missing from it.
