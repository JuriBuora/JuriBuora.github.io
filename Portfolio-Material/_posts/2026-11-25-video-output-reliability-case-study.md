---
layout: post
title: "Made My Home Server Watch Its Own Recordings to Prove They Play"
slug: "video-output-reliability-case-study"
summary: "A camera recorder can run for weeks and save files nobody can open. Mine now plays a recent recording from every camera each hour, right to the end, and tells me if one doesn't work."
date: 2026-11-25
categories: portfolio-material
number: 14
tags: [Linux, FFmpeg, Reliability, ProcessSupervision, DataIntegrity]
portfolio: true
---

At home a small Linux server records what a few security cameras see. As with every recording, you only look at it when something's happened. That's a bad moment to discover that the file won't open.

So I had to find a way of knowing *beforehand*. It turned out that "is it recording?" is really three questions.

## Three questions

**Is the program running?** That's the easiest to answer and says the least. A program can be running and have been stuck for an hour.

**Is it getting anywhere?** The recording's done by FFmpeg, a widely used video program, and it reports how far it has got in the video. If that stops moving, something's stuck, and the recorder is restarted. It also notices if a camera's clock suddenly jumps. And if it's only the sound that's making trouble, it records without sound and tries again later. A silent video is better than none.

**Can you watch it?** Here only one thing helps: watching it. Every hour a second program takes a recent recording from each camera and plays it from the first picture to the last. It has two minutes for each. It never takes the file that's just being written, as that isn't finished yet.

## The checker can be wrong too

I was rather proud of it. Then it began to cry wolf.

- It once complained that a result came **from the future**. The other program had finished one second after it had looked at the clock.
- It once rejected a video because **one picture out of 9,974** was damaged. The video ran perfectly.
- And it once reported two videos as **unplayable**, when the server had simply been busy and the two minutes had run out.

I repaired each of them separately. The lazy way would have been to make everything a bit less strict. Then I'd have had peace and quiet, and a checker that overlooks more. "It didn't finish" is now an answer of its own, and I'm only told if it happens twice in a row.

After every change I also gave it videos which really *are* broken. It still has to reject those. 15 automatic tests make sure of it.

## Did it work?

On 25 November 2026 I looked at it without touching anything. The files for every camera were growing, and the most recent check had played its recordings to the end.

That's a spot check of recent recordings, not of the entire archive. And I haven't measured how many hours a month it records without a gap.

## What I learned

The light on the machine tells you that the machine is on. If you want to know whether the coffee's good, you've got to drink it.

*Built with AI coding tools. I decided what counts as a working recording.*

## Versione italiana

### Il problema

In casa un piccolo server Linux registra quello che vedono alcune telecamere di sicurezza. Come tutte le registrazioni, le guardi solo quando è successo qualcosa. È un pessimo momento per scoprire che il file non si apre.

Dovevo trovare il modo di saperlo *prima*. E ho scoperto che "sta registrando?" in realtà sono tre domande.

### Tre domande

**Il programma sta girando?** È la domanda più facile ed è quella che dice meno. Un programma può girare ed essere bloccato da un'ora.

**Sta andando avanti?** A registrare è FFmpeg, un programma video molto usato, che comunica a che punto del video è arrivato. Se si ferma, qualcosa è bloccato e la registrazione viene riavviata. Si accorge anche se l'orologio di una telecamera fa un salto. E se a dare problemi è solo l'audio, registra senza e riprova più tardi. Meglio un video muto che nessun video.

**Si può guardare?** Qui serve una cosa sola: guardarlo. Ogni ora un secondo programma prende una registrazione recente di ogni telecamera e la riproduce dalla prima immagine all'ultima. Ha due minuti per ciascuna. Non prende mai il file che si sta scrivendo in quel momento, perché non è ancora finito.

### Anche chi controlla può sbagliare

Ne andavo piuttosto fiero. Poi ha cominciato a gridare al lupo.

- Una volta si è lamentato di un risultato che veniva **dal futuro**. L'altro programma aveva finito un secondo dopo che lui aveva guardato l'orologio.
- Una volta ha scartato un video perché **un'immagine su 9.974** era rovinata. Il video si vedeva benissimo.
- E una volta ha dichiarato due video **illeggibili**, quando il server era solo occupato e i due minuti erano scaduti.

Li ho corretti uno per uno. La via pigra era rendere tutto un po' meno severo. Avrei avuto la pace, e un controllo che si lascia sfuggire più cose. Ora "non ha finito" è una risposta a sé, e mi avvisa solo se succede due volte di fila.

Dopo ogni modifica gli ho dato anche dei video rotti *davvero*. Quelli deve continuare a scartarli. Se ne assicurano 15 test automatici.

### Ha funzionato?

Il 25 novembre 2026 ho guardato senza toccare niente. I file di tutte le telecamere stavano crescendo e l'ultimo controllo aveva riprodotto le sue registrazioni fino in fondo.

È un controllo a campione delle registrazioni recenti, non di tutto l'archivio. E non ho misurato quante ore al mese registra senza interruzioni.

### Che cosa ho imparato

La spia della macchina ti dice che la macchina è accesa. Se vuoi sapere com'è il caffè, devi berlo.

*Realizzato con strumenti AI per la programmazione. Che cosa vuol dire "registrazione buona" l'ho deciso io.*
