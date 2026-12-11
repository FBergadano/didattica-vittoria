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

<cit autore="Il Vangelo">
Gesù disse ancora una parabola: "Il regno di Dio è simile a un po' di lievito che una donna ha preso e ha mescolato in una grande quantità di farina, e a un certo punto tutta la pasta è lievitata!".
</cit>

Nei Vangeli si dice che Gesù parla attraverso delle *parabole*. Qui la parola "parabola" significa un racconto, spesso metaforico e un po' difficile da comprendere, che il profeta lancia ai suoi discepoli, e che pian piano scende dentro di loro. In effetti, la parola "parabola" deriva dal greco antico *parabàllo* e significa all'incirca "gettare di fronte a me". Il discorso del profeta, quindi, è qualcosa che egli getta a chi gli sta di fronte (i discepoli). Poi, in latino, *parabàllo* diventa *parabola* e comincia a significare qualsiasi tipo di discorso. Da qui, in italiano, *parabola* diventa *parola*, e finisce per indicare l'elemento più semplice del discorso: la parola, per l'appunto.

{% include spoiler-end.html %}



## Definizione Geometrica di Parabola

Per comprendere veramente cosa sia una parabola, dobbiamo darne una definizione geometrica. Ci aiutiamo con la seguente animazione. 

{% include box-anim.html %}
Su una lavagna bianca magnetica, una calamita tiene fermo un capo del filo; l'altro capo è legato all'angolo in alto della squadra, che scorre appoggiata al righello. Il filo è lungo esattamente quanto il lato verticale della squadra, e il pennarello lo tiene teso contro quel lato. Spunta «mostra le due distanze» e guarda i due numeri mentre il pennarello si muove. Osserverai che la lunghezza del filo che unisce la calamita al pennarello è uguale alla lunghezza del filo che unisce il pennarello al righello in basso, in ogni punto. La curva tracciata dal pennarello sarà quindi una parabola.

{% include lab-virtuali/parabola-filo-squadra-lab.html %}

{% include box-end.html %}

Il filo, in fondo, fa una cosa sola: costringe il pennarello a stare sempre alla stessa distanza dalla calamita e dal righello. Ed è proprio questa la proprietà che definisce la parabola.

{% include box-def.html testo="Parabola" %}
Fissiamo nel piano un punto $F$, detto <definizione>fuoco</definizione>, e una retta $d$ che non passa per $F$, detta <definizione>direttrice</definizione>. La parabola di fuoco $F$ e direttrice $d$ è l'insieme di tutti i punti $P$ del piano che hanno la stessa distanza da $F$ e da $d$:

$$\overline{PF}=\overline{PH}$$

dove $H$ è il piede della perpendicolare condotta da $P$ alla direttrice.
{% include box-end.html %}

{% include figure/parabola-definizione-figura.html %}

Nella macchina col filo, la calamita è il fuoco, il bordo del righello è la direttrice e il pennarello è il punto $P$: il tratto di filo fra il pennarello e la calamita è $\overline{PF}$, il tratto di squadra fra il pennarello e il righello è $\overline{PH}$.

{% include box-warn.html testo="La distanza da una retta" %}
La distanza di un punto da una retta si misura sempre lungo la perpendicolare: è il segmento più corto che collega il punto alla retta. Se misuri $\overline{PH}$ di sbieco trovi un segmento più lungo, e la costruzione non funziona più. Nella macchina col filo ci pensa la squadra, il cui lato è sempre perpendicolare al righello.
{% include box-end.html %}

### Vertice e asse di simmetria

{% include margin-note.html testo="il vertice sta a metà fra F e d" %}
Tracciamo la retta che passa per il fuoco ed è perpendicolare alla direttrice. Su questa retta c'è un solo punto della parabola: quello che sta esattamente a metà strada fra il fuoco e la direttrice, perché è l'unico in cui le due distanze sono uguali. È il punto della parabola più vicino alla direttrice (e anche al fuoco), e si chiama <definizione>vertice</definizione> $V$.
{% include margin-note-end.html %}

{% include margin-note.html testo="piegando lungo l'asse, le due metà combaciano" %}
La retta stessa si chiama <definizione>asse di simmetria</definizione> della parabola: se pieghi il foglio lungo l'asse, le due metà della parabola combaciano perfettamente. Infatti, se un punto $P$ è alla stessa distanza da $F$ e da $d$, lo è anche il punto simmetrico di $P$ rispetto all'asse: la figura è la stessa, solo ribaltata.
{% include margin-note-end.html %}

Nota poi che <u markdown="span">la parabola **non tocca mai la direttrice**</u>. Un punto della direttrice ha distanza $0$ dalla direttrice, ma non può avere distanza $0$ anche dal fuoco, perché il fuoco non sta sulla direttrice. La parabola, insomma, abbraccia il fuoco e volta le spalle alla direttrice.

Infine, la forma della parabola dipende da quanto il fuoco è lontano dalla direttrice. Provalo con il laboratorio seguente.

{% include box-anim.html %}
Con il primo cursore cambi la distanza fra il fuoco e la direttrice; trascinando il punto $P$ (o con il secondo cursore) lo fai scorrere lungo la parabola. I due numeri arancioni sono le distanze di $P$ dal fuoco e dalla direttrice. Che cosa succede alla parabola quando avvicini il fuoco alla direttrice? E quando lo allontani?

{% include lab-virtuali/parabola-fuoco-direttrice-lab.html %}
{% include box-end.html %}

<u markdown="span">Più il fuoco è **vicino** alla direttrice, più la parabola è **stretta**; più è **lontano**, più la parabola si **apre**.</u>

{% include box-note.html testo="Curiosità: in fondo, le parabole sono tutte uguali" %}
Una parabola larga e una stretta sembrano due curve diverse, e invece hanno la stessa forma: una è l'ingrandimento dell'altra. Se fotocopi una parabola ingrandendola il doppio, la distanza fra fuoco e direttrice raddoppia, e nella stessa porzione di foglio vedi una parabola più aperta. Succede la stessa cosa con le circonferenze (una circonferenza grande è una circonferenza piccola ingrandita), ma non con le ellissi o i rettangoli, che possono essere più o meno schiacciati.
{% include box-end.html %}

### Costruire una parabola per punti

Con il filo e la squadra la parabola si disegna in un colpo solo. Con la riga e il compasso, invece, la si costruisce un punto alla volta, e ogni punto è una piccola verifica della definizione:

1. disegna sul quaderno una retta $d$ e, $2$ cm sopra, il fuoco $F$;
2. traccia le rette parallele a $d$ a $1$ cm, $2$ cm, $3$ cm, … di distanza: tutti i punti della retta a $3$ cm, per esempio, distano $3$ cm dalla direttrice;
3. punta il compasso in $F$ e traccia la circonferenza di raggio $3$ cm: tutti i suoi punti distano $3$ cm dal fuoco;
4. la retta a $3$ cm e la circonferenza di raggio $3$ cm si incontrano in due punti, che distano $3$ cm sia da $F$ sia da $d$: sono due punti della parabola;
5. ripeti con $1$, $2$, $4$, $5$ cm e così via, poi unisci i punti con una curva morbida.

{% include figure/parabola-costruzione-figura.html %}

{% include box-ex.html testo="Verifica Subito!" %}
{% include scorri.html %}
{% include scorri-slide.html %}
{% capture _qDefPar %}[
{"t":"Il vertice di una parabola sta a metà strada fra il fuoco e la direttrice.","ok":true,"s":"Sì: sull'asse è l'unico punto in cui le due distanze sono uguali."},
{"t":"Un punto della parabola può essere più vicino al fuoco che alla direttrice.","ok":false,"s":"No: ogni punto della parabola è alla stessa distanza dal fuoco e dalla direttrice. I punti più vicini al fuoco stanno dentro la parabola."},
{"t":"Se la prolunghi abbastanza, prima o poi la parabola taglia la direttrice.","ok":false,"s":"No: un punto della direttrice dista $0$ dalla direttrice, ma non può distare $0$ anche dal fuoco."},
{"t":"Se allontano il fuoco dalla direttrice, la parabola si allarga.","ok":true,"s":"Sì: più il fuoco è lontano dalla direttrice, più la parabola è aperta."}
]{% endcapture %}
{% include quiz.html domande=_qDefPar id="q-def-parabola" senza_esempi="true" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Sulla parabola o no?" %}
Il fuoco $F$ e la direttrice $d$ sono fissati. Di ogni punto conosci la distanza dal fuoco e quella dalla direttrice: quali stanno sulla parabola?
{% capture _sDefPar %}[
{"t":"Dista 5 cm da F e 5 cm da d","c":0},
{"t":"Dista 3 cm da F e 4 cm da d","c":1},
{"t":"Dista 2,5 cm da F e 2,5 cm da d","c":0},
{"t":"Sta sulla direttrice","c":1},
{"t":"Dista 10 cm da F e 10 cm da d","c":0},
{"t":"È il fuoco","c":1}
]{% endcapture %}
{% include sort.html id="sort-def-parabola" dati=_sDefPar col0="Sulla parabola" col1="Non sulla parabola" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Il vertice" %}
{% include fill-multi.html testo="Il fuoco dista $8$ cm dalla direttrice. Il vertice dista [4] cm dal fuoco e [4] cm dalla direttrice." s="Il vertice sta a metà strada: $8:2=4$ cm da una parte e $4$ cm dall'altra." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Un punto e il suo simmetrico" %}
{% include fill-multi.html testo="Il punto $P$ della parabola dista $6$ cm dalla direttrice, quindi dista [6] cm dal fuoco. Il suo simmetrico $P'$ rispetto all'asse dista [6] cm dal fuoco e [6] cm dalla direttrice." s="$P'$ è il ribaltato di $P$ rispetto all'asse: le sue distanze sono le stesse di $P$." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Riga e compasso" %}
Il fuoco $F$ è a $2$ cm dalla direttrice $d$. Tracci la retta parallela a $d$ a $1$ cm di distanza e la circonferenza di centro $F$ e raggio $1$ cm. Quanti punti hanno in comune?
{% capture _oRigaComp %}[
{"v":"a","t":"Nessuno"},
{"v":"b","t":"Uno solo: il vertice"},
{"v":"c","t":"Due, uno per parte"},
{"v":"d","t":"Infiniti"}
]{% endcapture %}
{% include mcq.html id="mcq-riga-compasso" opts=_oRigaComp ok="b" s="La circonferenza di raggio $1$ cm scende fino a $1$ cm dalla direttrice, proprio dove passa la retta: la tocca in un punto solo, a metà fra $F$ e $d$. È il vertice." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="E se il fuoco stesse sulla direttrice?" %}
{% capture _rFuocoSuD %}Se il fuoco stesse sulla direttrice, per ogni punto $P$ la distanza da $d$ sarebbe più corta di quella da $F$, tranne quando il piede della perpendicolare $H$ coincide proprio con $F$. I punti equidistanti sarebbero quindi solo quelli della retta perpendicolare a $d$ passante per $F$: la «parabola» si ridurrebbe a una retta.{% endcapture %}
{% include risposta-aperta.html id="ra-fuoco-direttrice" tipo="spiega" domanda="Nella definizione chiediamo che il fuoco non stia sulla direttrice. Che cosa succederebbe se ci stesse? Prova a disegnarlo sul quaderno." risposta=_rFuocoSuD %}
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}

{% include spoiler.html testo="Perché il fuoco si chiama così?" %}

La parabola ha una proprietà speciale, che ha dato il nome a uno dei suoi punti. Se costruisci uno specchio a forma di parabola e lo rivolgi verso il Sole, i raggi di luce arrivano tutti paralleli all'asse e, dopo aver colpito lo specchio, passano tutti per uno stesso punto: proprio il fuoco. E lì, dove si concentra tutta la luce raccolta dallo specchio, fa così caldo che si può accendere un fuoco.

Il nome lo scelse l'astronomo Giovanni Keplero, nel 1604: in latino *focus* è il focolare, il punto della casa dove si accende il fuoco (ed è proprio da *focus* che viene la nostra parola *fuoco*).

La stessa proprietà funziona anche al contrario: se nel fuoco metti una lampadina, la luce riflessa dallo specchio esce tutta parallela, in un fascio che non si allarga.

{% include figure/parabola-riflessione-figura.html %}

{% include box-note.html testo="Curiosità: la parabola e il fuoco" %}
{% include scorri.html %}
{% include scorri-slide.html img="/corsi/immagini/parabola-archimede.webp" alt="Dipinto: Archimede, sulle mura di Siracusa, dirige un grande specchio verso le navi romane, che bruciano" titolo="Gli specchi ustori di Archimede" fonte="Cherubino Cornienti, <em>Archimede incendia le navi di Marcello</em>" %}
Nel 212 a.C. i Romani assediano Siracusa. Secondo la leggenda, Archimede avrebbe incendiato le navi del console Marcello concentrando su di esse la luce del Sole con degli specchi, detti *specchi ustori* (cioè «che bruciano»). Gli storici antichi raccontano le sue macchine da guerra, ma non parlano di specchi: il racconto compare solo secoli dopo. Più o meno negli stessi anni il matematico greco Diocle scrisse un libro, *Sugli specchi ustori*, con la prima dimostrazione che uno specchio parabolico concentra la luce del Sole in un punto.

Ma si può fare davvero? Tanti specchi piani, puntati tutti sullo stesso bersaglio, fanno lo stesso lavoro di un unico grande specchio parabolico. Nel 1747 il naturalista francese Buffon, con $168$ specchi piani, incendiò del legno a circa $45$ m di distanza. Nel 2005 alcuni studenti del MIT, con $127$ specchi, hanno dato fuoco a una barca di legno a $30$ m: ferma, con il cielo limpido, dopo una decina di minuti. Contro delle navi in movimento, probabilmente, non avrebbe funzionato.
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/parabola-fiamma-olimpica.webp" alt="Un'attrice vestita da sacerdotessa, inginocchiata a Olimpia, avvicina una torcia al centro di uno specchio parabolico" titolo="La fiamma olimpica" fonte="Foto: Waerfelu, CC BY 3.0" %}
Ancora oggi la fiamma olimpica si accende così. Qualche mese prima dei Giochi, a Olimpia, davanti alle rovine del tempio di Era, un'attrice vestita da sacerdotessa avvicina la torcia al fuoco di uno specchio parabolico rivolto verso il Sole, e in pochi secondi la torcia si accende. Si fa così dai Giochi di Berlino del $1936$, e da Olimpia è partita anche la fiamma di Milano Cortina $2026$. Se il giorno della cerimonia il cielo è coperto, si usa una fiamma di riserva, accesa con il Sole durante le prove.
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/parabola-forno-solare.webp" alt="Un forno solare: uno specchio parabolico rivolto al Sole, con una pentola appoggiata nel fuoco, sul terrazzo di un monastero di montagna" titolo="I forni solari" fonte="Foto: Timothy A. Gonsalves, CC BY-SA 4.0" %}
Dove il Sole è forte e la legna è scarsa si cucina con i forni solari: uno specchio parabolico concentra la luce sulla pentola, appoggiata proprio nel fuoco. Questo è sul terrazzo del monastero di Phuktal, nel Ladakh (India), a quasi $4000$ m di quota.

Il forno solare più grande del mondo è a Odeillo, nei Pirenei francesi: decine di specchi piani mandano la luce del Sole su un enorme specchio parabolico, alto più di $50$ m, che la concentra in un cerchio di qualche decina di centimetri. Nel fuoco si superano i $3000\ ^\circ\text{C}$, abbastanza per fondere quasi tutti i metalli.
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/parabola-radiotelescopio.webp" alt="Il Sardinia Radio Telescope: una grande antenna parabolica bianca su un traliccio, contro il cielo azzurro" titolo="Antenne e radiotelescopi" fonte="Foto: Mike Peel, CC BY-SA 4.0" %}
Le antenne «paraboliche» della televisione puntano verso un satellite che sta a $36\,000$ km da noi. Le onde radio arrivano parallele, colpiscono la parabola e finiscono tutte nel fuoco, dove c'è la scatoletta che le raccoglie. Nell'antenna di casa la scatoletta non sta davanti al centro ma più in basso: la parabola di casa è un pezzo laterale di una parabola più grande, e così la scatoletta non le fa ombra.

Allo stesso modo funzionano i radiotelescopi, che ascoltano le onde radio che arrivano dallo spazio. Questo è il Sardinia Radio Telescope, vicino a Cagliari: la sua parabola ha un diametro di $64$ m.
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/parabola-newton-telescopio.webp" alt="Il piccolo telescopio a specchio di Newton: un tubo di legno su un supporto a sfera" titolo="I telescopi" fonte="Foto: Science Museum, CC BY 4.0" %}
Anche i telescopi possono raccogliere la luce con uno specchio curvo. Il primo lo costruì Isaac Newton, nel $1668$: è questo, lungo appena una quindicina di centimetri. Lo specchio di Newton, però, era una calotta di sfera, e le immagini venivano un po' sfocate, cioè proprio «fuori fuoco». Per immagini nitide lo specchio deve essere parabolico, e il primo a riuscirci bene fu l'inglese John Hadley, nel $1721$.

Oggi gli specchi dei grandi telescopi sono larghi diversi metri, e la loro forma viene lucidata con un errore più piccolo di un millesimo dello spessore di un capello.
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/parabola-capasanta.webp" alt="Una capasanta socchiusa: lungo il bordo del mantello si vedono tanti piccoli occhi scuri" titolo="Gli occhi" fonte="Foto: pubblico dominio" %}
Anche gli occhi «mettono a fuoco». I nostri lo fanno con delle lenti, la cornea e il cristallino, che piegano la luce e la concentrano sulla retina (e non hanno la forma di una parabola).

La capasanta invece ha avuto un'idea più simile a quella del telescopio. Lungo il bordo del mantello ha fino a duecento occhietti (sono i puntini scuri che vedi nella foto), e in fondo a ciascuno c'è uno specchio curvo, fatto di minuscoli cristalli quadrati, che riflette la luce e la concentra sulla retina. Non è proprio una parabola, ma fa lo stesso lavoro.
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/parabola-faro-auto.webp" alt="Il faro anteriore di un'automobile, con lo specchio riflettente dietro la lampadina" titolo="I fari delle auto" fonte="Foto: Prabhupuducherry, CC BY-SA 3.0" %}
I fari delle auto usano la parabola al contrario: la lampadina sta nel fuoco, e la luce riflessa dallo specchio esce in un fascio parallelo, che illumina lontano senza disperdersi. Sono gli abbaglianti. Gli anabbaglianti invece non devono accecare chi arriva dall'altra parte: il trucco è mettere la lampadina un po' fuori dal fuoco e schermarne una parte, così la luce esce inclinata verso il basso.

Lo stesso principio si usa nelle torce, nei proiettori e, fino all'Ottocento, nei fari per le navi.
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/parabola-microfono.webp" alt="Un microfono parabolico: un grande disco trasparente con il microfono al centro e un'impugnatura" titolo="I microfoni parabolici" fonte="Foto: victorgrigas, CC0" %}
Funziona anche con il suono. A bordo campo, durante le partite, a volte vedi dei tecnici con una specie di grande piatto trasparente: è un microfono parabolico. Il microfono sta nel fuoco, e la parabola raccoglie i suoni che arrivano da una sola direzione, per esempio il calcio al pallone o le parole di un giocatore.
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}

{% include spoiler-end.html %}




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