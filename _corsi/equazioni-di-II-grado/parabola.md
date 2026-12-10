---
layout: capitolo
title: "Le equazioni di II grado nel piano: la Parabola"
corso: "equazioni-di-II-grado"
corso_titolo: "Le Equazioni di Secondo Grado"
materia: matematica
numero: 4
---

<cit autore="Galileo Galilei, il Saggiatore">
La filosofia è scritta in questo grandissimo libro che continuamente ci sta aperto innanzi a gli occhi (io dico l’universo), ma non si può intendere se prima non s’impara a intender la lingua, e conoscer i caratteri, ne’ quali è scritto. Egli è scritto in lingua matematica, e i caratteri son triangoli, cerchi, ed altre figure geometriche, senza i quali mezi è impossibile a intenderne umanamente parola; senza questi è un aggirarsi vanamente per un oscuro laberinto.
</cit>

Dice Galileo Galilei, in queste bellissime parole, che l'Universo è un libro, che ci sta sempre aperto spalancato davanti agli occhi, scritto in una particolare lingua: la Matematica. Solo comprendendo il linguaggio della Matematica è possibile leggere questo immenso libro che è l'Universo.   
Ma come mai Galilei dice che il linguaggio dell'Universo è proprio la Matematica? Che hanno a che fare le equazioni di II grado, ad esempio, con ciò che ho di fronte? Personalmente, per me che scrivo queste parole, nessun argomento di Matematica chiarisce le parole di Galilei più di questo che affronteremo in questo capitolo: un particolare tipo di curva detta <definizione>parabola</definizione>.

# Introduzione

## Il Moto Parabolico

Cos'hanno in comune queste figure?

{% include foto-row.html
   immagini="/corsi/immagini/parabola-fontana.webp|/corsi/immagini/parabola-canestro.webp|/corsi/immagini/parabola-stromboli.webp"
   proporzioni="0.98|1.43|0.85"
   alt="Una fontana in un giardino: i getti d'acqua escono dal bordo della vasca e ricadono disegnando degli archi|Di notte, una ragazza tira a canestro: la palla è fotografata più volte durante il volo, fino al canestro|Lo Stromboli in eruzione, di notte: i lapilli incandescenti lasciano scie luminose ad arco"
   didascalie="Una fontana|Un tiro a canestro|Lo Stromboli in eruzione"
   fonti="Foto: GuidoB, CC BY-SA 3.0|Foto: 三色人, CC BY 2.5 CN|Foto: Wolfgang Beyer (ritaglio di Gralo), CC BY-SA 3.0" %}



Salta all'occhio che, in qualche modo, la traiettoria che tracciano l'acqua, la palla da basket e i lapilli del vulcano sono molto simili. In effetti, tutte queste traiettorie sono una figura geometrica ben precisa (e per ragioni ben precise): la parabola.
La parabola è una figura geometrica a forma di sorriso che è presente dappertutto in natura. Ecco la sua forma.

{% include figure/tre-parabole-figura.html %}


Cominciamo quindi a notare che tutti i corpi, quando cadono, disegnano una parabola nello spazio. Puoi verificarlo anche tu, con il seguente esercizio.



{% include box-ex.html testo="Verifica Subito!" %}
Prendi una pallina (o un qualsiasi corpo, non troppo leggero) e lanciala in avanti.  
Prima di registrare, controlla queste cose:

- il telefono deve stare fermo
- l'oggetto deve vedersi bene (esempio: una pallina colorata su uno sfondo chiaro, in un posto luminoso);
- il lancio va fatto in obliquo, da una parte all'altra dell'inquadratura, e deve stare tutto dentro il video, dalla partenza alla caduta.

Poi carica qui il video. Porta il cursore al momento in cui l'oggetto parte e tocca l'oggetto: il video va avanti da solo di un quindicesimo di secondo, e tu tocchi di nuovo l'oggetto, fino a quando arriva in fondo. Se il video compare girato, usa «Ruota il video». Alla fine premi «Invia al prof».

{% include lab-virtuali/tracker-parabola-lab.html id="lancio" %}
{% include box-end.html %}

{% include spoiler.html testo="La curiosa origine della parola <em>parabola</em>" %}

<cit autore=Il Vangelo>
Gesù disse ancora una parabola: "Il regno di Dio è simile a un po' di lievito che una donna ha preso e ha mescolato in una grande quantità di farina, e a un certo punto tutta la pasta è lievitata!".
</cit>

Nei Vangeli si dice che Gesù parla attraverso delle *parabole*. Qui la parola "parabola" significa un racconto, spesso metaforico e un po' difficile da comprendere, che il profeta lancia ai suoi discepoli, e che pian piano scende dentro di loro. In effetti, la parola "parabola" deriva dal greco antico *parabàllo* e significa all'incirca "gettare di fronte a me". Il discorso del profeta, quindi, è qualcosa che egli getta a chi gli sta di fronte (i discepoli). Poi, in latino, *parabàllo* diventa *parabola* e comincia a significare qualsiasi tipo di discorso. Da qui, in italiano, *parabola* diventa *parola*, e finisce per indicare l'elemento più semplice del discorso: la parola, per l'appunto.

{% include spoiler-end.html %}



## Definizione Geometrica di Parabola

{% include box-anim.html %}
Una calamita tiene fermo un capo del filo; l'altro capo è legato all'angolo in alto della squadra, che scorre appoggiata al righello. Il filo è lungo esattamente quanto il lato verticale della squadra, e il pennarello lo tiene teso contro quel lato. Spunta «mostra le due distanze» e guarda i due numeri mentre il pennarello si muove.

{% include lab-virtuali/parabola-filo-squadra-lab.html %}
{% include box-end.html %}



{% comment %}
e.

1. Il lancio: «Che forma è?» Va bene il video tracciato. Per il tracciamento c'è Tracker, gratuito, oppure posso farti uno strumento nel sito in cui si clicca la palla fotogramma per fotogramma. Le prime risposte saranno «un arco», «mezzo cerchio». Sovrapponendo un arco di circonferenza ai punti si vede che non combacia. Poi appendi una catenella alla lavagna: sembra uguale, e invece è un'altra curva, la catenaria. Galileo stesso le confondeva, ed è una bella chicca da tenere per dopo.

2. Fuoco e direttrice, da disegnare. Tre modi, dal più veloce al più «macchina»:

Foglio a bersaglio. Circonferenze attorno al fuoco con raggi 1, 2, 3, … e rette parallele alla direttrice alle distanze 1, 2, 3, …. La circonferenza n e la retta n si incontrano in punti della parabola. È più rapido e preciso che misurare ogni segmentino col righello, e la definizione «stessa distanza» si vede subito. Se vuoi ti preparo il PDF da stampare.
La macchina col filo. Un righello fisso fa da direttrice e una squadra ci scorre sopra. Un filo lungo quanto il cateto della squadra va dall'angolo in alto della squadra a un chiodino nel fuoco. Il gesso tiene il filo teso contro il bordo e, facendo scorrere la squadra, traccia la parabola da solo. Si fa anche alla lavagna con la squadra grande.
Carta da forno piegata. Ognuno segna un punto e piega più volte il bordo inferiore del foglio fino a portarlo sul punto. Le pieghe disegnano la parabola, e ogni piega è tangente alla curva: è l'aggancio perfetto per spiegare l'antenna.

3. Lo spoiler delle curiosità.

Menecmo e le sezioni del cono.
Apollonio, che le dà il nome: parabolē, «messa accanto», confrontando aree. Si lega al tuo spoiler sull'etimologia.
La quadratura di Archimede: il segmento di parabola vale 4/3 del triangolo inscritto.
Gli specchi ustori di Siracusa, leggenda e prove moderne.
Antenne, fari delle auto, forni solari, microfoni parabolici, telescopi a specchio.
Galileo che nel 1638 dimostra che i proiettili seguono una parabola: chiude il cerchio con la tua citazione d'apertura.
Il cavo dei ponti sospesi, che è una parabola, contro la catena libera, che è una catenaria.
I voli parabolici per l'assenza di peso.

4. Il ponte che manca: dalla definizione all'equazione. Con il fuoco in $F(0,f)$ e la direttrice $y=-f$:

$$\sqrt{x^2+(y-f)^2}=y+f \;\Rightarrow\; y=\frac{1}{4f}\,x^2$$

Il calcolo è alla loro portata, e così la $a$ acquista un significato fisico: $a=1/(4f)$. Una parabola più aperta ha il fuoco più lontano, e questo spiega perché le antenne sono piatte. Senza questo passaggio la parte geometrica e la tabellina restano due mondi separati.

5. Tabellina e coefficienti. Prima $y=x^2$, poi $y=ax^2$, poi $c$ e infine $b$, che è il più subdolo: sposta il vertice lungo un'altra parabola. Qui ci starebbe bene un'animazione con i cursori in lab-virtuali/.

6. Il cuore del corso, che aggiungerei:

Le soluzioni dell'equazione sono i punti in cui la parabola tocca l'asse $x$. $\Delta>0$, $\Delta=0$, $\Delta<0$ corrispondono a due punti, uno, nessuno. È il motivo per cui la parabola sta in questo corso.
Vertice e asse dalla formula risolutiva. $x=-\frac{b}{2a}\pm\frac{\sqrt\Delta}{2a}$: le due radici sono simmetriche attorno a $x_V=-\frac{b}{2a}$. Un bel momento «ah, ecco».
Un cenno al segno, cioè dove la parabola sta sopra l'asse, come anteprima delle disequazioni.

7. Il finale con i modelli.

Torna al lancio iniziale. Con tre punti tracciati si trovano $a$, $b$, $c$, si prevede dove atterra la palla e si verifica sul video. È il modello più forte, perché è il loro.
Lo spazio di frenata, $d = v\,t_r + \frac{v^2}{2\mu g}$: a velocità doppia non serve il doppio dello spazio. Ha un legame con la patente.
Il problema di massimo. Il prezzo del biglietto della festa di classe, dove il ricavo è $p\,(N-kp)$ e il massimo sta nel vertice. Oppure il recinto più grande a parità di rete, con la leggenda di Didone.
Poi lo schema riassuntivo e gli esercizi di riepilogo, come negli altri capitoli.
{% endcomment %}