---
layout: post
title: "Let My Always-On Server Wake My Laptop, With House Rules About Ringing the Bell"
slug: "workstation-on-demand-case-study"
summary: "My small server never sleeps, but the heavy work needs my laptop, which does. The server may now wake it: one caller at a time, three tries an hour, and a clear answer when nobody opens."
date: 2026-11-25
categories: portfolio-material
number: 15
tags: [Automation, Concurrency, Reliability, StateManagement, Verification]
portfolio: true
---

My AI assistant lives on a small server that's always on and isn't very strong. For the heavy work, such as running an AI model of my own or producing speech, it needs my laptop. The laptop is strong, and asleep as often as possible.

One morning I sent the assistant a job and got this back: `Mac delegation connection failed`. I looked for a broken connection. There wasn't one. The laptop had gone to sleep a few minutes before, and nobody had knocked.

## House rules for the doorbell

Waking a computer over the network is easy. The difficulty is several programs doing it at the same time, over and over. So there's now one shared bell with a few rules:

- **One caller at a time.** If somebody's already ringing, the others wait, though not for ever.
- **A pause of 30 seconds** between two attempts.
- **Three attempts an hour at most, for everyone together.** Failed ones count as well. If each program had its own three, the laptop would never get any sleep.
- **A switch** with which I can turn off the whole thing.

First of all it looks to see whether the laptop's awake anyway. In that case it doesn't ring, and the check costs 0.11 seconds.

And if I'm only asking how a job is getting on, or cancelling one, it's left to sleep. A question shouldn't switch on a fan in the next room.

## What it says when nobody opens

The old message told me about *its* problem. I needed to know what it meant for *mine*: is something running over there now? If I send it again, does it run twice?

It now says: *The laptop couldn't be woken. No job was started. You can safely try again.*

## "Reachable" doesn't mean "woken up"

I also built a small diary that records when the laptop sleeps and why it stays awake. In doing so I came across a trap. If the laptop answers after I've rung, did my ringing wake it? Perhaps. Or it had been awake all along, and only the program I needed had been slow.

So if the diary doesn't know whether it was asleep, it says "unknown". It'd be easy to write "woken successfully" there. It'd look much better, too.

## Did it work?

On 15 November 2026 I sent the laptop to sleep by hand, had it woken, and it then produced a usable piece of speech. By 25 November there were also automatic attempts in the diary at the end of which the laptop was ready.

What I hadn't yet seen in one piece was the complete scene: the laptop's verifiably asleep, a job arrives, the bell rings, the job gets done. I have all the parts. I didn't want to keep sending the laptop to bed just to be able to tick that off.

## What I learned

Nearly all of the work was in the word "politely". Waking takes one line. Taking turns, giving up in time, and saying clearly what did *not* happen: that's the rest of the program.

*Built with AI coding tools. I made the house rules.*

## Versione italiana

### Il problema

Il mio assistente AI vive su un piccolo server sempre acceso e non molto potente. Per i lavori pesanti, come far girare un modello AI mio o generare una voce, ha bisogno del mio portatile. Il portatile è potente, e dorme appena può.

Una mattina ho mandato un lavoro all'assistente e mi ha risposto: `Mac delegation connection failed`. Ho cercato un guasto nella connessione. Non c'era. Il portatile si era addormentato pochi minuti prima, e nessuno aveva bussato.

### Le regole del campanello

Svegliare un computer attraverso la rete è facile. Il difficile è quando lo fanno più programmi insieme, in continuazione. Ora c'è un campanello unico, con qualche regola:

- **Uno alla volta.** Se qualcuno sta già suonando gli altri aspettano, ma non per sempre.
- **Una pausa di 30 secondi** tra un tentativo e l'altro.
- **Tre tentativi all'ora al massimo, per tutti insieme.** Contano anche quelli falliti. Se ogni programma avesse i suoi tre, il portatile non dormirebbe più.
- **Un interruttore** con cui posso spegnere tutto.

Per prima cosa guarda se il portatile è già sveglio. In quel caso non suona, e il controllo costa 0,11 secondi.

E se chiedo solo a che punto è un lavoro, o ne annullo uno, lo lascia dormire. Una domanda non dovrebbe accendere una ventola nella stanza accanto.

### Che cosa dice se nessuno apre

Il vecchio messaggio mi raccontava il *suo* problema. Io avevo bisogno di sapere che cosa voleva dire per il *mio*: adesso di là sta girando qualcosa? Se lo rimando, parte due volte?

Ora dice, in sostanza: *non sono riuscito a svegliare il portatile. Nessun lavoro è stato avviato. Puoi riprovare senza rischi.*

### "Risponde" non vuol dire "l'ho svegliato io"

Ho costruito anche un piccolo diario che registra quando il portatile dorme e perché resta sveglio. E ho trovato un tranello. Se il portatile risponde dopo che ho suonato, l'ho svegliato io? Forse. Oppure era sveglio da sempre, ed era lento solo il programma che mi serviva.

Perciò, se il diario non sa se dormiva, scrive "sconosciuto". Sarebbe facile scrivere "svegliato con successo". Farebbe anche una figura molto migliore.

### Ha funzionato?

Il 15 novembre 2026 ho mandato a dormire il portatile a mano, l'ho fatto svegliare, e poi ha prodotto un audio utilizzabile. Entro il 25 novembre nel diario c'erano anche tentativi automatici al termine dei quali il portatile era pronto.

Quello che non avevo ancora visto tutto insieme era la scena completa: il portatile dorme davvero, arriva un lavoro, suona il campanello, il lavoro viene fatto. I pezzi ci sono tutti. Non volevo continuare a mandarlo a letto solo per mettere una spunta.

### Che cosa ho imparato

Quasi tutto il lavoro stava nella parola "educatamente". Per svegliare basta una riga. Fare a turno, smettere in tempo e dire chiaramente che cosa *non* è successo: quello è il resto del programma.

*Realizzato con strumenti AI per la programmazione. Le regole di casa le ho fatte io.*
