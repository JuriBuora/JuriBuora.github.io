---
layout: post
title: "Gave My Smart Home a Button for Sleep Without Giving It the Keys to My Mac"
summary: "My smart home can wake my Mac and send it to sleep. It can't do anything else to it. How I built two buttons with two very different levels of trust, and tried to break in afterwards."
date: 2026-09-05
categories: portfolio-material
tags: [Cybersecurity, LeastPrivilege, DefenseInDepth, NetworkSecurity, HomeAutomation]
number: 8
---

My home runs on Home Assistant, a free program that looks after things such as the lights and the air conditioning. I wanted two more buttons in it: *wake the Mac* and *put the Mac to sleep*.

They look like twins. In terms of security they aren't even related.

## Waking is a doorbell

To wake a computer over the home network, you send it a special signal. No password is needed, and the computer can't do anything with it except wake up. Nobody can do any harm with a doorbell, so this button was quickly built. It only wakes. It holds no key.

## Sleeping needs a key

To send a computer to sleep, you have to give it an order, and for that you need access. A key for this already existed on my little server. Copying it into Home Assistant would have taken five minutes.

But Home Assistant is a big program with lots of add-ons by lots of people. If somebody breaks in there one day, they should find light bulbs. Not a key to my computer.

A few hours earlier, before I'd even started on the second button, I had written in my notes: *do not copy the key into Home Assistant.* I know myself. By the afternoon it was lying there on the table looking very practical.

## The errand boy

Instead I built a tiny service that knows exactly one order: *put the Mac to sleep.* You can't ask it for anything else, or add anything to the order.

- It listens only inside the server itself. The rest of the network can't reach it at all.
- Whoever asks has to know a secret code.
- It doesn't run with administrator rights.
- The code is in a file only the administrator can read, and never turns up in the logs.

## Trying to break in

A test that only shows the button working tells you nothing about the lock. So I tried the wrong things:

- without the code: refused
- with a garbled request: refused
- from another device: couldn't even connect

I searched its logs for the secret code. It wasn't there. Five automatic tests cover the rest, for example what happens if the Mac doesn't answer.

What I hadn't done when I finished was press the button for real. I was working on that Mac at the time. So I wrote "not tested yet" next to it.

## What I learned

Access rarely grows through one big decision. It grows because there's already a key lying there. The most important security step in this project was a sentence in my notes, written before I was tempted.

*Built with AI coding tools. I drew the line between the two buttons.*
