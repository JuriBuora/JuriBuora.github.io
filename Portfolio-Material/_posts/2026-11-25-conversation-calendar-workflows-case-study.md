---
layout: post
title: "Taught My AI Assistant to Turn Chats into Calendar Events, Then Check Its Own Work"
slug: "conversation-calendar-workflows-case-study"
summary: "“Dinner on Thursday at 8?” “Fine!” Somebody still has to put it in the calendar. My assistant now does, and it has to prove who's coming, which day was meant and that the entry is really there."
date: 2026-11-25
categories: portfolio-material
number: 13
tags: [Automation, CalendarIntegration, DataValidation, APIs, Verification]
portfolio: true
---

Most of my appointments are made in a chat. "Dinner on Thursday?" "Make it 8." "Fine!" Then everybody puts their phone away, and nobody writes it down.

I taught Hermes, my personal AI assistant, to do that. It's based on the open-source program by Nous Research; the calendar part is mine.

Understanding a chat is what AI is good at. It's also good at being wrong with great conviction. A wrong entry in a calendar is worse than none, as you believe it. So most of the work went into the checks.

## Read all of it, but later

One message isn't enough. "Make it 8" means nothing by itself. So Hermes reads the conversation as a whole, up to the last 40 messages from the last three days. And it waits until the chat has been quiet for 15 minutes, since people change their minds, usually right after they've agreed.

## The AI suggests, the program checks

The AI model makes a suggestion: what, when, with whom. Then ordinary code, which has no imagination at all, goes through it:

- **Are these people really in the chat?** If somebody isn't, they're not coming to dinner.
- **Was that day really mentioned, and that time?** The words have to be there in the messages. "At 5" isn't allowed to turn into 15:00 because it sounds more sensible.
- **Did anyone say no?** Then they're left out.
- **Does this hour even exist?** Twice a year the clocks change, and one hour is missing or comes twice. If it can't be decided, the entry's refused.

## Write once, then look

Every event gets a fixed number that's worked out from its contents. If the connection breaks and Hermes tries again, the calendar recognises the number, and I don't have two dinners.

After writing, it reads the entry back and compares it. "The calendar said OK" isn't enough for me. I want to know what's in it.

And it can only write to *one* calendar, its own. It never deletes anything. If an appointment's no longer valid, it's marked as out of date.

## Did it work?

On 15 November 2026 I asked it for a real appointment. It was written, found exactly once when read back, and the confirmation went out to my phone.

On 25 November I tested the part that reads conversations with 15 invented chats, and it got all 15 right. There were 125 automatic tests as well, all passing.

Invented chats are better behaved than real ones, though. So the calendar it writes to is one that I look through myself. And there's a known flaw: if it crashes at exactly the wrong moment, I might get the same notification twice. I can live with that.

## What I learned

Let the AI do the understanding, and let boring code have the last word. The two of them make a good team, as they're bad at completely different things.

*Built with AI coding tools. I decided on the rules and on what it isn't allowed to do.*

## Versione italiana

### Il problema

Quasi tutti i miei appuntamenti nascono in chat. "Cena giovedì?" "Facciamo alle 8." "Va bene!" Poi tutti mettono via il telefono e nessuno lo segna.

Ho insegnato a farlo a Hermes, il mio assistente AI personale. Si basa sul programma open source di Nous Research; la parte del calendario è mia.

Capire una chat è una cosa che all'AI riesce bene. Le riesce bene anche sbagliare con grande convinzione. Un appuntamento sbagliato in calendario è peggio di nessun appuntamento, perché ti fidi. Così la maggior parte del lavoro è andata nei controlli.

### Leggere tutto, ma dopo

Un messaggio solo non basta. "Facciamo alle 8" da solo non vuol dire niente. Hermes legge quindi la conversazione intera, fino agli ultimi 40 messaggi degli ultimi tre giorni. E aspetta che la chat sia ferma da 15 minuti, perché la gente cambia idea, di solito subito dopo essersi messa d'accordo.

### L'AI propone, il programma controlla

Il modello AI fa una proposta: che cosa, quando, con chi. Poi la esamina del codice normale, che non ha nessuna fantasia:

- **Queste persone sono davvero nella chat?** Chi non c'è non viene a cena.
- **Quel giorno e quell'ora sono stati nominati davvero?** Le parole devono esserci nei messaggi. "Alle 5" non può diventare le 15 perché suona più sensato.
- **Qualcuno ha detto di no?** Allora resta fuori.
- **Quest'ora esiste?** Due volte l'anno cambia l'ora, e un'ora manca o arriva doppia. Se non si può decidere, l'evento viene rifiutato.

### Scrivere una volta, poi guardare

Ogni evento riceve un numero fisso, calcolato dal suo contenuto. Se cade la connessione e Hermes riprova, il calendario riconosce il numero e io non mi ritrovo con due cene.

Dopo aver scritto, rilegge l'evento e lo confronta. "Il calendario ha detto OK" non mi basta. Voglio sapere che cosa c'è scritto.

E può scrivere in *un solo* calendario, il suo. Non cancella mai niente. Se un appuntamento non vale più, viene segnato come superato.

### Ha funzionato?

Il 15 novembre 2026 gli ho chiesto un appuntamento vero. È stato scritto, alla rilettura c'era una volta sola, e la conferma è partita verso il mio telefono.

Il 25 novembre ho provato la parte che legge le conversazioni con 15 chat inventate: 15 risposte giuste su 15. In più c'erano 125 test automatici, tutti superati.

Le chat inventate però sono più educate di quelle vere. Per questo il calendario in cui scrive me lo riguardo io. E c'è un difetto noto: se si blocca proprio nel momento sbagliato, la stessa notifica può arrivarmi due volte. Ci posso convivere.

### Che cosa ho imparato

All'AI il compito di capire, al codice noioso l'ultima parola. Fanno una bella squadra, perché sono scarsi in cose completamente diverse.

*Realizzato con strumenti AI per la programmazione. Le regole, e quello che non può fare, le ho decise io.*
