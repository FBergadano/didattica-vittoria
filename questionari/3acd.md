---
layout: questionario
title: "Matematica e Fisica: Questionario anonimo"
classe: 3ACD
sottotitolo: "circa 10 minuti"
questionario: 3acd
permalink: /questionari/3acd/
sitemap: false
---
{% comment %}
QUESTIONARIO ANONIMO DELLA 3ACD
Indirizzo per gli studenti: /questionari/3acd/
Pagina del docente:         /questionari/3acd/?docente  (apri, QR da proiettare, contatore)
Per provarlo senza inviare niente: /questionari/3acd/?prova
Si chiude alla mezzanotte del giorno in cui lo apri (per un altro giorno: scadenza: AAAA-MM-GG).
Tipi di domanda e istruzioni: vedi il commento in cima a questionari/4acd.md.
Le domande non vanno cambiate mentre il questionario è aperto.
{% endcomment %}

Questo questionario, del tutto anonimo, mi serve per sapere come migliorare. Ti invito quindi a esprimerti in modo libero, per cercare di cambiare veramente quello che vorresti che cambiasse. Io cercherò di tenere conto di ogni opinione il più possibile.  
Per favore, però, anche se non saprò mai chi sei, ti prego di essere responsabile di ciò che scrivi, e di farlo in modo rispettoso.  
P.S. Per salvaguardare l'anonimato, non fare riferimenti personali che mi farebbero comprendere la tua identità.  

## Le lezioni

{% include questionario/griglia.html id="lezioni-capisco" domanda="Quando faccio attenzione, trovo che la lezione sia chiara." righe="Matematica|Fisica" %}

{% include questionario/griglia.html id="lezioni-fascino" domanda="Quando faccio attenzione, trovo che la lezione stimoli la mia curiosità, che sia interessante." righe="Matematica|Fisica" %}

{% include questionario/griglia.html id="lezioni-ritmo" domanda="Il ritmo delle lezioni è…" nota="3 = il ritmo giusto" sinistra="Troppo lento" destra="Troppo veloce" righe="Matematica|Fisica" %}

## Il clima in classe

{% include questionario/scala.html id="lezioni-domande" domanda="Mi sento a mio agio nel fare domande in classe." %}

{% include questionario/scala.html id="clima-concentrazione" domanda="In classe c'è un clima che mi permette di concentrarmi." %}

{% include questionario/scala.html id="clima-sbagliare" domanda="Ho paura di sbagliare davanti ai compagni." %}

## Il nostro rapporto

{% include questionario/scala.html id="rapporto" domanda="Come valuti il rapporto che abbiamo, tu e io?" sinistra="Molto negativo" destra="Molto positivo" %}

{% include questionario/aperta.html id="rapporto-migliorare" domanda="Che cosa suggeriresti per migliorarlo?" %}

## Lo studio a casa

{% include questionario/scelta.html id="studio-ore-mate" domanda="Quanto tempo dedichi in media, ogni settimana, a Matematica fuori dalla scuola?" opzioni="Quasi niente|Meno di un'ora|Da una a due ore|Più di due ore" %}

{% include questionario/scelta.html id="studio-ore-fisica" domanda="Quanto tempo dedichi in media, ogni settimana, a Fisica fuori dalla scuola?" opzioni="Quasi niente|Meno di un'ora|Da una a due ore|Più di due ore" %}

{% include questionario/scelta.html id="studio-poco-perche" domanda="Quando studio poco Matematica e Fisica, è soprattutto perché…" opzioni="Ho troppi compiti nelle altre materie|Non so da dove cominciare|Il libro non mi aiuta|Non mi interessa|Tanto non serve per il voto|Di solito studio abbastanza" multipla=true altro=true %}

{% include questionario/griglia.html id="compiti-quantita" domanda="La quantità di compiti che assegno è…" nota="3 = la quantità giusta" sinistra="Troppo pochi" destra="Troppi" righe="Matematica|Fisica" %}

## Le verifiche

{% include questionario/scelta.html id="verifiche-preparato" domanda="Quando arriva una verifica, di solito sento di essere preparato o preparata." opzioni="Sì|In parte|No" %}

{% include questionario/scelta.html id="verifiche-voti" se="verifiche-preparato:Sì|In parte" domanda="Rispetto alla preparazione con cui arrivo alla verifica, i voti che prendo sono…" opzioni="In linea con la mia preparazione|Più bassi di quanto mi aspettassi|Più alti di quanto mi aspettassi" %}

{% include questionario/scelta.html id="verifiche-perche" se="verifiche-preparato:In parte|No" domanda="Che cosa, secondo te, ti impedisce di sentirti del tutto preparato o preparata?" opzioni="Non capisco la teoria|Gli esercizi sono diversi da quelli fatti in classe e assegnati per compito|Vado in ansia|Non studio abbastanza" multipla=true altro=true %}

## Il sito

{% include questionario/scala.html id="sito" domanda="Come valuti, in generale, la proposta del sito?" sinistra="Molto negativa" destra="Molto positiva" %}

{% include questionario/aperta.html id="sito-apprezzo" domanda="Che cosa apprezzi del sito?" %}

{% include questionario/aperta.html id="sito-critica" domanda="Cosa consiglieresti per migliorare il sito?" %}

## Conclusione

{% include questionario/aperta.html id="finale-mantieni" domanda="C'è qualcosa delle mie lezioni che ti piace e vorresti mantenere?" righe=3 %}

{% include questionario/aperta.html id="finale-prof" domanda="Se fossi tu il prof, che cosa cambieresti?" %}

{% include questionario/aperta.html id="cosa-puoi-fare-tu" domanda="Cosa potresti fare tu per contribuire a migliorare la qualità delle lezioni, il nostro rapporto e il tuo apprendimento delle mie materie?" %}

{% include questionario/aperta.html id="finale" domanda="Spazio libero: scrivi qui tutto quello che mi vorresti dire e che non ti ho chiesto." %}
