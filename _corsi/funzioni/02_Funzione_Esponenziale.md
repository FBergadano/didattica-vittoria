---
layout: capitolo
title: "La funzione esponenziale"
corso: "funzioni"
corso_titolo: "Le Funzioni"
materia: matematica
numero: 2
---

<cit autore="Dante, canto XXVIII del Paradiso">
L'incendio suo seguiva ogne scintilla;
ed eran tante, che'l numero loro
più che'l doppiar de li scacchi s'inmilla.
</cit>

{% include box-obiettivi.html %}
In questo capitolo conosciamo una delle funzioni più belle e importanti della Matematica: l'esponenziale. Ne studieremo le caratteristiche e alcune delle sue innumerevoli applicazioni.
{% include box-end.html %}

# Le Grandezze Esponenziali e le Grandezze Lineari

Nella citazione all'inizio del capitolo, vedi che per raccontare il numero di angeli nel Paradiso, Dante dice che il numero degli angeli "s'inmilla" (cioè aumenta) ancor più del "doppiar degli scacchi". Sta facendo riferimento a una storia antica: il mito della nascita degli scacchi. Puoi sentire il racconto di questo mito con il seguente video.  

{% include video.html id="DIPcd3dIqrM" didascalia="L'invenzione degli scacchi e le potenze di base due" %}

Questa storia ci fa comprendere quanto le potenze possano raggiungere valori sorprendentemente enormi anche con esponenti relativamente normali.  
Un'altra leggenda, che puoi scoprire cliccando qui di seguito, ci fa comprendere anche come le potenze possano raggiungere valori incredibilmente minuscoli anche per esponenti relativamente normali.

{% include spoiler.html testo="Una leggenda simile di origine cinese: il bastone dimezzato" %}
Una leggenda di origine cinese racconta di un lungo bastone, tramandato di generazione in generazione. A ogni passaggio, per ragioni rituali, il bastone viene tagliato esattamente a metà, e solo una delle due parti viene conservata e trasmessa.

Generazione dopo generazione, il bastone si accorcia sempre di più: prima metà, poi un quarto, poi un ottavo, e così via. La storia viene utilizzata per insegnare che per quanto il tempo passi qualcosa rimane sempre, per quanto piccolo: il bastone non scompare mai del tutto.

Anche qui, possiamo utilizzare le potenze per comprendere questa storia. Dopo la prima generazione un bastone lungo un metro diventerebbe lungo $\frac 12$ metro. Poi dopo due generazioni sarebbe un quarto di metro, cioè $\frac 12 \cdot \frac 12 = \left(\frac{1}{2}\right)^2$. Poi dopo un'altra generazione sarebbe un ottavo di metro, cioè $\frac 12 \cdot \frac 12 \cdot \frac 12 = \left(\frac 12\right)^3$, e così via. Alla trentesima generazione, del bastone non rimane che una molecola. Di nuovo, comprendiamo che il dimezzamento descritto può essere espresso dalle potenze. 

{% include spoiler-end.html %}


Le sorprendenti storie degli scacchi, del bastone dimezzato e degli angeli nel paradiso sono tutti esempi di <definizione>grandezze esponenziali</definizione>. <u markdown="span">Le grandezze esponenziali sono quelle che a ogni passo si **moltiplicano** o si **dividono** sempre per la stessa quantità.</u> Queste grandezze, in pochi passi, aumentano o diminuiscono in modo estremamente **veloce**: così veloce, che per noi è molto difficile da comprendere.  

Ci sorprendiamo nel vedere la crescita e la decrescita delle grandezze esponenziali perché noi siamo più abituati a un tipo di grandezze diverso: le <definizione>grandezze lineari</definizione>. <u markdown="span"> Le grandezze lineari sono quelle che a ogni passo aumentano o diminuiscono della stessa quantità, cioè in cui si somma sempre la stessa quantità a ogni passo.</u>

{% include box-imp.html testo="Lineari o esponenziali?" %}
Una grandezza è **lineare** se a ogni passo si **somma** (o si sottrae) sempre la stessa quantità.

Una grandezza è **esponenziale** se a ogni passo si **moltiplica** (o si divide) sempre per la stessa quantità, **positiva** e **diversa da** $\mathbf 1$.

{% include box-end.html %}

I motivi per cui specifichiamo che, nelle grandezze esponenziali è *positiva* e *diversa da 1*, sono i seguenti
- diciamo che deve essere positiva di modo che il segno non cambi a ogni passo, ma rimanga sempre uguale;
- diciamo che deve essere diversa da $1$ di modo che il numero realmente aumenti o diminuisca. 

{% include box-ex.html testo="Verifica Subito!" %}
{% include scorri.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-salvadanaio.webp" alt="Un salvadanaio rosa a forma di maialino, appoggiato su un mucchio di monete da un centesimo" fonte="Foto: Ken Teegardin, CC BY-SA 2.0" titolo="Quale salvadanaio scegli?" %}
Ti offrono due salvadanai magici. Nel primo, il giorno $1$ ci sono $1000$ euro, e ogni giorno se ne aggiungono altri $1000$. Nel secondo, il giorno $1$ c'è $1$ centesimo, e ogni giorno quello che c'è dentro raddoppia. Puoi prenderne uno solo, e lo apri il giorno $30$. Prima di fare i conti, quale scegli?
{% capture _oSalv %}[
{"v":"a","t":"Il primo: $1000$ euro al giorno"},
{"v":"b","t":"Il secondo: il centesimo che raddoppia"}
]{% endcapture %}
{% include mcq.html id="mcq-salvadanaio" opts=_oSalv s="Tieni a mente la tua scelta: nelle prossime slide fai i conti e scopri se ti conveniva." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Quanti passi?" %}
{% include fill-multi.html testo="Il primo salvadanaio è una grandezza [lineare], perché ogni giorno si sommano $1000$ euro. Il secondo è una grandezza [esponenziale], perché ogni giorno si moltiplica per $2$." %}

Dal giorno $1$ al giorno $30$, quanti passi fanno i due salvadanai?

{% include fill-multi.html testo="Si aggiungono $1000$ euro [29] volte, e il centesimo raddoppia [29] volte." s="Sono $29$ passi: il giorno $1$ il salvadanaio c'è già, e i passi cominciano da lì." %}

{% include spoiler.html testo="Indizio" %}
Attenzione: i passi non sono $30$. Dal giorno $1$ al giorno $2$ è passato solo un giorno. Quando si arriva al giorno $3$ ne sono passati $2$, quando si arriva al giorno $4$ ne sono passati $3$, e così via. Quanti ne sono passati quando si arriva al giorno $30$?
{% include spoiler-end.html %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Il giorno 30" %}
{% include calc-margin.html id="calcSalv" %}
Quanti euro ci sono in ciascun salvadanaio il giorno $30$?

{% include fill-multi.html grande="1" testo="Primo: $1000+1000\cdot$ [29] $=$ [30000|30.000] euro<br>Secondo: $0{,}01\cdot2$<sup>[29]</sup> $=$ [5368709,12|5368709,1|5.368.709,12] euro" s="Più di cinque milioni di euro, contro trentamila." %}
<div style="clear:both"></div>
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Il sorpasso" %}
{% include calc-margin.html id="calcSorpasso" %}
Il giorno $10$ nel secondo salvadanaio ci sono solo $5{,}12$ euro, e chi l'ha scelto si starà già pentendo. In che giorno il secondo salvadanaio supera il primo?
{% capture _oSorp %}[
{"v":"a","t":"Il giorno $15$"},
{"v":"b","t":"Il giorno $20$"},
{"v":"c","t":"Il giorno $23$"},
{"v":"d","t":"Il giorno $29$"}
]{% endcapture %}
{% include mcq.html id="mcq-sorpasso" opts=_oSorp ok="c" s="Il giorno $22$ nel secondo ci sono $0{,}01\cdot2^{21}=20\,971{,}52$ euro, contro $22\,000$; il giorno $23$ ce ne sono $0{,}01\cdot2^{22}=41\,943{,}04$, contro $23\,000$. Da lì in poi il primo non lo riprende più." %}

{% include spoiler.html testo="Indizio" %}
Scrivi i primi giorni in funzione del numero del giorno $x$:
<table>
<thead><tr><th>Giorno</th><th>Primo (€)</th><th>Secondo (€)</th></tr></thead>
<tbody>
<tr><td>$1$</td><td>$1000\cdot1$</td><td>$0{,}01=0{,}01\cdot2^0$</td></tr>
<tr><td>$2$</td><td>$1000\cdot2$</td><td>$0{,}02=0{,}01\cdot2^1$</td></tr>
<tr><td>$3$</td><td>$1000\cdot3$</td><td>$0{,}04=0{,}01\cdot2^2$</td></tr>
<tr><td>$4$</td><td>$1000\cdot4$</td><td>$0{,}08=0{,}01\cdot2^3$</td></tr>
<tr><td>$x$</td><td>$1000\cdot x$</td><td>$0{,}01\cdot2^{x-1}$</td></tr>
</tbody>
</table>

Nel secondo salvadanaio l'esponente è sempre uno in meno del giorno. Con la calcolatrice (tasto $x^y$) prova i giorni proposti e confronta i due salvadanai.
{% include spoiler-end.html %}
<div style="clear:both"></div>
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}

Raccogliamo le caratteristiche delle grandezze lineari ed esponenziali nella seguente tabella.

| | Grandezza lineare | Grandezza esponenziale |
|---|---|---|
| A ogni passo | si somma lo stesso numero $m$ | si moltiplica per lo stesso numero $a$ |
| Aumenta se | $m>0$ | $a>1$ |
| Diminuisce se | $m<0$ | $0<a<1$ |
| Un esempio che aumenta | $1,\ 3,\ 5,\ 7,\ 9,\dots$ (ogni volta $+2$) | $1,\ 2,\ 4,\ 8,\ 16,\dots$ (ogni volta $\cdot\,2$) |
| Un esempio che diminuisce | $16,\ 14,\ 12,\ 10,\dots$ (ogni volta $-2$) | $16,\ 8,\ 4,\ 2,\dots$ (ogni volta $\cdot\,\frac12$) |
| Per riconoscerla | la **differenza** fra un valore e il precedente è sempre la stessa | il **rapporto** fra un valore e il precedente è sempre lo stesso |
| Dopo $x$ passi, partendo da $q$ | $q+m\cdot x$ | $q\cdot a^x$ |

{% include box-anim.html %}
Guarda come crescono, passo dopo passo, la grandezza lineare $1,\ 3,\ 5,\ 7,\dots$ e quella esponenziale $1,\ 2,\ 4,\ 8,\dots$ della tabella. All'inizio sembrano andare di pari passo, ma tieni d'occhio la scala.

{% include lab-virtuali/lineare-esponenziale-lab.html %}
{% include box-end.html %}

{% include box-ex.html testo="Verifica Subito!" %}
{% include scorri.html %}
{% include scorri-slide.html %}
{% capture _qLinExp %}[
{"t":"Un taxi costa 3 euro alla partenza, più 2 euro per ogni chilometro. Il prezzo della corsa è una grandezza lineare.","ok":true,"s":"Sì: a ogni chilometro si sommano sempre 2 euro."},
{"t":"Hai 100 euro e ne spendi 5 ogni settimana. I tuoi risparmi sono una grandezza esponenziale, perché diminuiscono.","ok":false,"s":"No: ogni settimana si sottraggono sempre 5 euro, quindi sono una grandezza lineare. Anche le grandezze lineari possono diminuire."},
{"t":"Mandi un video a 3 amici. Ognuno di loro lo manda ad altre 3 persone, e ognuna di queste ad altre 3. Il numero di persone che ricevono il video a ogni passaggio è una grandezza esponenziale.","ok":true,"s":"Sì: 3, 9, 27… A ogni passaggio si moltiplica per 3. È così che un video diventa virale."}
]{% endcapture %}
{% include quiz.html domande=_qLinExp id="q-lin-exp" senza_esempi="true" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Quali di queste grandezze sono lineari, e quali esponenziali?
{% capture _sLinExp %}[
{"t":"L'altezza di una candela che si accorcia di 2 cm ogni ora","c":0},
{"t":"Il numero di batteri nello yogurt, se raddoppia ogni ora","c":1},
{"t":"Le pagine lette, se ne leggi 20 al giorno","c":0},
{"t":"La caffeina nel sangue, che si dimezza ogni 5 ore circa","c":1}
]{% endcapture %}
{% include sort.html id="sort-lin-exp" dati=_sLinExp col0="Lineari" col1="Esponenziali" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Gli antenati" %}
A ogni generazione, andando indietro, il numero dei tuoi antenati raddoppia.

{% include fill-multi.html testo="Hai 2 genitori, 4 nonni, [8] bisnonni e [16] trisnonni." s="Andando indietro di dieci generazioni gli antenati sono già $2^{10}=1024$." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Il foglio piegato" %}
{% include calc-margin.html id="calcFoglio" %}
Un foglio di carta è spesso circa $0{,}1\ \text{mm}$. Ogni volta che lo pieghi a metà, lo spessore raddoppia.

{% include fill-multi.html testo="Dopo 1 piega è spesso 0,2 mm, dopo 2 pieghe [0,4] mm, dopo 3 pieghe [0,8] mm." s="Prova davvero con un foglio di quaderno: dopo 6 o 7 pieghe non riuscirai più ad andare avanti." %}
<div style="clear:both"></div>
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Formalizza" %}
Come fai a scrivere lo spessore del foglio dopo $x$ pieghe?

{% include fill-multi.html grande="1" testo="Spessore $=0{,}1\cdot2$<sup>[x]</sup> mm" s="Si parte da $0{,}1\ \text{mm}$ e a ogni piega si moltiplica per $2$: dopo $x$ pieghe si è moltiplicato $x$ volte per $2$." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="E se lo pieghi 42 volte?" %}
Immagina di riuscire a piegare a metà $42$ volte un foglio spesso $0{,}1\ \text{mm}$. Secondo te, fin dove arriverebbe? (Non servono conti: prova a indovinare.)
{% capture _oFoglio %}[
{"v":"a","t":"Al soffitto della classe"},
{"v":"b","t":"In cima alla Mole Antonelliana"},
{"v":"c","t":"In cima all'Everest"},
{"v":"d","t":"Oltre la Luna"}
]{% endcapture %}
{% include mcq.html id="mcq-foglio-luna" opts=_oFoglio ok="d" s="Lo spessore è $0{,}1\ \text{mm}\cdot 2^{42}$, cioè circa $440\,000\ \text{km}$. La Luna è in media a $384\,000\ \text{km}$ da noi." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Troppi antenati" %}
Hai $2$ genitori, $4$ nonni, $8$ bisnonni: a ogni generazione, andando indietro, il numero raddoppia. Trenta generazioni fa, cioè circa $800$ anni fa, avresti dunque $2^{30}$ antenati: più di un miliardo. Ma a quell'epoca sulla Terra vivevano circa $400$ milioni di persone.

{% capture _rAntenati %}Molti di quegli antenati sono la stessa persona, contata più volte. Se due miei antenati erano cugini, anche alla lontana, avevano dei nonni o dei bisnonni in comune, che nell'albero genealogico compaiono più volte. Il raddoppio quindi vale solo per le generazioni vicine. E per lo stesso motivo siamo tutti parenti, se andiamo abbastanza indietro.{% endcapture %}
{% include risposta-aperta.html id="ra-antenati" tipo="spiega" domanda="Come è possibile? Prova a dare una spiegazione." risposta=_rAntenati %}
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}

{% include spoiler.html testo="Curiosità: Grandezze Esponenziali nell'Arte, nella Natura, nella Letteratura" %}

Abbiamo compreso che ciò che caratterizza le grandezze esponenziali è il fatto che crescano o decrescano in modo sorprendentemente veloce. Questa caratteristica è estremamente utile in Natura, ma il suo fascino è stato utilizzato anche nell'Arte, nella Musica, nella Letteratura e persino nella cultura popolare, come gioco grafico.
### Le Grandezze Esponenziali negli Esseri Viventi
Gli esponenziali trovano una miriade di esempi nel contesto biologico.   
Alcune specie di animali e di vegetali riescono a riprodursi moltiplicando a ogni generazione il numero degli individui e aumentando così in modo esponenziale (finché non giungono a un limite): ad esempio, le ninfee o i batteri. Altri vegetali sfruttano la crescita e la decrescita esponenziale in modo ancora più sorprendente, per aumentare la loro superficie e quindi il numero dei semi che possono offrire al vento. Lo stesso succede con i nostri polmoni, dove sulla superficie degli alveoli avviene lo scambio tra ossigeno e anidride carbonica: per massimizzare lo scambio, la trachea si divide in bronchi, che si dividono in canali ancora più piccoli, fino agli alveoli.

{% include box-note.html testo="Curiosità: Grandezze esponenziali nella Natura" %}
{% include scorri.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-ninfee.webp" alt="Claude Monet, Ninfee: uno stagno coperto di ninfee" titolo="Le ninfee" fonte="Claude Monet, <em>Ninfee</em>" %}
Il numero delle ninfee in un lago aumenta in modo esponenziale.
Un seme di ninfea arriva in un lago perché un uccello lo ha mangiato e poi espulso con le feci proprio in quel lago, oppure perché un altro lago contenente ninfee ha esondato fino a invadere un altro lago (oppure, più banalmente, per opera degli umani). Dopodiché la ninfea cresce, fiorisce e libera all'incirca $750$ semi. Di questi, solo pochissimi, diciamo $9$, si trasformano in altre ninfee. Quindi da una ninfea madre abbiamo ottenuto $1+9=10$ ninfee. Nella fase riproduttiva successiva ciascuna delle nuove ninfee genererà altre $9$ ninfee, e anche la ninfea madre tornerà a essere pronta per generarne altre: alla seconda generazione avremo quindi $10\cdot 10=100$ ninfee. E poi ciascuna di esse genererà altre ninfee, e così via. Se ogni ninfea occupa circa $1\ \text{m}^2$ di lago:

| Generazione | Ninfee | Superficie coperta |
|---|---|---|
| $0$ | $1$ | $1\ \text{m}^2$ |
| $1$ | $10$ | $10\ \text{m}^2$ |
| $2$ | $10^2=100$ | $100\ \text{m}^2$ |
| $3$ | $10^3=1000$ | $1000\ \text{m}^2$ |
| $6$ | $10^6$ | $1\ \text{km}^2$ |
| $9$ | $10^9$ | $1000\ \text{km}^2$ |
| $12$ | $10^{12}$ | $1\,000\,000\ \text{km}^2$ |

Quindi, dopo $9$ generazioni avremo un miliardo di ninfee, sufficienti a coprire tutta la superficie del Lago di Garda ($368\ \text{km}^2$). A questo punto, basteranno altre $3$ generazioni per coprire il lago più grande del mondo: il Mar Caspio ($371\,000\ \text{km}^2$).
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-ninfee.webp" alt="Claude Monet, Ninfee: uno stagno coperto di ninfee" titolo="L'indovinello delle ninfee" fonte="Claude Monet, <em>Ninfee</em>" %}
In uno stagno c'è una ninfea. Ogni giorno le ninfee raddoppiano, e dopo $30$ giorni coprono tutto lo stagno. In che giorno ne coprivano metà?

{% include spoiler.html testo="Mostra la risposta" %}
Il giorno $29$. Basta un raddoppio per passare da metà stagno allo stagno intero. Andiamo all'indietro, dividendo ogni volta per $2$:

| Giorno | Parte dello stagno coperta |
|---|---|
| $30$ | tutto lo stagno |
| $29$ | $\frac12$ |
| $28$ | $\frac14$ |
| $27$ | $\frac18$ |
| $26$ | $\frac1{16}$ |
| $25$ | $\frac1{32}$ |

Il giorno $25$, a cinque giorni dalla fine, chi guardava lo stagno avrebbe detto che c'era ancora tantissimo spazio. È per questo che le grandezze esponenziali ci colgono sempre di sorpresa.
{% include spoiler-end.html %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-albero.webp" alt="I rami spogli di una grande quercia contro il cielo azzurro" titolo="Gli alberi" fonte="Foto: Philippe hirou, CC BY 4.0" %}
Guarda un albero d'inverno, senza foglie. Il tronco si divide in pochi rami grossi, ognuno di questi si divide in rami più piccoli, che a loro volta si dividono in rametti, e così via. In una grande quercia, più o meno, ogni ramo si divide in $2$ e la divisione si arresta dopo circa $17$ divisioni. Quindi i rami più piccoli sono, in una grande quercia, circa $2^{17}=131\,072$. Ognuno di quei rami porterà foglie e ghiande, cariche di semi. Così, l'albero sarà capace di dare vita a moltissimi altri alberi.

Al contrario, a ogni divisione il diametro del ramo (a partire dal tronco) diventa circa $0{,}7$ volte quello di prima, cioè si divide per circa $1{,}4$ (lo aveva già notato Leonardo da Vinci). Pertanto, i rami finali hanno un diametro circa uguale a $0{,}7^{17}\approx 0{,}003$ volte quello del tronco: se il tronco ha un diametro di $1$ metro, i rami finali hanno un diametro di circa $3$ millimetri.

| Divisione | Numero dei rami | Diametro di ogni ramo |
|---|---|---|
| $0$ (il tronco) | $1$ | $1\ \text{m}$ |
| $1$ | $2$ | $70\ \text{cm}$ |
| $2$ | $2^2=4$ | $0{,}7^2\ \text{m}\approx 50\ \text{cm}$ |
| $3$ | $2^3=8$ | $0{,}7^3\ \text{m}\approx 35\ \text{cm}$ |
| $10$ | $2^{10}=1024$ | $0{,}7^{10}\ \text{m}\approx 3\ \text{cm}$ |
| $17$ | $2^{17}=131\,072$ | $0{,}7^{17}\ \text{m}\approx 3\ \text{mm}$ |
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-broccolo.webp" alt="Un broccolo intero e uno tagliato a metà, con il gambo che si divide in gambi sempre più piccoli" titolo="Il broccolo" fonte="Foto: Fir0002, GFDL 1.2" %}
Guarda il broccolo tagliato a metà, a destra: il gambo si divide in gambi più piccoli, che si dividono in gambi ancora più piccoli, e così via. In cima a tutto ci sono i puntini verdi: ogni puntino è un bocciolo, cioè un fiore non ancora sbocciato. Se lasciassimo il broccolo nell'orto, ogni bocciolo diventerebbe un fiorellino giallo, e ogni fiore un piccolo baccello capace di contenere circa $20$ semi. Partendo da un gambo che si divide in circa $30$ cimette, che a loro volta si dividono in circa $5$ gambi più piccoli ciascuna, e così via per altre $4$ divisioni, si ottengono circa $20\,000$ boccioli, cioè potenzialmente circa $400\,000$ semi.

| Divisione | Gambi |
|---|---|
| $0$ | $1$ (il gambo principale) |
| $1$ | $30$ cimette |
| $2$ | $30\cdot 5=150$ |
| $3$ | $30\cdot 5^2=750$ |
| $4$ | $30\cdot 5^3=3750$ |
| $5$ | $30\cdot 5^4=18\,750$ boccioli |
| semi | $18\,750\cdot 20=375\,000$ |

{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-polmoni-schema.svg" alt="Schema dell'albero dei bronchi: la trachea si divide in due bronchi, ognuno in due, e così via, fino agli alveoli" titolo="Un albero dentro di te" %}
Dentro i tuoi polmoni c'è un albero rovesciato. Quando respiri, l'aria finisce nei polmoni, dove l'ossigeno passa nei capillari sanguigni.
Per massimizzare questo scambio di ossigeno, c'è bisogno che l'aria contenuta nella trachea finisca in moltissimi capillari diversi. La trachea si divide quindi in due canali principali detti bronchi, ciascuno dei quali si divide ulteriormente in due, eccetera eccetera, fino ad avere un numero gigantesco di minuscoli canali. Ognuno di questi canali finisce in un grappolo di sacchettini, gli alveoli, che sono a contatto con i capillari. Dopo $23$ divisioni abbiamo ottenuto $2^{23}$ canali, cioè più di $8$ milioni di grappoli di alveoli: in tutto, circa $400$ milioni di alveoli.

| Divisione | Canali |
|---|---|
| $0$ (la trachea) | $1$ |
| $1$ (i bronchi) | $2$ |
| $2$ | $2^2=4$ |
| $3$ | $2^3=8$ |
| $10$ | $2^{10}=1024$ |
| $16$ | $2^{16}=65\,536$ |
| $23$ | $2^{23}=8\,388\,608$ |

{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}

### Le Grandezze Esponenziali nell'Arte

Come abbiamo detto, le grandezze esponenziali crescono e decrescono con una regolarità costante: a ogni passo, la grandezza si moltiplica o si divide <u markdown="span">sempre della **stessa** quantità</u>. Questo permette quindi di organizzare figure che contengano questa regolarità e che risultano perciò molto affascinanti.

{% include box-note.html testo="Esponenziali nell'Arte" %}
{% include scorri.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-droste.webp" alt="Una vecchia scatola di cacao Droste: un'infermiera regge un vassoio con sopra la stessa scatola" titolo="L'effetto Droste" %}
Sulla scatola del cacao Droste c'è un'infermiera che porta un vassoio con sopra… la stessa scatola, con la stessa infermiera, che porta la stessa scatola, e così via. Ogni copia è circa sette volte più piccola della precedente. Una scatola alta $10\ \text{cm}$:

| Copia | Altezza |
|---|---|
| $0$ (la scatola vera) | $10\ \text{cm}$ |
| $1$ | $10:7\approx 1{,}4\ \text{cm}$ |
| $2$ | $10:7^2\approx 2\ \text{mm}$ |
| $3$ | $10:7^3\approx 0{,}3\ \text{mm}$ |
| $4$ | $10:7^4\approx 0{,}04\ \text{mm}$ |
| $5$ | $10:7^5\approx 0{,}006\ \text{mm}$ |

Dopo appena cinque copie la scatola è diventata $7^5=16\,807$ volte più piccola: grande come una cellula. Questo gioco di immagini dentro le immagini si chiama, appunto, effetto Droste, e lo usano spesso pittori (come Escher), fotografi e registi.
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-vache-qui-rit.webp" alt="Una scatola di Vache qui rit: la mucca rossa che ride porta come orecchini due scatole di formaggio" titolo="La mucca con gli orecchini" fonte="Foto: Rc1959, CC BY-SA 4.0" %}
Anche la pubblicità usa l'effetto Droste. La mucca rossa della *Vache qui rit*, il formaggino francese, porta come orecchini due scatole di formaggio, su cui c'è disegnata la stessa mucca, con i suoi due orecchini, su cui c'è la stessa mucca… Qui le grandezze esponenziali sono due: a ogni livello il numero delle mucche raddoppia (ogni mucca ha due orecchini), mentre la loro grandezza si divide, diciamo per $10$. Se la testa della mucca sulla scatola è grande $5\ \text{cm}$:

| Livello | Mucche | Grandezza di ogni mucca |
|---|---|---|
| $0$ | $1$ | $5\ \text{cm}$ |
| $1$ | $2$ | $5\ \text{mm}$ |
| $2$ | $2^2=4$ | $0{,}5\ \text{mm}$ |
| $3$ | $2^3=8$ | $0{,}05\ \text{mm}$ |
| $10$ | $2^{10}=1024$ | $5:10^{10}\ \text{cm}$ |

Al decimo livello ci sono più di mille mucche, ognuna più piccola di un atomo.
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Ummagumma dei Pink Floyd" %}
Nel 1969 i Pink Floyd pubblicarono l'album *Ummagumma*. Sulla copertina ci sono i quattro musicisti in una stanza, e appeso al muro c'è un quadro con la stessa foto: gli stessi quattro musicisti, nella stessa stanza, con lo stesso quadro appeso al muro, e così via. A ogni copia la foto diventa più piccola, sempre della stessa proporzione, e i quattro musicisti si scambiano di posto, come se giocassero a rincorrersi dentro la copertina.

[Guarda la copertina su Wikipedia](https://en.wikipedia.org/wiki/Ummagumma).
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Il volto della guerra" %}
Nel 1940, mentre in Europa cominciava la Seconda guerra mondiale, Salvador Dalí dipinse *Il volto della guerra* (*El Rostro de la Guerra*): una testa scavata, come un teschio, in mezzo a un deserto, circondata da serpenti. Nelle orbite degli occhi e nella bocca ci sono altre teste uguali, che hanno a loro volta nelle orbite e nella bocca altre teste uguali, e così via, senza fine. Ogni testa ne contiene tre, sempre più piccole: è la morte che si moltiplica e si ripete dentro sé stessa.

[Guarda il quadro sul sito del Museo Boijmans Van Beuningen di Rotterdam](https://www.boijmans.nl/en/collection/artworks/4058/le-visage-de-la-guerre), dove è conservato.
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Sempre più piccolo" %}
Maurits Cornelis Escher, artista olandese, amava i disegni che si ripetono all'infinito. In *Sempre più piccolo* (1956) ci sono delle lucertole che si incastrano perfettamente fra loro, senza lasciare spazi vuoti. Andando dal bordo verso il centro, a ogni giro le lucertole diventano grandi la metà e il loro numero raddoppia: il disegno potrebbe continuare all'infinito, ed Escher lo portò avanti finché le lucertole erano abbastanza grandi da poter essere incise nel legno.

[Guarda l'opera sul sito della National Gallery of Art di Washington](https://www.nga.gov/artworks/54270-smaller-and-smaller).
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-matrioska.webp" alt="Una matrioska aperta: cinque bambole di legno dipinte, una dentro l'altra, sempre più piccole" titolo="La matrioska" fonte="Foto: Fanghong e Gnomz007, CC BY-SA 3.0" %}
La matrioska è la bambola di legno russa che si apre in due: dentro c'è un'altra bambola uguale, più piccola, che si apre e ne contiene un'altra ancora più piccola, e così via, fino all'ultima, piena, grande come un'unghia. Le bambole sono tutte uguali tranne che per la grandezza, e ognuna è più piccola della precedente più o meno sempre nella stessa proporzione. Una matrioska vera si deve fermare dopo poche bambole, perché il legno non si può intagliare all'infinito; ma è il gioco dell'effetto Droste, che si può tenere in mano.
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}


### Le Grandezze Esponenziali nella Letteratura 

L'idea di una grandezza che si moltiplica indefinitamente aumentando in modo vertiginoso, ha affascinato diversi autori, così come quella di una grandezza che contiene se stessa. Si possono quindi trovare esempi di utilizzo nella Letteratura e nel Cinema. Ne propongo alcuni molto famosi.

{% include box-note.html testo="Esponenziali nella Letteratura e nel Cinema" %}
{% include scorri.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-socrate-alcibiade.webp" alt="Dipinto: Socrate trascina via il giovane Alcibiade da una stanza piena di lusso e piaceri" titolo="Socrate e l'occhio dell'altro" fonte="Jean-Baptiste Regnault, <em>Socrate strappa Alcibiade dalle braccia del piacere</em> (1791)" %}
Nell'*Alcibiade primo* di Platone, Socrate fa notare al giovane Alcibiade che, quando guardiamo da vicino l'occhio di un'altra persona, nella pupilla vediamo riflesso il nostro volto, piccolissimo, come in uno specchio. (Per questo in greco la pupilla si chiamava *kore*, cioè "fanciulla", e in latino *pupilla*, cioè "bambolina".) Allo stesso modo, dice Socrate, un'anima può conoscere sé stessa solo guardandosi in un'altra anima.

Ora immagina due persone che si guardano negli occhi a $30\ \text{cm}$ di distanza: nel mio occhio c'è il tuo volto, nel cui occhio c'è il mio volto, nel cui occhio c'è di nuovo il tuo… L'occhio funziona come uno specchio curvo, e a quella distanza ogni riflesso è circa $80$ volte più piccolo del precedente:

| Riflesso | Grandezza del volto |
|---|---|
| $0$ (il volto vero) | $20\ \text{cm}$ |
| $1$ | $20:80=0{,}25\ \text{cm}=2{,}5\ \text{mm}$ |
| $2$ | $20:80^2\approx 0{,}03\ \text{mm}$ |
| $3$ | $20:80^3\approx 0{,}0004\ \text{mm}$ |

Al terzo riflesso il volto è più piccolo della lunghezza d'onda della luce: anche con una lente d'ingrandimento, sarebbe ormai impossibile distinguerlo.
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-queneau.webp" alt="Il libro di Queneau, con le pagine tagliate a strisce, una per verso" titolo="Centomila miliardi di poesie" fonte="Foto: Thomas Guest, CC BY 2.0" %}
Nel 1961 lo scrittore francese Raymond Queneau pubblicò un libro di sole $10$ pagine. Su ogni pagina c'è un sonetto, cioè una poesia di $14$ versi, e ogni pagina è tagliata in $14$ strisce, una per verso. Così puoi girare le strisce una alla volta e comporre un sonetto nuovo, prendendo ogni verso da una pagina diversa. Quanti sonetti puoi leggere?

| Versi scelti | Sonetti possibili |
|---|---|
| il $1^\circ$ verso | $10$ |
| i primi $2$ versi | $10\cdot 10=100$ |
| i primi $3$ versi | $10\cdot10\cdot10=1000$ |
| … | … |
| tutti i $14$ versi | $10^{14}=100\,000\,000\,000\,000$ |

Centomila miliardi di sonetti, in un libro di $10$ pagine. Leggendone uno al minuto, giorno e notte, ci vorrebbero circa $190$ milioni di anni.
{% include scorri-slide-end.html %}
{% include scorri-slide.html img="/corsi/immagini/esponenziale-giardino.webp" alt="Un sentiero sotto un pergolato di viti che si divide in due" titolo="Un libro infinito: Il giardino dei sentieri che si biforcano" fonte="Foto: Norbert Nagel, CC BY-SA 4.0" %}
Nel racconto *Il giardino dei sentieri che si biforcano*, lo scrittore argentino Jorge Luis Borges immagina un antico saggio cinese, Ts'ui Pên, che aveva scritto un romanzo infinito. Ts'ui Pên lo aveva lasciato con queste parole:

> Lascio ai diversi futuri (non a tutti) il mio giardino dei sentieri che si biforcano.

Il giardino è il romanzo stesso. Nei romanzi normali, quando un personaggio si trova davanti a una scelta, ne prende una e scarta le altre. Nel romanzo di Ts'ui Pên le prende tutte contemporaneamente, e ognuna fa nascere una storia diversa, che a sua volta si biforca.

| Bivi | Storie |
|---|---|
| $1$ | $2$ |
| $2$ | $2^2=4$ |
| $3$ | $2^3=8$ |
| $10$ | $2^{10}=1024$ |
| $20$ | $2^{20}=1\,048\,576$ |
| $30$ | $2^{30}=1\,073\,741\,824$ |

Dopo $30$ bivi le storie sono più di un miliardo.
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Bandersnatch" %}
Il giardino di Borges oggi esiste davvero, su Netflix: è *Bandersnatch*, un film interattivo della serie *Black Mirror* (2018). Di tanto in tanto lo schermo si ferma, e sei tu a scegliere che cosa farà il protagonista, quasi sempre fra due possibilità. Per far funzionare tutte le combinazioni gli autori hanno dovuto girare più di $5$ ore di film, divise in circa $250$ pezzi, anche se una visione dura in media un'ora e mezza. Se ogni scelta portasse a due strade sempre diverse, i percorsi sarebbero:

| Scelte fatte | Percorsi possibili |
|---|---|
| $1$ | $2$ |
| $5$ | $2^5=32$ |
| $10$ | $2^{10}=1024$ |
| $20$ | $2^{20}$, più di un milione |

Per questo gli autori fanno spesso riunire le strade: i finali principali sono cinque, ma i percorsi possibili per arrivarci sono comunque milioni. Te lo consiglio: è carino.
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}
{% include spoiler-end.html %}



# Definizione della funzione esponenziale

La Matematica --- con il suo solito linguaggio così astratto --- parla, invece che di "grandezze esponenziali", di <definizione>funzione esponenziale</definizione>.

Per parlare di funzione esponenziale si deve specificare
- qual è il numero per cui si vuole moltiplicare, a ogni passo;
- il numero di passi.

Il numero per cui si moltiplica, a ogni passo, si chiama <definizione>base</definizione> dell'esponenziale. Spesso lo indicheremo, genericamente, con la lettera $a$, ma può corrispondere a un qualsiasi numero positivo diverso da $1$. Invece, il numero di passi è la vera variabile della nostra funzione, e perciò la indichiamo (come sempre) con $x$.

{% include box-imp.html testo="La funzione esponenziale"%}
La funzione esponenziale *in base* $a$ si indica così:
{% include eq-annotated.html
   id="exp-def"
   formula="f(x) = a^x"
   frammenti="f(x)|a|x"
   etichette="funzione esponenziale in base a|base dell'esponenziale (il numero per cui si moltiplica a ogni passo)|variabile della funzione (il numero di passi)"
   posizioni="alto|basso|alto"
%}
Questa funzione associa, a ogni numero $x$, il numero $a^x$, per un certo valore della base $a$ <u markdown="span">**positivo** e **diverso da** $\mathbf 1$</u>. 

{% include box-end.html %}

Ecco alcune rappresentazioni con gli insiemi, per alcuni valori di $a$:

{% include lab-virtuali/insiemi-esponenziale.html %}

{% include box-ex.html testo="Verifica Subito!" %}
{% include scorri.html %}
{% include scorri-slide.html %}
Quali di queste sono funzioni esponenziali?
{% capture _sDefEsp %}[
{"t":"$f(x)=2^x$","c":0},
{"t":"$f(x)=x^2$","c":1},
{"t":"$f(x)=\\left(\\frac13\\right)^x$","c":0},
{"t":"$f(x)=1^x$","c":1},
{"t":"$f(x)=10^x$","c":0},
{"t":"$f(x)=(-2)^x$","c":1}
]{% endcapture %}
{% include sort.html id="sort-def-esp" dati=_sDefEsp col0="Esponenziali" col1="Non esponenziali" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
{% capture _qDefEsp %}[
{"t":"In $f(x)=5^x$ la base è $5$ e la variabile è $x$.","ok":true,"s":"Sì: $5$ è il numero per cui si moltiplica a ogni passo, $x$ è il numero di passi."},
{"t":"$f(x)=x^3$ è una funzione esponenziale, perché c'è un esponente.","ok":false,"s":"No: in $x^3$ la variabile è nella base, e l'esponente è fisso. Nella funzione esponenziale è il contrario: la base è fissa e la variabile è all'esponente."},
{"t":"$f(x)=1^x$ non è una funzione esponenziale, perché vale sempre $1$.","ok":true,"s":"Sì: moltiplicando sempre per $1$ il valore non cambia mai. Per questo la base deve essere diversa da $1$."},
{"t":"In $f(x)=\\left(\\frac12\\right)^x$, a ogni passo il valore si dimezza.","ok":true,"s":"Sì: moltiplicare per $\\frac12$ è come dividere per $2$."}
]{% endcapture %}
{% include quiz.html domande=_qDefEsp id="q-def-esp" senza_esempi="true" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Considera la funzione $f(x)=3^x$.

{% include fill-multi.html testo="$f(1)=$ [3], $\quad f(2)=$ [9], $\quad f(3)=$ [27], $\quad f(4)=$ [81]." s="A ogni passo si moltiplica per $3$: $3$, $9$, $27$, $81$." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
{% capture _rBaseUno %}Se la base fosse $1$, a ogni passo moltiplicherei per $1$, e il valore resterebbe sempre lo stesso: $1^x=1$ per qualunque $x$. Non sarebbe una grandezza che cresce o diminuisce, ma una costante. Per questo nella definizione si chiede che la base sia diversa da $1$.{% endcapture %}
{% include risposta-aperta.html id="ra-base-uno" tipo="spiega" domanda="Perché nella definizione di funzione esponenziale chiediamo che la base sia diversa da $1$?" risposta=_rBaseUno %}
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}

## Passi interi, negativi e frazionari

Finora abbiamo contato i passi con i numeri naturali: un passo, due passi, tre passi… Ma cosa succede se consideriamo un numero negativo di passi o una frazione di passo? Proviamo a capirlo partendo sempre dalla stessa idea: <u markdown="span">a ogni passo si **moltiplica** sempre per lo stesso numero $a$</u>.

{% include box-anim.html %}
Partiamo da $1$ e prendiamo come base $a=2$: ogni passo avanti moltiplica per $2$. Dopo $x$ passi siamo arrivati a $2^x$.

{% include lab-virtuali/passi-esponenziale-lab.html verso="avanti" %}
{% include box-end.html %}

### Quando $x$ è zero

{% include margin-note.html testo="nessun passo: resta 1" %}
E se i passi sono zero? Se non faccio nessun passo, non moltiplico per niente, e resto dove sono partito, cioè a $1$. Non moltiplicare per niente è come moltiplicare per $1$: il numero non cambia.
{% include margin-note-end.html %}

{% include box-imp.html testo="Esponente zero" %}
<u markdown="span">Qualunque base $a$ elevata a $0$ dà $1$</u>:

$$a^0=1.$$

{% include box-end.html %}

### Quando $x$ è un numero negativo

{% include margin-note.html testo="passo indietro: divido per a" %}
Un passo indietro è il contrario di un passo avanti. Se un passo avanti moltiplica per $a$, un passo indietro deve disfare quello che ha fatto il passo avanti, e quindi **divide** per $a$. Partendo da $1$, con un passo indietro arrivo a $1:a$, con due passi indietro a $1:a:a$, e così via:

$$a^{-1}=\frac1a,\qquad a^{-2}=\frac1{a\cdot a}=\frac1{a^2},\qquad a^{-3}=\frac1{a^3},\ \ldots$$

{% include margin-note-end.html %}

{% include box-anim.html %}
Il pallino parte da $x=3$ e torna indietro, un passo alla volta. Guarda che cosa succede quando arriva a zero e prosegue oltre.

{% include lab-virtuali/passi-esponenziale-lab.html verso="indietro" %}
{% include box-end.html %}

Per esempio, $2^{-1}=\frac12$, $2^{-2}=\frac14$, $2^{-3}=\frac18$: con la base $2$, ogni passo indietro dimezza.

{% include box-imp.html testo="Esponente negativo" %}
<u markdown="span">Un esponente negativo vuol dire **dividere** invece di moltiplicare</u>:

$$a^{-n}=\frac1{a^n}=\left(\frac1a\right)^n.$$

{% include box-end.html %}

{% include box-warn.html testo="Il segno meno all'esponente" %}
Un esponente negativo **non** rende negativo il risultato: $2^{-3}=\frac18$, non $-8$. Il segno meno all'esponente dice soltanto che i passi si fanno all'indietro, e quindi che si divide invece di moltiplicare.
{% include box-end.html %}

### Quando $x$ è una frazione

{% include margin-note.html testo="due mezzi passi fanno un passo intero" %}
Che cosa vuol dire fare mezzo passo? Prendiamo ancora la base $2$, in cui un passo intero moltiplica per $2$, e spezziamo questo passo in due metà uguali. Ogni mezzo passo moltiplicherà per un numero che ancora non conosciamo: chiamiamolo $b$.

Se faccio i due mezzi passi uno dopo l'altro, moltiplico prima per $b$ e poi ancora per $b$. Ma due mezzi passi fanno un passo intero, che moltiplica per $2$. Quindi deve essere

$$b\cdot b=2.$$

Il numero positivo che, moltiplicato per sé stesso, dà $2$ è $\sqrt2$. Perciò mezzo passo moltiplica per $\sqrt2\approx1{,}41$, e $2^{\frac12}=\sqrt2$.
{% include margin-note-end.html %}

{% include lab-virtuali/mezzo-passo-lab.html %}

Lo stesso ragionamento vale con qualunque base e qualunque frazione di passo.
{% include box-imp.html testo="Esponente frazionario" %}
<u markdown="span">Un esponente frazionario vuol dire fare una **radice**</u>:

$$a^{\frac1n}=\sqrt[n]a,\qquad a^{\frac mn}=\left(\sqrt[n]a\right)^m=\sqrt[n]{a^m}.$$

{% include box-end.html %}
Ecco anche perché la base deve essere positiva: con $a=-4$, mezzo passo dovrebbe moltiplicare per un numero che, moltiplicato per sé stesso, dà $-4$. Ma nessun numero, moltiplicato per sé stesso, dà un risultato negativo: $(-4)^{\frac12}$ non esiste.



{% include spoiler.html testo="Approfondimento: e se l'esponente è un numero irrazionale?" %}
Che cosa vuol dire $2^{\sqrt2}$? Un numero irrazionale come $\sqrt2=1{,}41421\ldots$ non si può scrivere come frazione, quindi non possiamo spezzare il passo in parti uguali. Però possiamo avvicinarci a $\sqrt2$ quanto vogliamo con numeri decimali finiti, che invece sono frazioni: $1{,}4=\frac{14}{10}$, $1{,}41=\frac{141}{100}$, e così via. E per le frazioni sappiamo già che cosa fare. Con la calcolatrice:

| $x$ | $2^x$ |
|---|---|
| $1{,}4$ | $2{,}63902\ldots$ |
| $1{,}41$ | $2{,}65737\ldots$ |
| $1{,}414$ | $2{,}66475\ldots$ |
| $1{,}4142$ | $2{,}66512\ldots$ |
| $1{,}41421$ | $2{,}66514\ldots$ |

Più l'esponente si avvicina a $\sqrt2$, più le cifre di $2^x$ si fermano: le prime diventano sempre le stesse. Il numero a cui si avvicinano è, per definizione, $2^{\sqrt2}=2{,}66514\ldots$ 
{% include spoiler-end.html %}

{% include box-ricorda.html testo="Le proprietà delle potenze" %}
Le proprietà delle potenze che conosci valgono per **qualunque** esponente, anche negativo o frazionario (con base positiva):

| Proprietà | In formula | Esempio |
|---|---|---|
| Prodotto di potenze con la stessa base | $a^m\cdot a^n=a^{m+n}$ | $2^3\cdot2^4=2^7$ |
| Quoziente di potenze con la stessa base | $a^m:a^n=a^{m-n}$ | $5^6:5^2=5^4$ |
| Potenza di una potenza | $\left(a^m\right)^n=a^{m\cdot n}$ | $\left(3^2\right)^5=3^{10}$ |
| Prodotto di potenze con lo stesso esponente | $a^n\cdot b^n=(a\cdot b)^n$ | $2^3\cdot5^3=10^3$ |
| Quoziente di potenze con lo stesso esponente | $a^n:b^n=(a:b)^n$ | $6^4:3^4=2^4$ |

La prima si legge benissimo con i passi: fare $m$ passi e poi altri $n$ passi è come farne $m+n$ in una volta sola.
{% include box-end.html %}

{% include box-ex.html testo="Verifica Subito!" %}
{% include scorri.html %}
{% include scorri-slide.html %}
{% capture _qPassi %}[
{"t":"$5^0=0$, perché se non faccio nessun passo non ho niente.","ok":false,"s":"No: se non faccio nessun passo resto al punto di partenza, che è $1$. Quindi $5^0=1$."},
{"t":"$2^{-1}=-2$","ok":false,"s":"No: un passo indietro divide per $2$, quindi $2^{-1}=\\frac12$. Il risultato è positivo."},
{"t":"$10^{-2}=\\frac{1}{100}=0{,}01$","ok":true,"s":"Sì: due passi indietro, e ognuno divide per $10$."},
{"t":"$9^{\\frac12}=3$","ok":true,"s":"Sì: mezzo passo moltiplica per $\\sqrt9=3$. Infatti due mezzi passi danno $3\\cdot3=9$."},
{"t":"$\\left(\\frac12\\right)^{-1}=2$","ok":true,"s":"Sì: un passo indietro divide per $\\frac12$, cioè moltiplica per $2$."}
]{% endcapture %}
{% include quiz.html domande=_qPassi id="q-passi" senza_esempi="true" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Completa, scrivendo i risultati come numeri interi o come frazioni.

{% include fill-multi.html testo="$3^0=$ [1], $\quad 3^{-2}=$ [1/9], $\quad 4^{\frac12}=$ [2], $\quad 27^{\frac13}=$ [3], $\quad 4^{-\frac12}=$ [1/2|0,5]." s="Per l'ultimo: mezzo passo indietro divide per $\sqrt4=2$, quindi $4^{-\frac12}=\frac12$." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
{% capture _rMeno %}Il compagno ha confuso il segno meno all'esponente con un segno meno davanti al numero. L'esponente $-2$ vuol dire fare due passi all'indietro, cioè dividere due volte per $3$: $3^{-2}=\frac1{3\cdot3}=\frac19$. Il risultato è positivo, e piccolo, non negativo.{% endcapture %}
{% include risposta-aperta.html id="ra-esp-negativo" tipo="errore" domanda="Un compagno scrive: $3^{-2}=-9$. Dov'è l'errore? Come glielo spieghi?" risposta=_rMeno %}
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}


L'astrazione della matematica permette di parlare delle grandezze esponenziali in modo molto più generico. Ora il numero di "passi", cioè l'esponente $x$, può essere un numero qualsiasi: anche un numero con la virgola o un numero negativo. <u markdown="span">Al posto di $x$ possiamo quindi mettere un qualsiasi numero reale.</u>

{% include box-imp.html testo="Il dominio"%}
La funzione esponenziale $f(x)=a^x$ esiste per qualsiasi valore di $x$. Vale a dire, il suo dominio è $\mathbb R$, l'insieme di tutti i numeri reali.
{% include box-end.html%}

# Il Grafico della Funzione Esponenziale

Adesso vogliamo vedere com'è fatto il grafico della funzione esponenziale. Prima, però, prova a immaginarlo tu.

{% capture _rPrevGraf %}Il grafico di $y=2^x$ passa per il punto $(0;1)$, perché $2^0=1$. Andando verso destra sale, e sempre più ripidamente: ogni passo raddoppia l'altezza. Andando verso sinistra scende, ma non arriva mai a zero e non diventa mai negativo: ogni passo indietro dimezza, e metà di un numero positivo è ancora positiva. Quindi la curva si avvicina sempre di più all'asse $x$, senza toccarlo mai.{% endcapture %}
{% include risposta-aperta.html id="ra-prevedi-grafico" tipo="prevedi" domanda="Come immagini il grafico di $y=2^x$? Disegnalo sul quaderno e descrivilo: dove taglia l'asse $y$? Che cosa succede andando verso destra? E verso sinistra, con le $x$ negative: la curva arriva a toccare l'asse $x$? Scende sotto?" risposta=_rPrevGraf %}

Ora costruiscilo davvero, un punto alla volta.

{% include box-ex.html testo="Prova tu!" %}
Scegli una base fra $2$, $3$ e $4$. Poi scegli un valore di $x$, calcola $y=a^x$ e scrivilo nella tabellina: se è giusto, la coppia viene accettata e puoi segnare il punto sul piano cartesiano. Quando avrai i punti con $x=-1$, $0$, $1$, $2$ e $3$, vedrai comparire la curva che li unisce.

{% include esercizi/costruisci-esponenziale.html id="cge-base" %}
{% include box-end.html %}

Ecco il grafico della funzione esponenziale.

{% include box-anim.html %}
Sposta lo slider per cambiare la base $a$ da $2$ a $8$, e guarda come cambia la curva. Ritrovi anche i punti che hai calcolato tu?

{% include lab-virtuali/grafico-esponenziale-lab.html %}
{% include box-end.html %}

{% include margin-note.html testo="che cosa si vede nel grafico" %}
Confrontalo con la tua previsione. La curva passa per il punto $(0;1)$, perché con zero passi si resta a $1$, qualunque sia la base. Andando verso destra sale, e sempre più ripidamente: ogni passo avanti moltiplica l'altezza per $2$. Andando verso sinistra, invece, ogni passo indietro dimezza l'altezza: la curva scende, ma non arriva mai a zero. Si avvicina all'asse $x$ quanto vogliamo, senza mai toccarlo. Una retta a cui un grafico si avvicina sempre di più, senza raggiungerla, si chiama <definizione>asintoto</definizione>: per $y=2^x$ l'asintoto è l'asse $x$, cioè la retta $y=0$.
{% include margin-note-end.html %}

{% include box-imp.html testo="Il grafico con la base maggiore di 1" %}
Il grafico della funzione esponenziale $f(x)=a^x$ con $a>1$     
- <u markdown="span">passa sempre per il punto $(0;1)$</u>;
- sta tutto **sopra** l'asse $x$: $a^x$ è sempre positivo;
- è **crescente**: più grande è $x$, più grande è $a^x$, e cresce sempre più rapidamente;
- verso sinistra si avvicina all'asse $x$ senza toccarlo: la retta $y=0$ è un **asintoto**.
{% include box-end.html %}

## Quando la base è fra 0 e 1

{% include margin-note.html testo="ogni passo avanti dimezza" %}
Finora la base era maggiore di $1$, e ogni passo avanti faceva crescere il valore. Che cosa succede se la base è un numero fra $0$ e $1$, per esempio $a=\frac12$? Ogni passo avanti moltiplica per $\frac12$, cioè **dimezza**. 
{% include margin-note-end.html %}

{% capture _rPrevMezzi %}Con $x=0$ vale $1$, quindi il grafico passa ancora per $(0;1)$. Andando verso destra ogni passo dimezza: $\frac12$, $\frac14$, $\frac18$… La curva scende e si avvicina all'asse $x$, senza toccarlo mai. Andando verso sinistra, invece, ogni passo indietro divide per $\frac12$, cioè raddoppia: $2$, $4$, $8$… La curva sale, sempre più ripida. È il grafico di $y=2^x$ visto allo specchio.{% endcapture %}
{% include risposta-aperta.html id="ra-prevedi-mezzi" tipo="prevedi" domanda="Come immagini il grafico di $y=\left(\frac12\right)^x$? Calcola qualche punto, per esempio con $x=0$, $1$, $2$ e con $x=-1$, $-2$, e confrontalo con il grafico di $y=2^x$." risposta=_rPrevMezzi %}

{% include margin-note.html testo="un passo avanti con 1/2 è un passo indietro con 2" %}
Fare un passo avanti con la base $\frac12$ vuol dire dividere per $2$: è esattamente quello che fa un passo **indietro** con la base $2$. Quindi $x$ passi avanti con la base $\frac12$ equivalgono a $x$ passi indietro con la base $2$:

$$\left(\frac12\right)^x=2^{-x}.$$


{% include margin-note-end.html %}

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---|---|---|---|---|
| $2^x$ | $\frac14$ | $\frac12$ | $1$ | $2$ | $4$ |
| $\left(\frac12\right)^x$ | $4$ | $2$ | $1$ | $\frac12$ | $\frac14$ |


Guarda la tabella: il valore che $\left(\frac12\right)^x$ ha in un certo $x$, $2^x$ lo ha in $-x$. Per esempio $\left(\frac12\right)^{-2}=4=2^2$. Lo stesso succede con la base $\frac13$ e la base $3$, con $\frac14$ e $4$, e così via:

$$
\left(\frac13\right)^x=3^{-x},\qquad \left(\frac14\right)^x=4^{-x},\qquad \left(\frac15\right)^x=5^{-x},\qquad \left(\frac1\pi\right)^x=\pi^{-x} \ \ldots
$$

{% include box-imp.html testo="Il meno a esponente" %}
Il meno a esponente **ribalta** la base:

$$
a^{-x}=\left(\frac1a\right)^x, \qquad \left(\frac1a\right)^{-x}=a^x.
$$

{% include box-end.html %}

{% include margin-note.html testo="il grafico allo specchio" %}
Quindi il grafico di $y=\left(\frac12\right)^x$ è lo stesso di $y=2^{-x}$. Conoscendo il grafico di $y=2^x$, non c'è bisogno di ricostruire la tabella daccapo: <u markdown="span">possiamo semplicemente pensare a quel *meno* davanti alla $x$ come a una **riflessione rispetto all'asse delle $y$**.</u>  
Il grafico di $y=\left(\frac12\right)^x$ si ottiene da quello di $y=2^x$ cambiando segno a tutte le $x$: <u markdown="span">è il **simmetrico rispetto all'asse $y$**</u>, cioè la trasformazione $f(-x)$ che conosci già. Allo stesso modo, il grafico di $y=\left(\frac13\right)^x$ è il simmetrico di quello di $y=3^x$, il grafico di $y=\left(\frac14\right)^x$ è il simmetrico di quello di $y=4^x$, e così via.

{% include margin-note-end.html %}

{% include box-anim.html %}
In blu c'è il grafico di $y=\left(\frac12\right)^x$; tratteggiato in arancione, quello di $y=2^x$. I trattini grigi uniscono i punti simmetrici, che stanno alla stessa altezza. Sposta lo slider per cambiare la base: $\frac12$, $\frac13$, $\frac14$, fino a $\frac18$. La curva tratteggiata ha sempre la base capovolta: $2$, $3$, $4$, fino a $8$. Poi premi «Specchia» per vedere come si costruisce il grafico blu: quello tratteggiato si ribalta attorno all'asse $y$.

{% include lab-virtuali/specchio-esponenziale-lab.html %}
{% include box-end.html %}

Lo stesso vale per qualunque base fra $0$ e $1$, anche se non è scritta come frazione con il numeratore $1$: basta capovolgerla. Per esempio:
- $0{,}2=\frac15$, quindi il grafico di $y=0{,}2^x$ è il simmetrico di quello di $y=5^x$; 
- capovolgendo $\frac23$ si ottiene $\frac32$, quindi il grafico di $y=\left(\frac23\right)^x$ è il simmetrico di quello di $y=\left(\frac32\right)^x$.

{% include box-imp.html testo="Il grafico con la base fra 0 e 1" %}
Il grafico della funzione esponenziale $f(x)=a^x$ con $0<a<1$
- è il simmetrico, rispetto all'asse $y$, del grafico che ha la base capovolta: per esempio, il grafico di $y=\left(\frac12\right)^x$ è il simmetrico di quello di $y=2^x$, il grafico di $y=\left(\frac13\right)^x$ è il simmetrico di quello di $y=3^x$;
- <u markdown="span">passa sempre per il punto $(0;1)$</u>;
- sta tutto **sopra** l'asse $x$: $a^x$ è sempre positivo;
- è <definizione>decrescente</definizione>: più grande è $x$, più piccolo è $a^x$;
- verso destra si avvicina all'asse $x$ senza toccarlo: la retta $y=0$ è ancora un **asintoto**, ma questa volta a destra.
{% include box-end.html %}

{% include box-warn.html testo="Un errore da evitare" %}
**Una cosa sola alla volta.** Per passare da $2^x$ a $\left(\frac12\right)^x$ si fa **una sola** di queste due cose: o si capovolge la base, o si cambia segno all'esponente. Se si fanno tutte e due, si torna al punto di partenza: $\left(\frac12\right)^{-x}=2^x$, che non è il simmetrico di $2^x$, ma $2^x$ stesso.
{% include box-end.html %}

{% include box-ex.html testo="Verifica Subito!" %}
{% include scorri.html %}
{% include scorri-slide.html %}
{% capture _qMezzi %}[
{"t":"Il grafico di $y=\\left(\\frac13\\right)^x$ passa per il punto $(0;1)$.","ok":true,"s":"Sì: con zero passi si resta a $1$, qualunque sia la base."},
{"t":"Il grafico di $y=0{,}5^x$, andando verso destra, a un certo punto scende sotto l'asse $x$.","ok":false,"s":"No: ogni passo dimezza, e la metà di un numero positivo è ancora positiva. La curva si avvicina all'asse $x$ senza mai toccarlo."},
{"t":"$\\left(\\frac15\\right)^x=5^{-x}$","ok":true,"s":"Sì: un passo avanti con la base $\\frac15$ divide per $5$, proprio come un passo indietro con la base $5$."},
{"t":"$y=\\left(\\frac32\\right)^x$ è decrescente, perché la base è una frazione.","ok":false,"s":"No: conta se la base è maggiore o minore di $1$, non se è scritta come frazione. $\\frac32=1{,}5$ è maggiore di $1$, quindi la funzione è crescente."},
{"t":"$y=2^{-x}$ è decrescente.","ok":true,"s":"Sì: $2^{-x}=\\left(\\frac12\\right)^x$, che ha la base fra $0$ e $1$."}
]{% endcapture %}
{% include quiz.html domande=_qMezzi id="q-base-mezzi" senza_esempi="true" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Trascina ciascuna funzione nella colonna giusta.

{% capture _sCresc %}[
{"t":"y = 3ˣ","c":0},{"t":"y = (5/2)ˣ","c":0},{"t":"y = 1,01ˣ","c":0},{"t":"y = (1/2)⁻ˣ","c":0},
{"t":"y = 0,9ˣ","c":1},{"t":"y = (1/4)ˣ","c":1},{"t":"y = 10⁻ˣ","c":1},{"t":"y = (2/3)ˣ","c":1}
]{% endcapture %}
{% include sort.html id="sort-cresc-decr" dati=_sCresc col0="Crescenti" col1="Decrescenti" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Completa, scrivendo i risultati come numeri interi o come frazioni.

{% include fill-multi.html testo="$\left(\frac13\right)^{-2}=$ [9], $\quad \left(\frac13\right)^{0}=$ [1], $\quad \left(\frac13\right)^{2}=$ [1/9]." s="Con la base $\frac13$ ogni passo avanti divide per $3$, ogni passo indietro moltiplica per $3$: due passi indietro danno $9$, due passi avanti $\frac19$." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Quanti punti hanno in comune i grafici di $y=4^x$ e di $y=\left(\frac14\right)^x$?
{% capture _oComune %}[
{"v":"a","t":"Nessuno"},
{"v":"b","t":"Uno solo, il punto $(0;1)$"},
{"v":"c","t":"Due, uno a destra e uno a sinistra dell'asse $y$"},
{"v":"d","t":"Infiniti"}
]{% endcapture %}
{% include mcq.html id="mcq-comune-specchio" opts=_oComune ok="b" s="I due grafici sono simmetrici rispetto all'asse $y$: uno sale e l'altro scende, e si incontrano soltanto sull'asse $y$, nel punto $(0;1)$." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Il punto $(3;8)$ sta sul grafico di $y=2^x$. Quale di questi punti sta sul grafico di $y=\left(\frac12\right)^x$, alla stessa altezza?
{% capture _oSpec %}[
{"v":"a","t":"$(3;-8)$"},
{"v":"b","t":"$(-3;8)$"},
{"v":"c","t":"$(8;3)$"},
{"v":"d","t":"$(-8;3)$"}
]{% endcapture %}
{% include mcq.html id="mcq-punto-specchio" opts=_oSpec ok="b" s="Il grafico di $y=\left(\frac12\right)^x$ è il simmetrico di quello di $y=2^x$ rispetto all'asse $y$: le $x$ cambiano segno, le $y$ restano uguali. Infatti $\left(\frac12\right)^{-3}=2^3=8$." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Ogni volta che tocca terra, una pallina rimbalza fino al $60\%$ dell'altezza del rimbalzo precedente. Se parte da $1$ metro, dopo $n$ rimbalzi arriva a $h=0{,}6^n$ metri. Com'è il grafico di $h$ in funzione di $n$?
{% capture _oRimb %}[
{"v":"a","t":"Crescente, perché i rimbalzi aumentano"},
{"v":"b","t":"Decrescente, e si avvicina a zero senza arrivarci"},
{"v":"c","t":"Una retta che scende fino a zero"},
{"v":"d","t":"Decrescente, e dopo un po' diventa negativo"}
]{% endcapture %}
{% include mcq.html id="mcq-rimbalzi" opts=_oRimb ok="b" s="La base $0{,}6$ è fra $0$ e $1$: a ogni rimbalzo l'altezza si moltiplica per $0{,}6$, quindi diminuisce, ma resta sempre positiva. Non è una retta: ogni volta perde il $40\%$ di quello che ha, quindi all'inizio perde molto, poi sempre meno. Nella realtà, dopo un certo numero di rimbalzi la pallina si ferma: il modello vale finché i rimbalzi si vedono." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
{% capture _rDueCambi %}Il compagno ha fatto due cambiamenti, e ognuno ribalta il grafico rispetto all'asse $y$: due ribaltamenti riportano il grafico dov'era. Infatti $\left(\frac12\right)^{-x}=\left(2^{-1}\right)^{-x}=2^x$. Il simmetrico di $y=2^x$ rispetto all'asse $y$ si ottiene con un solo cambiamento: $y=\left(\frac12\right)^x$, oppure $y=2^{-x}$, che è la stessa funzione.{% endcapture %}
{% include risposta-aperta.html id="ra-due-cambi" tipo="errore" domanda="Un compagno scrive: «Il simmetrico di $y=2^x$ rispetto all'asse $y$ è $y=\left(\frac12\right)^{-x}$: ho capovolto la base e ho cambiato segno all'esponente.» Dov'è l'errore?" risposta=_rDueCambi %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
{% capture _rSaleSx %}Andando verso sinistra si fanno passi indietro. Con la base $\frac12$ un passo indietro divide per $\frac12$, cioè moltiplica per $2$: ogni passo verso sinistra raddoppia l'altezza. E raddoppiare un numero sempre più grande vuol dire aggiungere ogni volta di più: $2$, $4$, $8$, $16$… Per questo la curva sale sempre più ripida.{% endcapture %}
{% include risposta-aperta.html id="ra-sale-sinistra" tipo="spiega" domanda="Spiega con le tue parole perché il grafico di $y=\left(\frac12\right)^x$, andando verso sinistra, sale sempre più ripidamente." risposta=_rSaleSx %}
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}


# Trasformare il grafico dell'esponenziale

{% include margin-note.html testo="lo stesso metodo" %}
Hai già imparato a disegnare il grafico di una funzione trasformata partendo da quello della funzione di partenza, senza una tabella di valori. Con l'esponenziale si fa allo stesso modo: si parte dal grafico di $y=a^x$, e lo si sposta o lo si ribalta. Insieme al grafico si sposta anche l'asintoto.
{% include margin-note-end.html %}

{% include box-ricorda.html testo="Le trasformazioni dei grafici" %}
Partendo dal grafico di $y=f(x)$:

| Funzione | Che cosa succede al grafico |
|---|---|
| $y=a^x+k$ | sale di $k$ (scende, se $k$ è negativo) |
| $y=a^{x+h}$ | si sposta di $h$ verso **sinistra** (verso destra, se $h$ è negativo) |
| $y=-f(x)$ | si ribalta rispetto all'asse $x$ |
| $y=f(-x)$ | si ribalta rispetto all'asse $y$ |
| $y=\lvert f(x)\rvert$ | la parte che sta sotto l'asse $x$ si ribalta sopra; il resto non cambia |

{% include box-end.html %}

{% capture _rPrevTrasf %}In $y=2^x-1$ il grafico scende di $1$: il punto $(0;1)$ va in $(0;0)$ e l'asintoto diventa $y=-1$. In $y=2^{x-1}$ il grafico va di $1$ verso destra: il punto $(0;1)$ va in $(1;1)$, e l'asintoto resta $y=0$.{% endcapture %}
{% include risposta-aperta.html id="ra-prevedi-trasf" tipo="prevedi" domanda="Prima di guardare l'animazione: nei grafici di $y=2^x-1$ e di $y=2^{x-1}$, dove vanno il punto $(0;1)$ e l'asintoto $y=0$ del grafico di $y=2^x$?" risposta=_rPrevTrasf %}

{% include box-anim.html %}
Scegli una trasformazione: la curva arancione parte da $y=2^x$ e si trasforma sotto i tuoi occhi. Segui il punto $(0;1)$ e l'asintoto.

{% include lab-virtuali/trasformazioni-esponenziale-lab.html %}
{% include box-end.html %}

<u markdown="span">Nel grafico di $y=a^x+k$ l'asintoto è la retta $y=k$</u>. Cioè, anche l'asintoto si solleva/si abbassa di $k$.


## Dove vanno i punti?

{% include margin-note.html testo="si seguono i punti" %}
Per disegnare un grafico trasformato non serve ricordare a memoria che cosa fa ogni trasformazione: basta prendere qualche punto del grafico di partenza e chiedersi dove va. Se il grafico sale di $2$, ogni punto sale di $2$; se si sposta a destra di $1$, ogni punto si sposta a destra di $1$; e così via. Trovati i punti, la curva ci passa in mezzo.
{% include margin-note-end.html %}

{% include box-ex.html testo="Prova tu!" %}
In ogni esercizio c'è, in grigio, il grafico di $f(x)=2^x$ con alcuni punti. Per ogni trasformazione tocca la griglia nel punto in cui va ciascun punto, uno alla volta.
{% include scorri.html %}
{% include scorri-slide.html %}
**Su e giù.**
{% include esercizi/punti-trasformati.html id="pt-verticali" passi="su2;giu2;giu2+abs" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
**Destra e sinistra.** Attenzione al segno.
{% include esercizi/punti-trasformati.html id="pt-orizzontali" passi="dx1;sx2" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
**Il ribaltamento rispetto all'asse $x$.**
{% include esercizi/punti-trasformati.html id="pt-ribalta-x" punti="0,1,2" passi="mx;mx+su4" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
**Il ribaltamento rispetto all'asse $y$.**
{% include esercizi/punti-trasformati.html id="pt-ribalta-y" passi="my;my+giu1" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
**Il valore assoluto.** Prima abbassa, poi ribalta sopra quello che sta sotto l'asse $x$.
{% include esercizi/punti-trasformati.html id="pt-assoluto" passi="giu4;giu4+abs" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
**Due trasformazioni insieme.** Fai una trasformazione alla volta, nell'ordine.
{% include esercizi/punti-trasformati.html id="pt-insieme" punti="0,1,2" passi="dx1+giu2;sx1+mx" %}
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}

Quando hai preso la mano, non serve più spostare i punti uno per uno: guardando la formula, devi saper dire subito com'è il grafico. È quello che ti chiede il prossimo esercizio.

{% include box-ex.html testo="Verifica Subito!" %}
{% include scorri.html %}
{% include scorri-slide.html %}
Qual è il grafico di $y=2^x-3$?

{% capture _s %}Taglia l'asse $y$ in $2^0-3=-2$, e ha l'asintoto $y=-3$: il grafico di $y=2^x$ è sceso di $3$.{% endcapture %}
{% include esercizi/scegli-grafico.html id="sg-meno3" scelte="su3;giu3;dx3;sx3" ok="2" s=_s %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Qual è il grafico di $y=2^{x+2}$?

{% capture _s %}L'esponente $x+2$ vale zero in $x=-2$: lì il grafico vale $1$. Il grafico di $y=2^x$ è andato di $2$ verso sinistra, e l'asintoto è ancora $y=0$.{% endcapture %}
{% include esercizi/scegli-grafico.html id="sg-piu2" scelte="dx2;su2;sx2;giu2" ok="3" s=_s %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Qual è il grafico di $y=3-2^x$?

{% capture _s %}$3-2^x=-2^x+3$: il grafico sta sotto la retta $y=3$, che è l'asintoto, scende verso destra e taglia l'asse $y$ in $3-1=2$.{% endcapture %}
{% include esercizi/scegli-grafico.html id="sg-tre-meno" scelte="mx+su3;su3+mx;my+su3;mx+giu3" ok="1" s=_s %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Qual è il grafico di $y=\lvert 2^x-4\rvert$?

{% capture _s %}Non va mai sotto l'asse $x$, lo tocca dove $2^x=4$, cioè in $x=2$, e taglia l'asse $y$ in $\lvert1-4\rvert=3$. A sinistra si avvicina alla retta $y=4$.{% endcapture %}
{% include esercizi/scegli-grafico.html id="sg-assoluto" scelte="giu4;giu4+abs;my+giu4+abs;su4" ok="2" s=_s %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
Qual è il grafico di $y=2^{-x}-1$?

{% capture _s %}$2^{-x}=\left(\frac12\right)^x$ scende verso destra; abbassato di $1$, passa per l'origine e ha l'asintoto $y=-1$, questa volta a destra.{% endcapture %}
{% include esercizi/scegli-grafico.html id="sg-meno-x" scelte="mx+giu1;my+giu1;giu1;my+su1" ok="2" s=_s %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
{% include fill-multi.html testo="Il grafico di $y=3^x+2$ taglia l'asse $y$ nel punto $(0;$ [3]$)$ e ha come asintoto la retta $y=$ [2]." s="Con $x=0$: $3^0+2=1+2=3$. Il grafico di $y=3^x$ è salito di $2$, e con lui il suo asintoto: da $y=0$ a $y=2$." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
{% capture _qTrasf %}[
{"t":"Il grafico di $y=2^x-1$ passa per l'origine.","ok":true,"s":"Sì: con $x=0$, $2^0-1=1-1=0$."},
{"t":"Il grafico di $y=2^x+1$ taglia l'asse $x$.","ok":false,"s":"No: $2^x$ è sempre positivo, quindi $2^x+1$ è sempre maggiore di $1$. Il grafico sta tutto sopra il suo asintoto, la retta $y=1$."},
{"t":"Il grafico di $y=-2^x$ sta tutto sotto l'asse $x$.","ok":true,"s":"Sì: $2^x$ è sempre positivo, quindi $-2^x$ è sempre negativo. È il grafico di $y=2^x$ ribaltato rispetto all'asse $x$."},
{"t":"Il grafico di $y=2^{x-5}$ ha come asintoto la retta $y=-5$.","ok":false,"s":"No: il grafico si sposta di $5$ verso destra, e una retta orizzontale spostata verso destra resta la stessa. L'asintoto è ancora $y=0$."},
{"t":"$y=2^{-x}$ e $y=-2^x$ hanno lo stesso grafico.","ok":false,"s":"No: $y=2^{-x}$ è il simmetrico rispetto all'asse $y$, e sta sopra l'asse $x$; $y=-2^x$ è il simmetrico rispetto all'asse $x$, e sta sotto."}
]{% endcapture %}
{% include quiz.html domande=_qTrasf id="q-trasf-esp" senza_esempi="true" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
{% include fill-multi.html testo="Il grafico di $y=\lvert 2^x-8\rvert$ tocca l'asse $x$ in $x=$ [3], tocca l'asse $y$ in $y=$ [7] e, a sinistra, ha come asintoto la retta $y=$ [8]." s="$2^x-8=0$ quando $2^x=8$, cioè in $x=3$. Con $x=0$: $\lvert1-8\rvert=7$. Il grafico di $y=2^x-8$ ha l'asintoto $y=-8$; il valore assoluto ribalta sopra la parte a sinistra di $x=3$, e con lei l'asintoto, che diventa $y=8$." %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
{% capture _rTaglia %}Il grafico di $y=2^x$ sta tutto sopra il suo asintoto $y=0$, che è proprio l'asse $x$: si avvicina all'asse senza toccarlo. Il grafico di $y=2^x-1$ è lo stesso, abbassato di $1$: adesso l'asintoto è la retta $y=-1$, e il grafico sta tutto sopra di lei. Fra $y=-1$ e la parte alta del grafico c'è l'asse $x$, e il grafico lo attraversa, in $x=0$.{% endcapture %}
{% include risposta-aperta.html id="ra-perche-taglia" tipo="spiega" domanda="Perché il grafico di $y=2^x-1$ taglia l'asse $x$, mentre quello di $y=2^x$ non lo taglia mai?" risposta=_rTaglia %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html %}
{% capture _rQuattro %}$y=4-2^x$ è la stessa funzione di $y=-2^x+4$. Prima ribalto $y=2^x$ rispetto all'asse $x$: ottengo $y=-2^x$, che sta tutto sotto l'asse $x$, passa per $(0;-1)$ e ha l'asintoto $y=0$ a sinistra. Poi alzo tutto di $4$: il punto va in $(0;3)$ e l'asintoto diventa $y=4$. Il grafico tocca l'asse $y$ in $(0;3)$ e l'asse $x$ dove $2^x=4$, cioè in $(2;0)$. È decrescente: a sinistra si avvicina alla retta $y=4$ da sotto, a destra scende sempre più ripido.{% endcapture %}
{% include risposta-aperta.html id="ra-quattro-meno" tipo="spiega" domanda="Disegna sul quaderno il grafico di $y=4-2^x$, a partire dalle trasformazioni e non con una tabella di valori. Poi descrivilo qui: dove tocca gli assi? Qual è l'asintoto? È crescente o decrescente?" risposta=_rQuattro %}
{% include scorri-slide-end.html %}
{% include scorri-end.html %}
{% include box-end.html %}


### Schema riassuntivo

{% include mappa.html id="esponenziale" %}

# Esercizi di riepilogo

Niente calcolatrice: tutti i conti si fanno a mano.

### Le proprietà delle potenze

{% include ex.html diff=1 %}
Vero o falso?

{% capture _qRiePot %}[
{"t":"$a^0=1$ per qualunque base $a$ positiva.","ok":true,"s":"Sì: zero passi, e si resta a $1$."},
{"t":"$2^{-3}=-8$","ok":false,"s":"No: tre passi indietro, cioè tre volte diviso $2$: $2^{-3}=\\frac18$. Il risultato è positivo."},
{"t":"$4^{\\frac12}=2$","ok":true,"s":"Sì: mezzo passo moltiplica per $\\sqrt4=2$."},
{"t":"$\\left(2^3\\right)^2=2^5$","ok":false,"s":"No: nella potenza di una potenza gli esponenti si moltiplicano: $\\left(2^3\\right)^2=2^6$."},
{"t":"$3^2\\cdot3^4=3^6$","ok":true,"s":"Sì: stessa base, gli esponenti si sommano."}
]{% endcapture %}
{% include quiz.html domande=_qRiePot id="q-rie-potenze" senza_esempi="true" %}
{% include spoiler.html testo="Indizio" %}
Pensa ai passi: un esponente negativo vuol dire passi indietro, un esponente frazionario una frazione di passo.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=1 %}
Calcola, scrivendo i risultati come numeri interi o come frazioni.

{% include fill-multi.html grande="1" testo="$5^0=$ [1], $\quad 2^{-1}=$ [1/2|0,5], $\quad 10^{-3}=$ [1/1000|0,001], $\quad 9^{\frac12}=$ [3], $\quad 8^{\frac13}=$ [2]." s="$10^{-3}$ vuol dire dividere tre volte per $10$; $8^{\frac13}$ è il numero che, moltiplicato tre volte per sé stesso, dà $8$." %}
{% include spoiler.html testo="Indizio" %}
$a^{-1}=\dfrac1a$, $\;a^{\frac12}=\sqrt a$, $\;a^{\frac13}=\sqrt[3]a$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=1 %}
Collega ciascuna espressione con la proprietà che serve per semplificarla e con il risultato.

{% capture _dRiePot %}[
{"l":"$2^3\\cdot2^4$","m":"stessa base: si sommano gli esponenti","r":"$2^7$"},
{"l":"$5^6:5^2$","m":"stessa base: si sottraggono gli esponenti","r":"$5^4$"},
{"l":"$\\left(3^2\\right)^5$","m":"potenza di potenza: si moltiplicano gli esponenti","r":"$3^{10}$"},
{"l":"$2^3\\cdot5^3$","m":"stesso esponente: si moltiplicano le basi","r":"$10^3$"}
]{% endcapture %}
{% include match.html id="rie-match-potenze" dati=_dRiePot col1="Espressione" col2="Proprietà" col3="Risultato" %}
{% include spoiler.html testo="Indizio" %}
Guarda prima che cosa hanno in comune le due potenze: la base o l'esponente?
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=1 %}
Scrivi ciascuna espressione come un'unica potenza: completa l'esponente.

{% include fill-multi.html grande="1" testo="$2^5\cdot2^{-2}=2$<sup>[3]</sup> $\qquad 3^4:3^7=3$<sup>[-3|−3]</sup><br>$\left(5^{-2}\right)^3=5$<sup>[-6|−6]</sup> $\qquad 7^{\frac12}\cdot7^{\frac12}=7$<sup>[1]</sup>" s="$5+(-2)=3$; $\;4-7=-3$; $\;(-2)\cdot3=-6$; $\;\frac12+\frac12=1$: due mezzi passi fanno un passo intero." %}
{% include spoiler.html testo="Indizio" %}
Le proprietà valgono anche con gli esponenti negativi e frazionari: attento ai segni.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Calcola.

{% include fill-multi.html grande="1" testo="$\left(\frac12\right)^{-3}=$ [8], $\quad \left(\frac23\right)^{-2}=$ [9/4], $\quad \left(\frac1{10}\right)^{-2}=$ [100]." s="Un esponente negativo capovolge la frazione: $\left(\frac23\right)^{-2}=\left(\frac32\right)^2=\frac94$." %}
{% include spoiler.html testo="Indizio" %}
Un passo indietro con la base $\frac12$ divide per $\frac12$, cioè moltiplica per $2$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Calcola.

{% include fill-multi.html grande="1" testo="$16^{\frac34}=$ [8], $\quad 27^{\frac23}=$ [9], $\quad 25^{-\frac12}=$ [1/5|0,2], $\quad 100^{\frac32}=$ [1000]." s="$16^{\frac34}=\left(\sqrt[4]{16}\right)^3=2^3=8$; $\;27^{\frac23}=\left(\sqrt[3]{27}\right)^2=3^2=9$; $\;25^{-\frac12}=\frac1{\sqrt{25}}=\frac15$; $\;100^{\frac32}=\left(\sqrt{100}\right)^3=10^3$." %}
{% include spoiler.html testo="Indizio" %}
$a^{\frac mn}=\left(\sqrt[n]a\right)^m$: conviene fare prima la radice, così i numeri restano piccoli.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Quale di queste uguaglianze è **sbagliata**?
{% capture _oRieSb %}[
{"v":"a","t":"$2^3\\cdot2^2=2^5$"},
{"v":"b","t":"$2^3\\cdot3^2=6^5$"},
{"v":"c","t":"$(2\\cdot3)^2=2^2\\cdot3^2$"},
{"v":"d","t":"$2^{-2}=\\frac14$"}
]{% endcapture %}
{% include mcq.html id="rie-mcq-sbagliata" opts=_oRieSb ok="b" s="Gli esponenti si sommano solo se la base è la stessa, e le basi si moltiplicano solo se l'esponente è lo stesso. In $2^3\cdot3^2$ basi ed esponenti sono diversi: si calcola e basta, $8\cdot9=72$, mentre $6^5=7776$." %}
{% include spoiler.html testo="Indizio" %}
Ogni proprietà vale solo se le due potenze hanno qualcosa in comune.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Scrivi ciascun numero come potenza di $2$: completa l'esponente.

{% include fill-multi.html grande="1" testo="$8=2$<sup>[3]</sup> $\qquad \dfrac14=2$<sup>[-2|−2]</sup> $\qquad 1=2$<sup>[0]</sup><br>$\sqrt2=2$<sup>[1/2|0,5]</sup> $\qquad 4\sqrt2=2$<sup>[5/2|2,5]</sup>" s="$4\sqrt2=2^2\cdot2^{\frac12}=2^{2+\frac12}=2^{\frac52}$." %}
{% include spoiler.html testo="Indizio" %}
Quanti passi, avanti o indietro, servono per arrivare a quel numero partendo da $1$?
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
{% capture _rRieSomma %}Il compagno ha usato la proprietà del prodotto per una somma. Gli esponenti si sommano quando si **moltiplicano** potenze con la stessa base; qui invece le potenze si sommano. Si può raccogliere: $2^3+2^3=2\cdot2^3=2^4=16$, non $2^6=64$.{% endcapture %}
{% include risposta-aperta.html id="ra-rie-somma-potenze" tipo="errore" domanda="Un compagno scrive: $2^3+2^3=2^6$. Dov'è l'errore? Qual è il risultato giusto?" risposta=_rRieSomma %}
{% include spoiler.html testo="Indizio" %}
Calcola tutti e due i membri: $2^3+2^3$ quanto fa? E $2^6$?
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Trascina ciascun numero nella colonna giusta.

{% capture _sRieMeno2 %}[
{"t":"1/4","c":0},{"t":"0,25","c":0},{"t":"(1/2)²","c":0},{"t":"4⁻¹","c":0},
{"t":"−4","c":1},{"t":"−1/4","c":1},{"t":"√2","c":1},{"t":"4","c":1}
]{% endcapture %}
{% include sort.html id="rie-sort-meno2" dati=_sRieMeno2 col0="Uguale a 2⁻²" col1="Diverso da 2⁻²" %}
{% include spoiler.html testo="Indizio" %}
$2^{-2}$ è positivo e più piccolo di $1$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Semplifica, scrivendo il risultato prima come potenza di $2$ e poi come frazione.

{% include fill-multi.html grande="1" testo="$\dfrac{2^5\cdot2^{-3}}{2^4}=2$<sup>[-2|−2]</sup> $=$ [1/4|0,25]" s="Numeratore: $2^{5-3}=2^2$. Poi $2^2:2^4=2^{2-4}=2^{-2}=\frac14$." %}
{% include spoiler.html testo="Indizio" %}
Prima il numeratore, sommando gli esponenti; poi la divisione, sottraendoli.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Metti in ordine dal più piccolo al più grande.

{% capture _d %}[
{"t":"$2^{-3}$","pos":0},
{"t":"$9^{-\\frac12}$","pos":1},
{"t":"$5^0$","pos":2},
{"t":"$8^{\\frac23}$","pos":3},
{"t":"$\\left(\\frac13\\right)^{-2}$","pos":4}
]{% endcapture %}
{% include order.html id="rie-ord-potenze" dati=_d direz="dal più piccolo al più grande" %}
{% include spoiler.html testo="Indizio" %}
Calcola ciascun numero, poi confrontali.
{% include spoiler-end.html %}
{% include ex-sol.html %}
$2^{-3}=\frac18$, $\;9^{-\frac12}=\frac13$, $\;5^0=1$, $\;8^{\frac23}=4$, $\;\left(\frac13\right)^{-2}=9$.
{% include ex-sol-end.html %}

{% include ex.html diff=3 %}
Calcola senza calcolatrice: $\left(9^{\frac12}\cdot27^{\frac13}\right)^2=$

{% include fill-multi.html grande="1" testo="[81]" s="$9^{\frac12}=3$ e $27^{\frac13}=3$, quindi dentro la parentesi c'è $3\cdot3=9$, e $9^2=81$. In un altro modo: $9^{\frac12}\cdot27^{\frac13}=3^1\cdot3^1=3^2$, e $\left(3^2\right)^2=3^4=81$." %}
{% include spoiler.html testo="Indizio" %}
Scrivi $9$ e $27$ come potenze di $3$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=3 %}
{% capture _rRieZero %}Dividendo una potenza per sé stessa si ottiene $1$: $a^m:a^m=1$. Ma per la proprietà del quoziente $a^m:a^m=a^{m-m}=a^0$. Le due cose devono essere uguali, quindi $a^0=1$. È lo stesso risultato dei passi: zero passi, e si resta a $1$.{% endcapture %}
{% include risposta-aperta.html id="ra-rie-esponente-zero" tipo="spiega" domanda="Usa la proprietà del quoziente di potenze per spiegare perché $a^0=1$." risposta=_rRieZero %}
{% include spoiler.html testo="Indizio" %}
Quanto fa $a^m:a^m$? Calcolalo in due modi.
{% include spoiler-end.html %}
{% include ex-end.html %}

### Il grafico dell'esponenziale

{% include ex.html diff=1 %}
Vero o falso?

{% capture _qRieGraf %}[
{"t":"Il grafico di $y=3^x$ passa per il punto $(0;1)$.","ok":true,"s":"Sì: $3^0=1$."},
{"t":"La funzione $y=\\left(\\frac14\\right)^x$ è crescente.","ok":false,"s":"No: la base è fra $0$ e $1$, quindi è decrescente."},
{"t":"Il grafico di $y=5^x$ taglia l'asse $x$.","ok":false,"s":"No: $5^x$ è sempre positivo. Il grafico si avvicina all'asse $x$ senza toccarlo: $y=0$ è un asintoto."},
{"t":"La funzione $y=0{,}7^x$ è decrescente.","ok":true,"s":"Sì: $0{,}7$ è fra $0$ e $1$."},
{"t":"I grafici di $y=2^x$ e di $y=3^x$ hanno in comune solo il punto $(0;1)$.","ok":true,"s":"Sì: passano tutti e due per $(0;1)$; per $x>0$ quello di $3^x$ sta sopra, per $x<0$ sta sotto."}
]{% endcapture %}
{% include quiz.html domande=_qRieGraf id="q-rie-grafici" senza_esempi="true" %}
{% include spoiler.html testo="Indizio" %}
Conta solo se la base è maggiore o minore di $1$; e un'esponenziale non è mai negativa.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=1 %}
Trascina ciascuna funzione nella colonna giusta.

{% capture _sRieCresc %}[
{"t":"y = 1,5ˣ","c":0},{"t":"y = (4/3)ˣ","c":0},{"t":"y = 7ˣ","c":0},{"t":"y = (1/3)⁻ˣ","c":0},
{"t":"y = 3⁻ˣ","c":1},{"t":"y = 0,1ˣ","c":1},{"t":"y = (3/5)ˣ","c":1},{"t":"y = 2⁻ˣ","c":1}
]{% endcapture %}
{% include sort.html id="rie-sort-cresc" dati=_sRieCresc col0="Crescenti" col1="Decrescenti" %}
{% include spoiler.html testo="Indizio" %}
Con il meno all'esponente la base si capovolge: $3^{-x}=\left(\frac13\right)^x$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=1 %}
Quale di queste **non** è una funzione esponenziale?
{% capture _oRieNon %}[
{"v":"a","t":"$y=\\left(\\frac12\\right)^x$"},
{"v":"b","t":"$y=\\left(\\sqrt2\\right)^x$"},
{"v":"c","t":"$y=1^x$"},
{"v":"d","t":"$y=0{,}9^x$"}
]{% endcapture %}
{% include mcq.html id="rie-mcq-non-esp" opts=_oRieNon ok="c" s="Con la base $1$ si moltiplica sempre per $1$, e il valore resta sempre $1$: è una costante. La base deve essere positiva e diversa da $1$." %}
{% include spoiler.html testo="Indizio" %}
Ricorda le due condizioni sulla base.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Trova la base.

{% include fill-multi.html testo="Il grafico di $y=a^x$ passa per $(2;9)$: $a=$ [3]. $\quad$ Il grafico di $y=b^x$ passa per $(-1;5)$: $b=$ [1/5|0,2]." s="$a^2=9$ con $a$ positivo dà $a=3$. $b^{-1}=\frac1b=5$ dà $b=\frac15$." %}
{% include spoiler.html testo="Indizio" %}
Sostituisci le coordinate del punto nell'equazione: $x$ all'esponente, $y$ a sinistra.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Qual è il grafico di $y=\left(\frac13\right)^x$?

{% capture _s %}È il simmetrico del grafico di $y=3^x$ rispetto all'asse $y$: passa per $(0;1)$, scende verso destra e sale verso sinistra, e sta tutto sopra l'asse $x$.{% endcapture %}
{% include esercizi/scegli-grafico.html id="rie-sg-terzo" base="3" scelte="su0;my;mx;mx+my" ok="2" s=_s %}
{% include spoiler.html testo="Indizio" %}
È decrescente, e non scende mai sotto l'asse $x$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Calcola il valore di ciascuna funzione in $x=-1$ e mettile in ordine, dal valore più piccolo al più grande.

{% capture _d %}[
{"t":"$y=3^x$","pos":0},
{"t":"$y=2^x$","pos":1},
{"t":"$y=\\left(\\frac12\\right)^x$","pos":2},
{"t":"$y=\\left(\\frac13\\right)^x$","pos":3}
]{% endcapture %}
{% include order.html id="rie-ord-meno-uno" dati=_d direz="dal valore più piccolo al più grande" %}
{% include spoiler.html testo="Indizio" %}
Un passo indietro divide per la base.
{% include spoiler-end.html %}
{% include ex-sol.html %}
In $x=-1$ i valori sono $\frac13$, $\frac12$, $2$ e $3$. A sinistra dell'asse $y$ le basi maggiori di $1$ danno valori piccoli, quelle fra $0$ e $1$ valori grandi.
{% include ex-sol-end.html %}

{% include ex.html diff=2 %}
Confronta i grafici di $y=2^x$ e di $y=5^x$.
{% capture _oRieConfr %}[
{"v":"a","t":"Il grafico di $5^x$ sta sempre sopra quello di $2^x$"},
{"v":"b","t":"Per $x>0$ il grafico di $5^x$ sta sopra, per $x<0$ sta sotto"},
{"v":"c","t":"Per $x>0$ il grafico di $5^x$ sta sotto, per $x<0$ sta sopra"},
{"v":"d","t":"I due grafici non si incontrano mai"}
]{% endcapture %}
{% include mcq.html id="rie-mcq-confronto" opts=_oRieConfr ok="b" s="Si incontrano in $(0;1)$. Con passi avanti, moltiplicare per $5$ fa crescere più in fretta che moltiplicare per $2$: $5^1=5>2^1=2$. Con passi indietro, dividere per $5$ fa scendere più in fretta: $5^{-1}=\frac15<2^{-1}=\frac12$." %}
{% include spoiler.html testo="Indizio" %}
Prova con $x=1$ e con $x=-1$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
{% capture _rRieTaglia %}$2^{-3}=\frac18$ è piccolo, ma positivo: il punto $(-3;\frac18)$ sta poco sopra l'asse $x$, non sopra. Ogni passo indietro dimezza, e la metà di un numero positivo è ancora positiva: il grafico si avvicina all'asse $x$ sempre di più, ma non lo tocca mai.{% endcapture %}
{% include risposta-aperta.html id="ra-rie-taglia-asse" tipo="errore" domanda="Un compagno disegna il grafico di $y=2^x$ in modo che tocchi l'asse $x$ in $x=-3$, «perché $2^{-3}$ è così piccolo che è praticamente zero». Dov'è l'errore?" risposta=_rRieTaglia %}
{% include spoiler.html testo="Indizio" %}
Quanto vale esattamente $2^{-3}$? È zero?
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=3 %}
{% capture _rRieSimm %}$\left(\frac14\right)^x=4^{-x}$: il valore che $\left(\frac14\right)^x$ ha in un certo $x$, $4^x$ lo ha in $-x$. Per esempio $\left(\frac14\right)^{-2}=16=4^2$. Quindi a ogni punto $(x;y)$ di un grafico corrisponde il punto $(-x;y)$ dell'altro, alla stessa altezza e dall'altra parte dell'asse $y$: è proprio la simmetria rispetto all'asse $y$.{% endcapture %}
{% include risposta-aperta.html id="ra-rie-simmetria" tipo="spiega" domanda="Senza disegnarli, spiega perché i grafici di $y=4^x$ e di $y=\left(\frac14\right)^x$ sono simmetrici rispetto all'asse $y$." risposta=_rRieSimm %}
{% include spoiler.html testo="Indizio" %}
Scrivi $\left(\frac14\right)^x$ come potenza di $4$.
{% include spoiler-end.html %}
{% include ex-end.html %}

### Traslazioni e riflessioni

{% include ex.html diff=1 %}
Collega ciascuna funzione con la trasformazione che porta dal grafico di $y=2^x$ al suo.

{% capture _dRieTr %}[
{"l":"$y=2^x+1$","r":"sale di $1$"},
{"l":"$y=2^{x+1}$","r":"si sposta di $1$ verso sinistra"},
{"l":"$y=2^{x-1}$","r":"si sposta di $1$ verso destra"},
{"l":"$y=-2^x$","r":"si ribalta rispetto all'asse $x$"},
{"l":"$y=2^{-x}$","r":"si ribalta rispetto all'asse $y$"}
]{% endcapture %}
{% include match.html id="rie-match-trasf" dati=_dRieTr col1="Funzione" col3="Trasformazione" %}
{% include spoiler.html testo="Indizio" %}
Se il cambiamento è dentro l'esponente riguarda le $x$, se è fuori riguarda le $y$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=1 %}
{% include fill-multi.html testo="Il grafico di $y=2^x+3$ taglia l'asse $y$ nel punto $(0;$ [4]$)$ e ha come asintoto la retta $y=$ [3]." s="$2^0+3=4$. Il grafico di $y=2^x$ è salito di $3$, e con lui l'asintoto." %}
{% include spoiler.html testo="Indizio" %}
Per il punto sull'asse $y$ metti $x=0$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=1 %}
{% include fill-multi.html testo="Nel grafico di $y=2^{x-3}$, il punto $(0;1)$ del grafico di $y=2^x$ va nel punto $($ [3] $;$ [1] $)$." s="$2^{x-3}$ vale $1$ quando l'esponente è zero, cioè in $x=3$: il grafico si è spostato di $3$ verso destra." %}
{% include spoiler.html testo="Indizio" %}
Per quale $x$ l'esponente $x-3$ è zero?
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=1 %}
Dove vanno i punti? Fai un passo dopo l'altro.

{% include esercizi/punti-trasformati.html id="rie-pt-giu-destra" passi="giu3;dx2" %}
{% include spoiler.html testo="Indizio" %}
Scendere cambia solo le $y$, spostarsi a destra solo le $x$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Dove vanno i punti, con le due simmetrie?

{% include esercizi/punti-trasformati.html id="rie-pt-simmetrie" punti="0,1,2" passi="my;mx" %}
{% include spoiler.html testo="Indizio" %}
Con la simmetria rispetto all'asse $y$ cambia segno la $x$; con quella rispetto all'asse $x$ cambia segno la $y$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Qual è il grafico di $y=2^{x-1}+1$?

{% capture _s %}Il grafico di $y=2^x$ si sposta di $1$ verso destra e sale di $1$: il punto $(0;1)$ va in $(1;2)$, e l'asintoto diventa $y=1$.{% endcapture %}
{% include esercizi/scegli-grafico.html id="rie-sg-destra-su" scelte="sx1+su1;dx1+su1;dx1+giu1;su2" ok="2" s=_s %}
{% include spoiler.html testo="Indizio" %}
Guarda prima l'asintoto, poi dove la curva vale $2$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Qual è il grafico di $y=-\left(\frac12\right)^x$?

{% capture _s %}$\left(\frac12\right)^x$ è decrescente e sta sopra l'asse $x$; il meno davanti lo ribalta sotto. Il grafico passa per $(0;-1)$, sta tutto sotto l'asse $x$ e, andando verso destra, sale verso l'asintoto $y=0$.{% endcapture %}
{% include esercizi/scegli-grafico.html id="rie-sg-meno-mezzo" scelte="my;mx+my;mx;my+giu1" ok="2" s=_s %}
{% include spoiler.html testo="Indizio" %}
Il meno davanti cambia segno a tutte le $y$: il grafico sta sotto l'asse $x$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Il grafico di $y=2^x$ viene spostato di $3$ verso destra e poi abbassato di $1$. Quale funzione si ottiene?
{% capture _oRieTrDes %}[
{"v":"a","t":"$y=2^{x-3}-1$"},
{"v":"b","t":"$y=2^{x+3}-1$"},
{"v":"c","t":"$y=2^{x-1}-3$"},
{"v":"d","t":"$y=2^{x-3}+1$"}
]{% endcapture %}
{% include mcq.html id="rie-mcq-scrivi-trasf" opts=_oRieTrDes ok="a" s="Verso destra di $3$: $x-3$ nell'esponente (il segno è al contrario). Giù di $1$: $-1$ fuori dall'esponente." %}
{% include spoiler.html testo="Indizio" %}
Controlla con il punto $(0;1)$: dove deve finire?
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
{% include fill-multi.html testo="Il grafico di $y=3^{x+1}-9$ taglia l'asse $y$ in $y=$ [-6|−6], l'asse $x$ in $x=$ [1], e ha come asintoto la retta $y=$ [-9|−9]." s="Con $x=0$: $3^1-9=-6$. Taglia l'asse $x$ dove $3^{x+1}=9=3^2$, cioè $x+1=2$, $x=1$. Il grafico è sceso di $9$, e con lui l'asintoto." %}
{% include spoiler.html testo="Indizio" %}
Per l'asse $x$: quando vale $9$ la potenza $3^{x+1}$?
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
{% include fill-multi.html testo="Il grafico di $y=8-2^x$ taglia l'asse $y$ in $y=$ [7], l'asse $x$ in $x=$ [3], e ha come asintoto la retta $y=$ [8]." s="$8-2^x=-2^x+8$: il grafico di $y=2^x$ ribaltato sotto l'asse $x$ e poi alzato di $8$. Con $x=0$: $8-1=7$; vale zero dove $2^x=8$, cioè in $x=3$." %}
{% include spoiler.html testo="Indizio" %}
Scrivilo come $-2^x+8$: quale ribaltamento, e quale traslazione?
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
{% capture _rRieAsi %}L'asintoto si sposta insieme al grafico. Il grafico di $y=2^x+1$ è quello di $y=2^x$ alzato di $1$: si avvicina alla retta $y=1$, non all'asse $x$. Infatti $2^x+1$ è sempre maggiore di $1$, perché $2^x$ è positivo: il grafico non scende mai fino all'asse $x$.{% endcapture %}
{% include risposta-aperta.html id="ra-rie-asintoto" tipo="errore" domanda="Un compagno dice: «Il grafico di $y=2^x+1$ ha come asintoto l'asse $x$, perché l'esponenziale si avvicina sempre all'asse $x$». Dov'è l'errore?" risposta=_rRieAsi %}
{% include spoiler.html testo="Indizio" %}
Che cosa succede all'asintoto quando il grafico sale?
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=3 %}
Il grafico di $y=2^{x-h}+k$ ha come asintoto la retta $y=-2$ e passa per il punto $(3;2)$.

{% include fill-multi.html testo="$k=$ [-2|−2], $\quad h=$ [1]" s="L'asintoto di $y=2^{x-h}+k$ è $y=k$, quindi $k=-2$. Poi $2^{3-h}-2=2$, cioè $2^{3-h}=4=2^2$: $3-h=2$, e $h=1$." %}
{% include spoiler.html testo="Indizio" %}
L'asintoto ti dà subito $k$; poi sostituisci il punto.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=3 %}
{% include fill-multi.html testo="Il grafico di $y=\left(\frac12\right)^{x-2}$ taglia l'asse $y$ in $y=$ [4], passa per il punto $(2;$ [1]$)$ e ha come asintoto la retta $y=$ [0]." s="È il grafico di $y=\left(\frac12\right)^x$ spostato di $2$ verso destra. Con $x=0$: $\left(\frac12\right)^{-2}=4$. In $x=2$ l'esponente è zero, e vale $1$. Gli spostamenti verso destra non cambiano l'asintoto." %}
{% include spoiler.html testo="Indizio" %}
Dove l'esponente è zero la funzione vale $1$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=3 %}
{% capture _rRieDue %}$y=2^{-x}+1$ è il simmetrico di $y=2^x$ rispetto all'asse $y$, alzato di $1$: taglia l'asse $y$ in $(0;2)$, è decrescente, sta tutto sopra la retta $y=1$, che è l'asintoto a destra. $y=-2^x+1$ è il simmetrico di $y=2^x$ rispetto all'asse $x$, alzato di $1$: taglia l'asse $y$ in $(0;0)$, cioè passa per l'origine, è decrescente, sta tutto sotto la retta $y=1$, che è l'asintoto a sinistra, e verso destra scende sempre più ripido. Hanno lo stesso asintoto e sono tutte e due decrescenti, ma uno sta sopra l'asintoto e l'altro sotto.{% endcapture %}
{% include risposta-aperta.html id="ra-rie-due-grafici" tipo="spiega" domanda="Descrivi i grafici di $y=2^{-x}+1$ e di $y=-2^x+1$: dove tagliano l'asse $y$, qual è l'asintoto, se sono crescenti o decrescenti. In che cosa si somigliano e in che cosa sono diversi? Disegnali prima sul quaderno." risposta=_rRieDue %}
{% include spoiler.html testo="Indizio" %}
Il meno nell'esponente ribalta rispetto all'asse $y$, il meno davanti rispetto all'asse $x$.
{% include spoiler-end.html %}
{% include ex-end.html %}

### Il valore assoluto

{% include ex.html diff=2 %}
{% include fill-multi.html testo="Il grafico di $y=\lvert 2^x-2\rvert$ tocca l'asse $x$ in $x=$ [1], l'asse $y$ in $y=$ [1] e, a sinistra, ha come asintoto la retta $y=$ [2]." s="$2^x-2=0$ quando $2^x=2$, cioè in $x=1$. Con $x=0$: $\lvert1-2\rvert=1$. La parte a sinistra di $x=1$ stava sotto l'asse $x$, con l'asintoto $y=-2$: ribaltata sopra, l'asintoto diventa $y=2$." %}
{% include spoiler.html testo="Indizio" %}
Disegna prima $y=2^x-2$, poi ribalta sopra la parte che sta sotto l'asse $x$.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=2 %}
Qual è il grafico di $y=\lvert 2^x-1\rvert$?

{% capture _s %}Il grafico di $y=2^x-1$ passa per l'origine; a sinistra sta sotto l'asse $x$, con l'asintoto $y=-1$. Il valore assoluto ribalta sopra questa parte: il grafico tocca l'asse $x$ solo nell'origine, e a sinistra si avvicina alla retta $y=1$.{% endcapture %}
{% include esercizi/scegli-grafico.html id="rie-sg-assoluto" scelte="giu1;giu1+abs;mx+su1;giu1+abs+su1" ok="2" s=_s %}
{% include spoiler.html testo="Indizio" %}
Il grafico non va mai sotto l'asse $x$, e passa per l'origine.
{% include spoiler-end.html %}
{% include ex-end.html %}

{% include ex.html diff=3 %}
Disegna sul quaderno il grafico di $y=\lvert 2^x-4\rvert$. Quante soluzioni ha l'equazione $\lvert 2^x-4\rvert=k$?

{% include fill-multi.html testo="Con $k=2$: [2] soluzioni; con $k=4$: [1] soluzione; con $k=-1$: [0] soluzioni." s="Le soluzioni sono i punti in cui il grafico incontra la retta orizzontale $y=k$. A sinistra il grafico si avvicina a $y=4$ senza raggiungerla, a destra sale senza limiti. Con $k=2$ la retta taglia sia la parte di sinistra sia quella di destra; con $k=4$ solo quella di destra; con $k=-1$ nessuna, perché il grafico non va mai sotto l'asse $x$." %}
{% include spoiler.html testo="Indizio" %}
Conta i punti in cui la retta orizzontale $y=k$ incontra il grafico.
{% include spoiler-end.html %}
{% include ex-end.html %}


# Esercizi simili alla verifica

Questi esercizi sono fatti come quelli della verifica. Nella prima parte ci sono quelli che servono per arrivare fino a $9$: domande di teoria, calcoli con le potenze, grafici e qualche problema. Nell'ultima parte ci sono quelli per aggiungere punti, che chiedono di costruire da soli il modello esponenziale a partire da una situazione.

Si risolvono per iscritto, sul quaderno, spiegando ogni passaggio. Niente calcolatrice. I grafici si disegnano a partire dalle trasformazioni, non con una tabella di valori. Se vi bloccate aprite l'indizio, e guardate la soluzione solo alla fine.

### Le domande di teoria

{% include ex.html diff=1 %}
Che cos'è la funzione esponenziale? Che cosa rappresentano la base $a$ e la variabile $x$? Perché si chiede che la base sia positiva e diversa da $1$?
{% include spoiler.html testo="Indizio" %}
Pensa ai passi: che cosa succede con la base $1$? E con la base $-4$, se fai mezzo passo?
{% include spoiler-end.html %}
{% include ex-sol.html %}
È la funzione $f(x)=a^x$: partendo da $1$, a ogni passo si moltiplica per la base $a$, e $x$ è il numero di passi, che può essere qualunque numero reale. La base deve essere diversa da $1$, perché moltiplicando sempre per $1$ il valore resterebbe sempre $1$: sarebbe una costante, non una grandezza che cresce o diminuisce. Deve essere positiva perché, per esempio, mezzo passo con la base $-4$ dovrebbe moltiplicare per un numero che, moltiplicato per sé stesso, dà $-4$, e un numero così non esiste: $(-4)^{\frac12}$ non ha senso.
{% include ex-sol-end.html %}

{% include ex.html diff=1 %}
Descrivi le caratteristiche del grafico di $y=a^x$ quando $a>1$ e quando $0<a<1$. Come si ottiene il grafico di $y=\left(\frac13\right)^x$ da quello di $y=3^x$? Perché?
{% include spoiler.html testo="Indizio" %}
Dove taglia l'asse $y$? È crescente o decrescente? Dov'è l'asintoto? E ricorda che $\left(\frac13\right)^x=3^{-x}$.
{% include spoiler-end.html %}
{% include ex-sol.html %}
In entrambi i casi il grafico passa per $(0;1)$, sta tutto sopra l'asse $x$ e ha l'asintoto $y=0$. Con $a>1$ è crescente, sempre più ripido verso destra, e l'asintoto è a sinistra; con $0<a<1$ è decrescente, e l'asintoto è a destra. Il grafico di $y=\left(\frac13\right)^x$ è il simmetrico di quello di $y=3^x$ rispetto all'asse $y$, perché $\left(\frac13\right)^x=3^{-x}$: il valore che una funzione ha in $x$, l'altra lo ha in $-x$.
{% include ex-sol-end.html %}

{% include ex.html diff=2 %}
Spiega, usando i passi, perché $a^{-1}=\dfrac1a$ e perché $a^{\frac12}=\sqrt a$.
{% include spoiler.html testo="Indizio" %}
Un passo indietro deve disfare un passo avanti; due mezzi passi fanno un passo intero.
{% include spoiler-end.html %}
{% include ex-sol.html %}
Un passo avanti moltiplica per $a$; un passo indietro deve disfarlo, quindi divide per $a$: partendo da $1$ si arriva a $1:a=\frac1a$. Mezzo passo moltiplica per un numero $b$ tale che due mezzi passi, cioè due moltiplicazioni per $b$, diano un passo intero: $b\cdot b=a$. Il numero positivo che, moltiplicato per sé stesso, dà $a$ è $\sqrt a$.
{% include ex-sol-end.html %}

{% include ex.html diff=2 %}
Vero o falso? Motiva ogni risposta.

(a) $2^{-x}$ è un numero negativo per ogni $x$ positivo.

(b) $3^x>2^x$ per ogni numero reale $x$.

(c) $f(x)=(-2)^x$ è una funzione esponenziale.

(d) I grafici di $y=5^x$ e di $y=\left(\frac15\right)^x$ hanno un solo punto in comune.
{% include spoiler.html testo="Indizio" %}
Nella (b) prova con un numero negativo, per esempio $x=-1$. Nella (d) ricorda che uno dei due grafici è il simmetrico dell'altro.
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) Falso: $2^{-x}=\frac1{2^x}$, e dividendo $1$ per un numero positivo si ottiene un numero positivo. (b) Falso: è vero per $x>0$, ma con $x=0$ i due valori sono uguali e con $x=-1$ si ha $3^{-1}=\frac13<\frac12=2^{-1}$. (c) Falso: la base deve essere positiva; per esempio $(-2)^{\frac12}$ non esiste. (d) Vero: i due grafici sono simmetrici rispetto all'asse $y$ e si incontrano solo in $(0;1)$; per $x>0$ uno sta sopra $1$ e l'altro sotto, per $x<0$ il contrario.
{% include ex-sol-end.html %}

### Le potenze

{% include ex.html diff=1 %}
Senza calcolatrice, metti in ordine dal più piccolo al più grande:

$$4^{-1},\qquad 2^{-3},\qquad 8^{\frac13},\qquad \left(\frac12\right)^{-2},\qquad 9^0.$$

{% include spoiler.html testo="Indizio" %}
Calcola ciascun numero: passi indietro, radici, e ricorda che cosa succede con zero passi.
{% include spoiler-end.html %}
{% include ex-sol.html %}
$4^{-1}=\frac14$, $2^{-3}=\frac18$, $8^{\frac13}=2$, $\left(\frac12\right)^{-2}=4$, $9^0=1$. In ordine: $2^{-3}<4^{-1}<9^0<8^{\frac13}<\left(\frac12\right)^{-2}$.
{% include ex-sol-end.html %}

{% include ex.html diff=2 %}
Calcola senza calcolatrice: (a) $8^{\frac23}\cdot4^{-\frac12}$; (b) $\left(27^{\frac13}\right)^{-2}$; (c) $\left(2^{-1}+2^{-2}\right)^{-1}$; (d) $32^{\frac35}$.
{% include spoiler.html testo="Indizio" %}
Fai prima le radici. Nella (c), dentro la parentesi c'è una somma: calcolala prima di fare l'esponente.
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) $8^{\frac23}=\left(\sqrt[3]8\right)^2=4$ e $4^{-\frac12}=\frac1{\sqrt4}=\frac12$, quindi il risultato è $2$. (b) $27^{\frac13}=3$, e $3^{-2}=\frac19$. (c) $\frac12+\frac14=\frac34$, e $\left(\frac34\right)^{-1}=\frac43$. (d) $\sqrt[5]{32}=2$, e $2^3=8$.
{% include ex-sol-end.html %}

{% include ex.html diff=2 %}
Scrivi come un'unica potenza di $3$ e di $2$: (a) $\dfrac{3^4\cdot9^{-1}}{27}$; (b) $\left(4^3\cdot2^{-5}\right)^{\frac12}$.
{% include spoiler.html testo="Indizio" %}
Scrivi prima $9$ e $27$ come potenze di $3$, e $4$ come potenza di $2$.
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) $\dfrac{3^4\cdot3^{-2}}{3^3}=3^{4-2-3}=3^{-1}$. (b) $4^3=2^6$, quindi $\left(2^6\cdot2^{-5}\right)^{\frac12}=\left(2^1\right)^{\frac12}=2^{\frac12}$.
{% include ex-sol-end.html %}

### I grafici

{% include ex.html diff=2 %}
Sia $f(x)=2^{x+1}-4$.

(a) Partendo da $y=2^x$, con quali trasformazioni ottieni il grafico di $f$? Disegnalo a partire dalle trasformazioni, non con una tabella di valori.

(b) Trova i punti in cui il grafico tocca l'asse $x$ e quello in cui tocca l'asse $y$. Qual è l'asintoto?

(c) Disegna il grafico di $y=\lvert f(x)\rvert$: in quali punti tocca gli assi? Qual è l'asintoto?
{% include spoiler.html testo="Indizio" %}
Il $+1$ nell'esponente sposta il grafico in orizzontale, il $-4$ fuori in verticale: attento al verso.
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) Il grafico di $y=2^x$ si sposta di $1$ verso **sinistra** e poi scende di $4$. Il punto $(0;1)$ va in $(-1;1)$ e poi in $(-1;-3)$; l'asintoto diventa $y=-4$. (b) Asse $y$: $f(0)=2-4=-2$, punto $(0;-2)$. Asse $x$: $2^{x+1}=4=2^2$, cioè $x+1=2$, $x=1$: punto $(1;0)$. Asintoto $y=-4$, a sinistra. (c) La parte a sinistra di $x=1$, che sta sotto l'asse $x$, si ribalta sopra: il grafico tocca l'asse $x$ in $(1;0)$ e l'asse $y$ in $(0;2)$, e a sinistra si avvicina alla retta $y=4$.
{% include ex-sol-end.html %}

{% include ex.html diff=2 %}
Sia $f(x)=4-2^{x-1}$.

(a) Partendo da $y=2^x$, con quali trasformazioni ottieni il grafico di $f$? Disegnalo a partire dalle trasformazioni, non con una tabella di valori.

(b) Trova i punti in cui il grafico tocca l'asse $x$ e quello in cui tocca l'asse $y$. Qual è l'asintoto?

(c) $f$ è crescente o decrescente?
{% include spoiler.html testo="Indizio" %}
Scrivi $f(x)=-2^{x-1}+4$: c'è uno spostamento orizzontale, un ribaltamento e uno spostamento verticale.
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) Il grafico di $y=2^x$ si sposta di $1$ verso destra ($y=2^{x-1}$), si ribalta rispetto all'asse $x$ ($y=-2^{x-1}$) e sale di $4$. (b) Asse $y$: $f(0)=4-\frac12=\frac72$, punto $\left(0;\frac72\right)$. Asse $x$: $2^{x-1}=4=2^2$, quindi $x-1=2$ e $x=3$: punto $(3;0)$. L'asintoto è la retta $y=4$, a sinistra. (c) Decrescente: il ribaltamento rispetto all'asse $x$ ha trasformato la curva crescente in una decrescente.
{% include ex-sol-end.html %}

{% include ex.html diff=3 %}
Sia $g(x)=1-\left(\frac13\right)^x$.

(a) Partendo da $y=3^x$, con quali trasformazioni ottieni il grafico di $g$? Disegnalo a partire dalle trasformazioni.

(b) Trova i punti in cui il grafico tocca gli assi e l'asintoto. $g$ è crescente o decrescente?
{% include spoiler.html testo="Indizio" %}
Scrivi $g(x)=-\left(\frac13\right)^x+1$, e ricorda che $\left(\frac13\right)^x=3^{-x}$.
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) $g(x)=-3^{-x}+1$: il grafico di $y=3^x$ si ribalta rispetto all'asse $y$ (diventa $y=\left(\frac13\right)^x$, decrescente), poi rispetto all'asse $x$ (diventa $y=-\left(\frac13\right)^x$, sotto l'asse $x$) e infine sale di $1$. (b) $g(0)=1-1=0$: il grafico passa per l'origine, che è l'unico punto in comune con gli assi. L'asintoto è $y=1$, a destra. Due ribaltamenti rendono la funzione di nuovo crescente: a destra sale verso la retta $y=1$, a sinistra scende sempre più ripida.
{% include ex-sol-end.html %}

{% include ex.html diff=3 %}
Il grafico di $y=2^{x-h}+k$ ha come asintoto la retta $y=2$ e passa per il punto $(1;3)$. Trova $h$ e $k$, e il punto in cui il grafico tocca l'asse $y$.
{% include spoiler.html testo="Indizio" %}
L'asintoto ti dà $k$. Poi sostituisci il punto: quando vale $1$ una potenza di $2$?
{% include spoiler-end.html %}
{% include ex-sol.html %}
L'asintoto è $y=k$, quindi $k=2$. Poi $2^{1-h}+2=3$, cioè $2^{1-h}=1$: l'esponente è zero, $h=1$. La funzione è $y=2^{x-1}+2$, e con $x=0$ vale $\frac12+2=\frac52$: il grafico tocca l'asse $y$ in $\left(0;\frac52\right)$.
{% include ex-sol-end.html %}

{% include ex.html diff=3 %}
Scrivi una funzione esponenziale il cui grafico sia decrescente, abbia come asintoto la retta $y=3$ e tocchi l'asse $y$ nel punto $(0;5)$. Controlla che vada bene.
{% include spoiler.html testo="Indizio" %}
Decrescente: base fra $0$ e $1$. Asintoto $y=3$: si alza di $3$. Poi in $x=0$ deve valere $5$: sposta il grafico a destra o a sinistra finché ci arriva.
{% include spoiler-end.html %}
{% include ex-sol.html %}
Per esempio $y=\left(\frac12\right)^{x-1}+3$. È decrescente, perché la base $\frac12$ è fra $0$ e $1$; l'asintoto è $y=3$; con $x=0$ vale $\left(\frac12\right)^{-1}+3=2+3=5$. Vanno bene anche altre risposte, per esempio $y=\left(\frac14\right)^{x+\frac12}+3$: l'importante è controllare le tre richieste.
{% include ex-sol-end.html %}

### I problemi

{% include ex.html diff=2 %}
Un foglio di carta spesso $0{,}1\ \text{mm}$ viene piegato a metà, poi ancora a metà, e così via. Dopo $n$ pieghe lo spessore è $s(n)=0{,}1\cdot2^n$ millimetri.

(a) Quanto è spesso dopo $10$ pieghe? (Ricorda: $2^{10}=1024$.)

(b) Dopo quante pieghe supererebbe il metro?

(c) Nella realtà, un foglio non si riesce a piegare più di $7$ o $8$ volte. Prova a spiegare perché, guardando come cresce lo spessore.
{% include spoiler.html testo="Indizio" %}
Un metro sono $1000\ \text{mm}$: quando $0{,}1\cdot2^n$ supera $1000$, cioè quando $2^n$ supera $10\,000$?
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) $0{,}1\cdot1024=102{,}4\ \text{mm}$, circa $10\ \text{cm}$. (b) Serve $2^n>10\,000$: $2^{13}=8192$ non basta, $2^{14}=16\,384$ sì. Dopo $14$ pieghe. (c) A ogni piega lo spessore raddoppia, mentre la lunghezza del foglio si dimezza: dopo $7$ pieghe il foglio è $128$ volte più spesso e $128$ volte più corto, ed è diventato un blocchetto troppo spesso e piccolo per piegarsi ancora.
{% include ex-sol-end.html %}

{% include ex.html diff=2 %}
Alle 16 un video su internet ha $1000$ visualizzazioni, e ogni ora il loro numero triplica.

(a) Scrivi la funzione $v(t)$ che dà il numero di visualizzazioni $t$ ore dopo le 16. Quante sono alle 20?

(b) Quante erano alle 15?

(c) A che ora il video supera il milione di visualizzazioni?
{% include spoiler.html testo="Indizio" %}
Ogni ora si moltiplica per $3$, partendo da $1000$. Alle 15 è un passo indietro.
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) $v(t)=1000\cdot3^t$; alle 20 sono passate $4$ ore: $1000\cdot81=81\,000$. (b) Alle 15, $t=-1$: $1000\cdot3^{-1}\approx333$. (c) Serve $3^t>1000$: $3^6=729$ non basta, $3^7=2187$ sì. Dopo $7$ ore, cioè alle 23.
{% include ex-sol-end.html %}

### Per aggiungere punti

{% include ex.html diff=3 %}
Nella leggenda della scacchiera, sulla prima casella c'è $1$ chicco di riso, sulla seconda $2$, sulla terza $4$, e così via, raddoppiando ogni volta. Per fare i conti a mente, usa $2^{10}=1024\approx1000$.

(a) Quanti chicchi ci sono sulla casella numero $n$?

(b) Quanti chicchi ci sono, più o meno, sulla casella numero $21$? Servono circa $40$ chicchi per fare un grammo di riso: quanti chilogrammi di riso ci sono su quella casella?

(c) E sull'ultima casella, la numero $64$? Quanti chilogrammi?

(d) In tutto il mondo si producono ogni anno circa $800$ miliardi di chilogrammi di riso. Quanti anni di raccolto servirebbero per riempire **soltanto** l'ultima casella?
{% include spoiler.html testo="Indizio" %}
Sulla casella $n$ hai fatto $n-1$ raddoppi. Poi scomponi l'esponente: $2^{20}=\left(2^{10}\right)^2$ e $2^{63}=2^3\cdot\left(2^{10}\right)^6$.
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) $2^{n-1}$ chicchi. (b) Sulla casella $21$: $2^{20}=\left(2^{10}\right)^2\approx1000^2=1\,000\,000$ chicchi, cioè $1\,000\,000:40=25\,000$ grammi, $25\ \text{kg}$. (c) Sulla casella $64$: $2^{63}=2^3\cdot\left(2^{10}\right)^6\approx8\cdot10^{18}$ chicchi, cioè $8\cdot10^{18}:40=2\cdot10^{17}$ grammi, $2\cdot10^{14}\ \text{kg}$. (d) $800$ miliardi di chilogrammi sono $8\cdot10^{11}\ \text{kg}$, e $\dfrac{2\cdot10^{14}}{8\cdot10^{11}}=250$: servirebbero circa $250$ anni di raccolto mondiale, solo per l'ultima casella.
{% include ex-sol-end.html %}

{% include ex.html diff=3 %}
In uno yogurt ci sono $1000$ batteri, e ogni batterio si divide in due ogni $20$ minuti.

(a) Quanti batteri ci sono dopo un'ora? Scrivi la funzione $N(t)$ che dà il numero di batteri dopo $t$ minuti.

(b) Quanti batteri ci sono dopo $10$ minuti? E quanti ce n'erano $20$ minuti prima dell'inizio?

(c) Dopo quanto tempo, più o meno, i batteri superano il milione?
{% include spoiler.html testo="Indizio" %}
In $t$ minuti i raddoppi sono $\frac{t}{20}$. Dieci minuti sono mezzo raddoppio: per che cosa moltiplica mezzo passo?
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) In un'ora i raddoppi sono $3$: $1000\cdot2^3=8000$ batteri. In $t$ minuti i raddoppi sono $\frac t{20}$, quindi $N(t)=1000\cdot2^{\frac t{20}}$. (b) Dopo $10$ minuti: $1000\cdot2^{\frac12}=1000\sqrt2\approx1414$ batteri. Venti minuti prima: $1000\cdot2^{-1}=500$. (c) Serve $2^{\frac t{20}}>1000$: siccome $2^{10}=1024$, bastano $10$ raddoppi, cioè $200$ minuti, circa $3$ ore e $20$ minuti.
{% include ex-sol-end.html %}

{% include ex.html diff=3 %}
Una pallina viene lasciata cadere da un'altezza di $256\ \text{cm}$. A ogni rimbalzo risale fino ai $\frac34$ dell'altezza da cui è caduta.

(a) Scrivi la funzione $h(n)$ che dà l'altezza raggiunta dopo $n$ rimbalzi.

(b) Quanto in alto arriva dopo $4$ rimbalzi?

(c) Secondo questo modello, la pallina smette mai di rimbalzare? Come si vede dal grafico di $h$?

(d) Nella realtà, dopo un po' la pallina si ferma. Perché, a un certo punto, il modello non funziona più?
{% include spoiler.html testo="Indizio" %}
A ogni rimbalzo l'altezza si moltiplica per $\frac34$. Nella (b), osserva che $256=4^4$.
{% include spoiler-end.html %}
{% include ex-sol.html %}
(a) $h(n)=256\cdot\left(\frac34\right)^n$. (b) $h(4)=256\cdot\dfrac{3^4}{4^4}=256\cdot\dfrac{81}{256}=81\ \text{cm}$. (c) No: $\left(\frac34\right)^n$ non diventa mai zero, e il grafico si avvicina all'asse $x$ (l'asintoto) senza toccarlo. Secondo il modello la pallina fa infiniti rimbalzi, sempre più bassi. (d) Il modello dice che a ogni rimbalzo si perde sempre la stessa frazione dell'altezza. Quando i rimbalzi diventano di pochi millimetri, però, la pallina non riesce più a staccarsi dal pavimento: le piccole deformazioni e gli attriti contano più del rimbalzo, e la pallina si ferma.
{% include ex-sol-end.html %}

{% include ex.html diff=3 %}
Quante soluzioni ha l'equazione $2^x=3-x$? Rispondi disegnando, sullo stesso piano, i grafici di $y=2^x$ e di $y=3-x$. Riesci a trovare la soluzione?
{% include spoiler.html testo="Indizio" %}
Una delle due funzioni è crescente, l'altra decrescente: quante volte possono incontrarsi? Poi prova qualche numero intero.
{% include spoiler-end.html %}
{% include ex-sol.html %}
$y=2^x$ è crescente, $y=3-x$ è una retta decrescente: i due grafici si incontrano in un solo punto, quindi l'equazione ha una sola soluzione. Provando con $x=1$: $2^1=2$ e $3-1=2$. La soluzione è $x=1$.
{% include ex-sol-end.html %}


{% comment %}
1. Dalla grandezza alla funzione

Si parte dalla riga «dopo $x$ passi, partendo da $q$: $q\cdot a^x$» della tabella. Con $q=1$ resta $f(x)=a^x$, dove $x$ è il numero di passi.
La domanda che fa da ponte: e se i passi non sono interi? Quanto vale $2^{1/2}$, o $2^{-1}$? Qui si apre la parte 2.
Riquadro di definizione con $a>0$ e $a\neq1$, motivati:
con $a=1$ si moltiplica sempre per 1, quindi la grandezza resta costante, come una lineare con $m=0$;
con $a<0$ si arriva a $(-4)^{1/2}$, che non esiste.
Verifica Subito: quali sono funzioni esponenziali? Per esempio $2^x$, $x^2$, $\left(\frac13\right)^x$, $(-2)^x$, $1^x$, $3\cdot 2^x$.

3. Il grafico di $a^x$ con $a>1$

Prima chiedi di prevedere com'è il grafico, poi lo confronti con tabella e grafico veri.
Le proprietà da ricavare: passa per $(0,1)$, è sempre positivo, ha l'asintoto $y=0$, è crescente e iniettivo.
Il confronto fra basi diverse con uno slider su $a$.

7. Modelli: $N(t)=N_0\cdot 2^{t/T}$ e $N_0\cdot\left(\frac12\right)^{t/T}$

Riprendi le ninfee e i salvadanai, poi la caffeina, che si dimezza in circa 5 ore, e il carbonio-14 con Ötzi.
Attività di misura: una pallina che rimbalza, ripresa al rallentatore. Calcolano i rapporti fra le altezze e trovano il fattore.


9. Ponte verso il logaritmo

$2^x=10$: quanto vale $x$? La funzione è invertibile, ma non sappiamo ancora scrivere l'inversa. Il capitolo dopo comincia da qui.

10. Chiusura secondo la GUIDA-CAPITOLI

«In sintesi», «Sai fare?», schema riassuntivo.
Esercizi di riepilogo divisi per gruppi: potenze, grafici, trasformazioni, modelli. Poi gli esercizi tipo verifica.

Se il tempo è poco il nucleo sono le parti 1, 2, 3, 4 e 7. Le parti 6 e 8 sono le prime da tagliare.





{% endcomment %}
