---
layout: post
title: "Made My Smart Home Ask Me Before It Turns On the Heating"
slug: "climate-approval-reporting-case-study"
summary: "My house may switch the air conditioning off by itself, but to switch it on it has to ask me first, on my phone. No answer means no. Plus a weekly report that admits what it doesn't know."
date: 2026-11-25
categories: portfolio-material
number: 16
tags: [HomeAssistant, Automation, Authorization, DataQuality, Reporting]
portfolio: true
---

I've got two air-conditioning units that also do the heating, and Home Assistant, a free program for smart homes, can control them. It could decide everything by itself. I tried something like that, and it didn't go well.

An early version looked every five minutes to see whether everything was as planned. One day I switched a unit off by hand. Five minutes later it was back on. The program had politely corrected my mistake. That way it heated for about four hours for nobody.

Since then there's been one rule: **it may switch off by itself. To switch on, it has to ask.**

## How the asking works

I get a message on my phone with two buttons, yes and no.

- **No answer within 15 minutes means no.** If I'm in the cinema, nothing happens. That's the most important line in the program.
- **Each question can only be answered once.** If I press yes twice, or find the old message the next day, nothing more happens.
- **Only I can answer.** The program checks who pressed the button.
- **It asks once and doesn't nag.** One question per zone and time slot.

It isn't that heating's dangerous. It costs money, though, and I live there. I'd like to be asked.

## The report

In addition I get a report of how long each unit has been heating or cooling. It comes once a week, with a monthly one planned from January.

There are two traps in that. The first: "ran for six hours in heating mode" isn't the same as electricity. In that time a unit may be working hard, or only blowing gently. So at first the report gave hours and nothing else. Since 21 December it's also included an estimate of consumption and cost, from the units' own counters and my electricity bill. It says "estimate" there, because it is one.

The second: sometimes the data's missing, because a unit couldn't be reached, for example. A missing hour isn't zero hours. The report says how much is missing. Otherwise the week with the most faults would look like the most economical one.

It also remembers which reports have already been sent, so that I don't get the same one twice.

## Did it work?

By 25 November 2026, two weekly reports had been sent. Unanswered questions expired after their 15 minutes, as they should.

One link of the chain I hadn't yet checked properly at that point: that after my yes, the unit on the wall really does start. The program sends the command, and the unit says it's understood. To be sure, I'd have to stand next to it and feel whether it's getting warm. And whether I'm saving money by all this, I don't know. I'd need last year's winter for comparison.

## What I learned

When something happens in the real world, a person's hand should count for more than the timetable. And with any automatic system I now ask: what does it do if I *don't* answer? With this one, it leaves me in peace.

*Built with AI coding tools, on top of Home Assistant. I made the rules, after the four hours.*

## Versione italiana

### Il problema

Ho due climatizzatori che fanno anche da riscaldamento, e Home Assistant, un programma gratuito per la casa intelligente, li può comandare. Potrebbe decidere tutto da solo. Ho provato qualcosa del genere e non è andata bene.

Una prima versione controllava ogni cinque minuti che tutto fosse come previsto. Un giorno ho spento un climatizzatore a mano. Cinque minuti dopo era di nuovo acceso. Il programma aveva gentilmente corretto il mio errore. Così ha scaldato per circa quattro ore per nessuno.

Da allora c'è una regola: **può spegnere da solo. Per accendere, deve chiedere.**

### Come funziona la richiesta

Mi arriva un messaggio sul telefono con due pulsanti, sì e no.

- **Se non rispondo entro 15 minuti, vale no.** Se sono al cinema non succede niente. È la riga più importante del programma.
- **A ogni domanda si risponde una volta sola.** Se premo sì due volte, o ritrovo il messaggio il giorno dopo, non succede altro.
- **Posso rispondere solo io.** Il programma controlla chi ha premuto.
- **Chiede una volta e non insiste.** Una domanda per zona e fascia oraria.

Non è che scaldare sia pericoloso. Però costa, e in quella casa ci abito io. Mi fa piacere che me lo chiedano.

### Il resoconto

Ricevo anche un resoconto di quanto ogni climatizzatore ha scaldato o raffreddato. Arriva ogni settimana, e da gennaio è previsto anche quello mensile.

Qui ci sono due tranelli. Il primo: "sei ore in modalità riscaldamento" non è elettricità. In quel tempo può aver lavorato sodo o soffiato appena. Perciò all'inizio il resoconto dava solo le ore. Dal 21 dicembre c'è anche una stima di consumo e costo, basata sui contatori dei climatizzatori e sulla mia bolletta. C'è scritto "stima", perché è una stima.

Il secondo: a volte i dati mancano, per esempio perché un climatizzatore non era raggiungibile. Un'ora mancante non è un'ora a zero. Il resoconto dice quanto manca. Altrimenti la settimana con più guasti sembrerebbe la più economica.

Tiene anche nota dei resoconti già inviati, così non ricevo due volte lo stesso.

### Ha funzionato?

Entro il 25 novembre 2026 erano partiti due resoconti settimanali. Le domande senza risposta scadevano dopo i loro 15 minuti, come dovevano.

A quel punto mi restava da controllare bene un anello della catena: che dopo il mio sì il climatizzatore sul muro parta davvero. Il programma manda il comando e il climatizzatore dice di aver capito. Per esserne sicuro dovrei mettermi lì accanto e sentire se scalda. E se con tutto questo risparmio, non lo so. Mi servirebbe l'inverno scorso per fare il confronto.

### Che cosa ho imparato

Quando una cosa succede nel mondo reale, la mano di una persona deve contare più del programma. E di ogni automatismo ora mi chiedo: che cosa fa se *non* rispondo? Questo mi lascia in pace.

*Realizzato con strumenti AI per la programmazione, sopra Home Assistant. Le regole le ho fatte io, dopo quelle quattro ore.*
