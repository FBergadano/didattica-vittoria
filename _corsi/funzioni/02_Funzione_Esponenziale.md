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

{% include box-esempio.html testo="Esempio: quale salvadanaio scegli?" %}
Ti offrono due salvadanai magici, che potrai aprire fra un mese. Nel primo, il giorno $1$ ci sono $1000$ euro, e ogni giorno se ne aggiungono altri $1000$. Nel secondo, il giorno $1$ c'è $1$ centesimo, e ogni giorno quello che c'è dentro raddoppia. Puoi prenderne uno solo, e lo apri il giorno $30$. Quale scegli?

{% include figura.html id="salvadanaio" src="/corsi/immagini/esponenziale-salvadanaio.webp" didascalia="Un salvadanaio. (Foto: Ken Teegardin, CC BY-SA 2.0)" alt="Un salvadanaio rosa a forma di maialino, appoggiato su un mucchio di monete da un centesimo" larghezza="220px" %}

{% capture _oSalv %}[
{"v":"a","t":"Il primo: $1000$ euro al giorno sono tantissimi"},
{"v":"b","t":"Il secondo: il centesimo che raddoppia"},
{"v":"c","t":"Più o meno è lo stesso"}
]{% endcapture %}
{% include mcq.html id="mcq-salvadanaio" opts=_oSalv ok="b" s="Il secondo, e di gran lunga! Apri la soluzione per vedere i conti." %}

{% include spoiler.html testo="Mostra la soluzione" %}
Il primo salvadanaio è una grandezza lineare, perché ogni giorno si sommano $1000$ euro. Il secondo è una grandezza esponenziale, perché ogni giorno si moltiplica per $2$. Dal giorno $1$ al giorno $30$ ci sono $29$ passi. Quindi, nel primo salvadanaio il giorno $30$ ci sono

$$1000+1000\cdot 29 = 30\,000\ \text{euro},$$

mentre nel secondo ci sono

$$0{,}01\cdot 2^{29} = 5\,368\,709{,}12\ \text{euro}.$$

Più di cinque milioni di euro! Guarda che cosa succede nei giorni in mezzo.

| Giorno | Primo salvadanaio (€) | Secondo salvadanaio (€) |
|---|---|---|
| $1$ | $1000$ | $0{,}01$ |
| $2$ | $2000$ | $0{,}02$ |
| $3$ | $3000$ | $0{,}04$ |
| $10$ | $10\,000$ | $5{,}12$ |
| $20$ | $20\,000$ | $5242{,}88$ |
| $22$ | $22\,000$ | $20\,971{,}52$ |
| $23$ | $23\,000$ | $41\,943{,}04$ |
| $30$ | $30\,000$ | $5\,368\,709{,}12$ |

Il giorno $10$ nel secondo salvadanaio ci sono solo cinque euro, e chi l'ha scelto si starà già pentendo. Fino al giorno $22$ il primo è ancora in vantaggio, ma il giorno $23$ il secondo lo supera, e da lì in poi non c'è più gara.
{% include spoiler-end.html %}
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
{% include scorri-slide.html titolo="Quanti antenati!" %}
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

{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="E se lo pieghi 42 volte?" %}
Immagina di riuscire a piegare a metà $42$ volte un foglio spesso $0{,}1\ \text{mm}$. Secondo te, fin dove arriverebbe? (Non servono conti: prova a indovinare.)
{% capture _oFoglio %}[
{"v":"a","t":"Al soffitto della classe"},
{"v":"b","t":"In cima alla Mole Antonelliana"},
{"v":"c","t":"In cima all'Everest"},
{"v":"d","t":"Oltre la Luna"}
]{% endcapture %}
{% include mcq.html id="mcq-foglio-luna" opts=_oFoglio ok="d" s="Lo spessore è $0{,}1\ \text{mm}\cdot 2^{42}$, cioè circa $440\,000\ \text{km}$. La Luna è in media a $384\,000\ \text{km}$ da noi!" %}
{% include scorri-slide-end.html %}
{% include scorri-slide.html titolo="Troppi antenati" %}
Hai $2$ genitori, $4$ nonni, $8$ bisnonni: a ogni generazione, andando indietro, il numero raddoppia. Trenta generazioni fa, cioè circa $800$ anni fa, avresti dunque $2^{30}$ antenati: più di un miliardo. Ma a quell'epoca sulla Terra vivevano circa $400$ milioni di persone!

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
Il giorno $29$! Basta un raddoppio per passare da metà stagno allo stagno intero. Andiamo all'indietro, dividendo ogni volta per $2$:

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
Sposta lo slider per cambiare la base $a$ da $2$ a $4$, e guarda come cambia la curva. Ritrovi anche i punti che hai calcolato tu?

{% include lab-virtuali/grafico-esponenziale-lab.html %}
{% include box-end.html %}

{% include margin-note.html testo="che cosa si vede nel grafico" %}
Confrontalo con la tua previsione. La curva passa per il punto $(0;1)$, perché con zero passi si resta a $1$, qualunque sia la base. Andando verso destra sale, e sempre più ripidamente: ogni passo avanti moltiplica l'altezza per $2$. Andando verso sinistra, invece, ogni passo indietro dimezza l'altezza: la curva scende, ma non arriva mai a zero, perché la metà di un numero positivo è ancora un numero positivo. Si avvicina all'asse $x$ quanto vogliamo, senza mai toccarlo. Una retta a cui un grafico si avvicina sempre di più, senza raggiungerla, si chiama <definizione>asintoto</definizione>: per $y=2^x$ l'asintoto è l'asse $x$, cioè la retta $y=0$.
{% include margin-note-end.html %}

{% include box-imp.html testo="Il grafico con la base maggiore di 1" %}
Il grafico della funzione esponenziale $f(x)=a^x$ con $a>1$     
- <u markdown="span">passa sempre per il punto $(0;1)$</u>;
- sta tutto **sopra** l'asse $x$: $a^x$ è sempre positivo;
- è **crescente**: più grande è $x$, più grande è $a^x$, e cresce sempre più rapidamente;
- verso sinistra si avvicina all'asse $x$ senza toccarlo: la retta $y=0$ è un **asintoto**.
{% include box-end.html %}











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

4. Il caso $0<a<1$ come specchio

$\left(\frac1a\right)^x = a^{-x}$ è il simmetrico di $a^x$ rispetto all'asse $y$, cioè una trasformazione del capitolo precedente. Niente seconda trattazione da capo.
Due errori tipici da mostrare: $a^{-x}\neq\left(\frac1a\right)^{-x}$ e $-2^x\neq(-2)^x$.

5. Trasformazioni

$2^x-1$, $2^{x-1}$, $-2^x$, $\lvert 2^x-4\rvert$, con lo stesso metodo che hanno appena usato in verifica.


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
