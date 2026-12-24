---
layout: post
title: "Threat-Modelled a Sneaker Marketplace App Before It Exists (PASTA Training Exercise)"
slug: "pasta-threat-model-sneaker-marketplace"
date: 2026-10-01
categories: portfolio-material
number: 10
tags:
  - cybersecurity
  - threat-modeling
  - pasta
  - application-security
  - sql-injection
  - authentication
  - api-security
  - data-protection
status: "complete"
portfolio: true
lab_type: "threat-model"
summary: "A fictional app where people buy and sell sneakers. I went through it the way an attacker would, in the seven steps of the PASTA method: what's worth stealing, how to get it, how to stop it."
---

It's much cheaper to move a door while the house is still a drawing. Threat modelling is the same idea for software: you look for the ways in *before* it's built.

For this training exercise I got a fictional mobile app, a marketplace for sneakers. People open an account, offer shoes, buy shoes, send each other messages, rate the sellers and pay. My task was to go through it with **PASTA**. That stands for *Process for Attack Simulation and Threat Analysis*, and has seven steps. No real app was tested or attacked.

## Step 1: What's this for, and what mustn't go wrong?

You don't begin with the hackers, but with the business. The app has three promises to keep: buying and selling is easy, personal details stay private, and payments arrive where they should.

This tells you what's worth protecting: accounts, customer details, the listings and the money.

## Step 2: What's it made of?

A mobile app, a server it talks to, a database, encryption, and an outside company that handles the payments.

I'd look at the **database** first, as that's where everything valuable is lying in one place: users, sellers, orders.

One detail in the description caught my eye. It mentioned SHA-256, a way of turning data into a fingerprint. That's fine for checking whether a file has been changed. For storing *passwords* it's a poor choice, because it's fast, and an attacker who has stolen the list can try out billions of guesses. For passwords there are methods that are slow on purpose: Argon2id, scrypt and bcrypt.

## Step 3: Where does the information travel?

```text
Buyer  →  Mobile app  →  Server  →  Database
                           ↓
                    Payment company
```

The interesting places are the arrows. Each time information is passed on, somebody has to decide whether to believe it. Is this search text just a search text? Does this order really belong to this user? Most break-ins happen at an arrow where nobody asked.

## Step 4: Who'd want what?

I picked out two threats as the most important.

- **SQL injection.** The attacker types a piece of database command into a search box. If the app isn't careful, the database carries it out.
- **Account takeover.** People use the same password everywhere. If it was stolen from some other website, robots try it here too. A hijacked seller account is especially useful: you change the bank details and wait for the money.

## Step 5: What would make it possible?

A threat is what somebody wants to do. A **vulnerability** is the open window that lets them.

For the first threat, the window's a query that glues the user's text straight into the command:

```sql
SELECT * FROM users
WHERE username = '$username'
AND password = '$password';
```

Whatever's typed in becomes part of the command. For the second one, it's unlimited login attempts, no second proof at login, and a server that doesn't check whose order you're looking at. If I change order number 1001 to 1002 in the address, I shouldn't get to see somebody else's shoes.

## Step 6: How would it go, from start to finish?

**The search box.** The attacker finds a field, tries a piece of database command, the app builds it in, and the database answers with things it should have kept to itself.

**The stolen password.** The attacker buys a list, a robot tries it out, nobody stops it after the hundredth attempt, one password fits. From then on they *are* the seller.

It helps me to tell it as a story. You can then see at which sentence you could have interrupted.

## Step 7: What do we do about it?

| Risk | How likely | How bad | What helps most |
| --- | --- | --- | --- |
| SQL injection | Medium | High | Prepared queries, which treat what users type as text and never as a command; a database account that's only allowed to do the necessary |
| Stolen passwords tried out | High | High | A second proof at login, a limit on attempts, slow password hashing |
| Seeing other people's data | Medium | High | The *server* checks on every request whether it's yours |
| Leaked customer or card data | Medium | High | Encryption, and leaving card numbers with the payment company |

The ratings are my estimates for an app that doesn't exist. In a real company I'd need its logs, its plans and its people.

## And if it happens anyway?

Prevention fails sometimes, so I also wrote down what the app should record, and what ought to make somebody sit up:

- hundreds of failed logins from one address
- one account being tried from many different places
- database errors straight after a strange search
- somebody logging in and changing the bank details within the next minute

None of these is proof. All of them are a good reason to have a look.

## What I'd still need for a real app

A list of everything the server can be asked for, the permissions in the database, how the app stores things on the phone, which outside software it uses, and which laws apply. And then somebody with permission to actually try it.

## What I learned

I used to mix up two pairs of words. *Threat* and *vulnerability*: the burglar and the open window. *Authentication* and *authorisation*: who you are, and what you're allowed to do. The app can get the first one perfectly right and still show you a stranger's order.

And I'd never expected that the first step in thinking like an attacker would be to ask how the company earns its money. It's a sensible question. The attacker asks it as well.

*Done as part of my cybersecurity training, and taken further than the original exercise asked for.*
