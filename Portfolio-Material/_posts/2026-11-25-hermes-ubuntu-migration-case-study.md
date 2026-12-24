---
layout: post
title: "Moved My AI Assistant from a Laptop to a Linux Server That Never Sleeps"
slug: "hermes-ubuntu-migration-case-study"
summary: "My AI assistant used to vanish whenever I closed my laptop. I moved it to a small Linux server that's always on, found out what still depends on the Mac, and checked that it was really running."
date: 2026-11-25
categories: portfolio-material
number: 12
tags: [Linux, Ubuntu, Automation, ServiceOperations, Verification]
portfolio: true
---

Hermes, my personal AI assistant, lived on my laptop. I write to it from my phone, and it looks things up, keeps my calendar and does small jobs. It worked very well until I closed the lid. Then I had an assistant who was asleep in a rucksack.

At the end of October 2026 I moved it to a small computer at home that runs **Ubuntu Linux** and never sleeps.

Hermes itself is a free, open-source program by Nous Research. I didn't write it. My part was moving it, adapting it, adding my own extensions, and keeping it running.

## What had to be done

**It has to start by itself.** On the server, Hermes is a proper system service. Linux starts it when the machine boots, starts it again if it crashes, and keeps a diary of it all.

**It has to find its tools.** A program that's worked for months on one computer has quietly got used to a hundred things being there. On the new one they aren't. You find them one after the other, and always the one you'd forgotten.

**Some things can't be moved.** Shutting down the Mac only works on the Mac. For things like that I built narrow routes, one for each ability. Each says what it does, where it's carried out, and what happens if the Mac's switched off. The answer to the last one must never be silence.

## Is it running, or does it just look like it?

"The service is active" only means that the program hasn't crashed. It might be sitting there staring at the wall. So I check two more things:

- **A heartbeat.** Hermes regularly notes "I'm still here", with the time. If the note's old, something's wrong, however green the light may be.
- **A comparison.** I compare the fingerprints of the installed files with my saved originals. It's how you notice that what's running isn't what you thought you'd installed.

On 25 November 2026 I went through all of this. The service was running, the heartbeat was fresh, and the files I'd picked out were the right ones.

## What still depends on the Mac

Not everything has moved. A few abilities still need the laptop, and Hermes also uses AI models from outside companies. If those are down, it's a very reliable server with very little to say.

I haven't measured how many hours a month it's available, so I'm not going to quote a percentage.

## What I learned

You only find out what a program depends on when you move it. Until then, everything's in one place and it simply works.

And I've got into the habit of asking three questions rather than one. Is it running? Is it alive? Is it the version I think it is? I've had days when the answers were yes, no, and "which version did you mean?"

*Built with AI coding tools. I decided on the requirements and on what had to be checked.*

## Versione italiana

### Il problema

Hermes, il mio assistente AI personale, viveva sul mio portatile. Gli scrivo dal telefono e lui cerca informazioni, tiene il calendario e sbriga piccoli lavori. Funzionava benissimo finché non chiudevo il coperchio. A quel punto avevo un assistente addormentato in uno zaino.

A fine ottobre 2026 l'ho spostato su un piccolo computer di casa con **Ubuntu Linux**, che non dorme mai.

Hermes è un programma gratuito e open source di Nous Research. Non l'ho scritto io. Io l'ho spostato, adattato, gli ho aggiunto le mie estensioni e lo tengo in funzione.

### Che cosa c'era da fare

**Deve partire da solo.** Sul server Hermes è un vero servizio di sistema. Linux lo avvia all'accensione, lo riavvia se si blocca e tiene un diario di tutto.

**Deve trovare i suoi attrezzi.** Un programma che gira da mesi sullo stesso computer si è abituato, senza dirlo, a trovarci cento cose. Sul computer nuovo non ci sono. Le scopri una alla volta, e manca sempre quella che avevi dimenticato.

**Certe cose non si possono spostare.** Spegnere il Mac si può fare solo sul Mac. Per questi casi ho costruito dei passaggi stretti, uno per ogni capacità. Ognuno dice che cosa fa, dove viene eseguito e che cosa succede se il Mac è spento. E la risposta all'ultima domanda non può mai essere il silenzio.

### Funziona, o sembra soltanto?

"Il servizio è attivo" significa solo che il programma non si è bloccato. Potrebbe essere lì a fissare il muro. Perciò controllo altre due cose:

- **Il battito.** Hermes scrive regolarmente "ci sono ancora", con l'ora. Se il biglietto è vecchio qualcosa non va, per quanto la spia sia verde.
- **Il confronto.** Confronto le impronte dei file installati con i miei originali. Così mi accorgo se quello che gira non è quello che credevo di aver installato.

Il 25 novembre 2026 ho rifatto tutti i controlli. Il servizio girava, il battito era recente e i file scelti erano quelli giusti.

### Che cosa dipende ancora dal Mac

Non si è spostato tutto. Alcune capacità hanno ancora bisogno del portatile, e Hermes usa anche modelli AI di aziende esterne. Se quelli non rispondono, è un server affidabilissimo che ha ben poco da dire.

Non ho misurato quante ore al mese è disponibile, quindi non do percentuali.

### Che cosa ho imparato

Da che cosa dipende un programma lo scopri solo quando lo sposti. Fino a quel momento è tutto in un posto e funziona e basta.

E ora faccio tre domande invece di una. Sta girando? È vivo? È la versione che penso io? Ci sono stati giorni in cui le risposte erano sì, no e "quale versione, scusa?".

*Realizzato con strumenti AI per la programmazione. Requisiti e controlli li ho decisi io.*
