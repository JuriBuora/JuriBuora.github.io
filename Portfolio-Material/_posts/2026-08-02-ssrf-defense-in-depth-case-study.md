---
layout: post
title: "Built a Guard for My AI's Web Browser, Then Found Two Ways Past It"
summary: "My AI agent can read web pages, so a web page could trick it into opening private ones. I built a guard, attacked my own work, and found two holes that all the passing tests had missed."
date: 2026-08-02
categories: portfolio-material
tags: [Cybersecurity, SSRF, DNSRebinding, AppSec, IndependentReview]
number: 5
---

I built a tool that lets an AI agent open a web page and quote from it. You give it an address and it goes there.

That last sentence is the problem. My computer can reach places that a stranger on the internet can't: my router's settings page, for instance, or a service that only listens inside my own machine. If a stranger can choose the address, my helpful tool walks there on their behalf and reads the page out to them. This is called **server-side request forgery**, or SSRF. It's a con trick: you can't get into the building, so you ask someone who works there to fetch you something.

## The guard

Before the tool opens anything, the guard looks up which computer the address really leads to, and refuses if it's a private one. It has to check the *real* destination, because a perfectly harmless-looking name can point to a private address.

It checks again at every redirect, when a page says "I've moved, go over there". And every decision is written down.

All the tests passed. Then I had the guard reviewed as if I'd never seen it before, with one instruction: get past it.

## Hole number one: asking twice

The guard looked up the address, found it harmless and gave the all-clear. A moment later the browser looked up the same address *again*, by itself. Nothing guaranteed that it would get the same answer.

An attacker who runs their own address book can give a harmless answer the first time and a private one the second. It's like checking somebody's ID at the door, after which they swap with their brother in the corridor.

**The fix:** the browser is now told exactly which address was checked, and can't look it up itself.

## Hole number two: the one who didn't need asking

The check was built into the step where a name is turned into a number. But an address can also be *written* as a number from the start. Then there's nothing to look up, that step is skipped, and the check inside it never ran. The guard was standing at a door nobody had to use.

**The fix:** numbers are checked too, before anything is opened.

## Proof

I didn't believe either of them until I had seen it. Both were carried out for real, against a real browser and a small web server on my own machine, *before* I repaired anything. Afterwards the same attacks were blocked, and three new tests make sure it stays that way: 158 out of 158.

I also checked that the repair hadn't broken anything else. Web pages with expired or false certificates are still refused.

Later rounds of review found more. The [full vulnerability report](https://juribuora.com/report/4/) covers five findings, and what's still untested.

## What I learned

Both holes were hiding behind the same sentence: "that has already been checked earlier." When I read that in my own notes now, I go and look at when, by whom, and what's happened since.

And 155 passing tests hadn't seen either of them. The tests and the code had been written with the same idea in mind, so they had the same blind spot.

*Built and reviewed with AI tools. The reviewer always started without knowing what the builder had assumed.*
