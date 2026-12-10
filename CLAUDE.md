# CLAUDE.md — Didattica Vittoria Liceo Vittoria
# Claude Code legge questo file automaticamente ad ogni sessione.

## Chi sono e cosa sto costruendo

Sono il Prof. Fulvio Bergadano, fisico teorico, docente di Matematica e Fisica
al Liceo Vittoria di Torino. Conosco bene LaTeX, Julia, Python e Git.
Non sono esperto di HTML/CSS/JS — non spiegarmi il codice a meno che non lo chieda.
Questo è un sito didattico Jekyll su GitHub Pages per i miei studenti.

## Corsi

Il sito è organizzato per **argomento**, non per classe: ogni argomento è una
cartella in `_corsi/` con dentro i capitoli numerati (`00_Nome.md`,
`01_Nome.md`, ...). Il numero all'inizio del nome file è solo una convenzione
per tenerli ordinati nel finder — l'ordine vero (pagina del corso, link
"precedente/successivo") dipende **solo** dal campo `numero` nel front matter.

| Cartella in `_corsi/` | Argomento | Materia |
|---|---|---|
| `equazioni-di-II-grado/` | Le Equazioni di Secondo Grado | matematica |
| `funzioni/` | Le Funzioni | matematica |
| `introduzione-alla-fisica/` | Introduzione alla Fisica | fisica |
| `meccanica/` | Meccanica | fisica |
| `termodinamica/` | Termodinamica | fisica |
| `gravitazione-elettromagnetismo/` | La Gravitazione e l'Elettromagnetismo | fisica |
| `cittadinanza/` | Cittadinanza e Prospettive Globali | cittadinanza |
| `cittadinanza/clima/` (pagina `clima.md`) | Il Riscaldamento Globale | cittadinanza |
| `cittadinanza/dissenso-eresia/` | Dissenso ed Eresia | cittadinanza |

Un argomento con un solo capitolo può saltare il menù dei capitoli: con
`diretto: true` nella pagina di presentazione, la scheda della home porta
subito al capitolo (es. `dissenso-eresia.md`); nel capitolo, `unico: true`
toglie l'etichetta "Capitolo 1".

Ogni argomento ha anche una pagina di presentazione `_corsi/<argomento>.md`
(layout `corso`) con titolo, `slug` e `ordine` (posizione all'interno della
sua sezione nella home).

La home page (`index.md`) mostra tre sezioni **chiaramente distinte**, una per
materia — Matematica, Fisica, Cittadinanza — ciascuna con la propria griglia di
argomenti, filtrata per `materia` e ordinata per `ordine`. Aggiungendo un nuovo
argomento non serve toccare `index.md`: basta impostare il campo `materia`
giusto nel front matter della pagina di presentazione, e comparirà da solo
nella sezione corretta.

Per ora la sezione Matematica contiene "Le Equazioni di Secondo Grado"
(capitoli: Le equazioni incomplete, Le equazioni complete e la formula
risolutiva, Le equazioni frazionarie, La parabola) e poi "Le Funzioni"
(capitoli: Le funzioni algebriche, La funzione esponenziale, La funzione
logaritmo, Le funzioni goniometriche) — il resto del materiale di matematica
non è online: gli appunti LaTeX di matematica e fisica vivono solo in
`_corsi/Appunti/`, vedi sotto.

### Cartella `_corsi/Appunti/`

Dentro `_corsi/Appunti/<classe>/` (es. `fisica-3b/`, `matematica-4acd/`) stanno
**solo** i file LaTeX degli appunti (`appunti-*.tex/.pdf/.log/.aux/.out/.synctex.gz`),
esclusi dalla build Jekyll (vedi `exclude:` in `_config.yml`). Non ci va
contenuto `.md` del sito: quello vive tutto nelle cartelle per argomento sopra.

## Apertura di ogni capitolo

Subito dopo la citazione d'apertura (`<cit>`), ogni capitolo ha un riquadro che
racconta in poche righe (2–4 frasi, in seconda persona, niente elenchi) che cosa
lo studente imparerà, nell'ordine del capitolo:

```liquid
{% include box-obiettivi.html %}
Scopri … Impari … Infine …
{% include box-end.html %}
```

Quando si aggiunge o si toglie una sezione (o la si commenta), il riquadro va
aggiornato.

## Guida per i nuovi capitoli

La scaletta di ogni capitolo, le convenzioni (tono, notazione, box, quiz,
niente codice nei `.md`) e la lista di controllo prima di pubblicare sono in
**`GUIDA-CAPITOLI.md`**: seguila sempre quando scrivi o rivedi un capitolo.

## Regola fondamentale sui file

Fulvio modifica SOLO:
- `_corsi/*.md` — contenuto dei corsi
- `_sass/STILE.scss` — colori e font
- `_config.yml` — configurazione generale

NON toccare mai: `_layouts/`, `_includes/`, `assets/css/main.scss`
Questi file sono gestiti da Claude e non vanno modificati manualmente.

### Riordinare i capitoli

L'ordine dei capitoli dipende **solo** dal campo `numero` nel front matter, mai
dal nome del file — per spostare un capitolo dalla posizione 2 alla 3 basta
cambiare `numero: 2` → `numero: 3`. Rinominare anche il file (`02_X.md` →
`03_X.md`) è facoltativo: cambia l'URL, ma non è richiesto perché
l'ordinamento funzioni.

Attenzione: `prev_cap`/`next_cap` cercano una corrispondenza *esatta* di
`numero` (vedi `_layouts/capitolo.html`), quindi due capitoli con lo stesso
`numero`, o un buco nella sequenza, rompono quei link — quando riordini,
aggiorna a cascata anche gli altri capitoli dello stesso argomento se
necessario.

## Struttura di un capitolo (da usare sempre)

```html
<section id="capN" class="chapter-section">
<header class="chapter-header">
  <span class="chapter-number">Capitolo N</span>
  <h2 class="chapter-title">Titolo</h2>
</header>
<div class="prose">

Testo in Markdown. Formule inline $f(x)$ e display $$\int_a^b f(x)\,dx$$.

</div>
</section>
```

## Box di contenuto disponibili

Tutti i box si aprono con `{% include box-XXX.html testo="..." %}` e si chiudono con `{% include box-end.html %}`.

| Include | Colore | Uso |
|---|---|---|
| `box-def.html` | cyan | Definizioni |
| `box-thm.html` | teal | Teoremi, proposizioni |
| `box-warn.html` | rosso | Attenzione, errori comuni |
| `box-ex.html` | viola | Esempi risolti |
| `box-proof.html` | grigio | Dimostrazioni |
| `box-note.html` | arancio | Note, approfondimenti |
| `box-imp.html`  | ambra + barra cyan destra | Punti importanti da ricordare (nuovi, appena spiegati) |
| `box-ricorda.html` | indaco | Richiamo sintetico di un concetto/formula già visti in precedenza, prima di riusarli (es. prima di sostituire una variabile in una formula nota) |
| `box-esempio.html` | lampone | Esempi svolti (non numerati). Più esempi di fila: un solo riquadro con `scorri.html`, una slide per esempio |
| `box-anim.html` | finestra con barra scura | Animazioni e simulazioni di `lab-virtuali/` (con dentro il paragrafo di istruzioni), per staccarle dal testo. Non per le animazioni di formule e unità, che restano nel testo |

Esempio:
```
{% include box-def.html testo="Derivata" %}
La derivata di $f$ in $x_0$ è $f'(x_0) = \lim_{h\to 0}\frac{f(x_0+h)-f(x_0)}{h}$.
{% include box-end.html %}
```

## Esercizi interattivi

### Box esercizio (numerazione automatica)

```liquid
# Senza soluzione
{% include ex.html %}
Testo dell'esercizio con $formule$ e tutto il markdown.
{% include ex-end.html %}

# Con soluzione in spoiler
{% include ex.html diff=2 %}
Testo dell'esercizio.
{% include ex-sol.html %}
La soluzione è $x = 2$.
{% include ex-sol-end.html %}

# Due colonne (responsive: una colonna su mobile)
<div class="ex-2col">
{% include ex.html %}Primo esercizio.{% include ex-end.html %}
{% include ex.html %}Secondo esercizio.{% include ex-end.html %}
</div>
```

- Numerazione automatica (CSS counter, azzera ad ogni capitolo)
- `diff=1/2/3` aggiunge ★/★★/★★★ sotto il numero
- Due colonne: avvolgere in `<div class="ex-2col">`

### Più esercizi consecutivi in un solo riquadro

Mai due "Verifica Subito!" (o Prova tu, Isola le altre grandezze…) uno
dopo l'altro: si avvolgono in un unico riquadro, con un solo numero e una
sola fila di pallini che scorre tutte le domande.

```liquid
{% include unisci.html %}
{% include box-ex.html testo="Verifica Subito!" %} ... {% include box-end.html %}
{% include esercizi/esercizio-conduttori.html %}
{% include unisci-end.html %}
```

### Vero/Falso interattivo

```liquid
{% include tf.html q="La velocità è un vettore." ok=true s="Sì, ha direzione e verso." %}
{% include tf.html q="L'energia si misura in Newton." ok=false s="No, si misura in Joule (J)." %}
```

- `q` — testo (HTML ammesso)
- `ok` — `true` o `false`
- `s` — spiegazione opzionale mostrata dopo la risposta
- Risposta giusta → coriandoli; sbagliata → messaggio rosso

### Completa la frase

```liquid
# Menu a tendina
{% include fill.html prima="L'unità SI della forza è il"
   tipo="drop" opts="Newton|Joule|Pascal" ok="Newton"
   dopo="." s="N = kg·m/s²." %}

# Testo libero (accetta varianti separate da virgola)
{% include fill.html prima="La derivata dello spostamento è la"
   ok="velocità,velocita" dopo=" istantanea." %}
```

- `prima`/`dopo` — testo prima/dopo la lacuna
- `tipo` — `"drop"` (tendina) oppure `"text"` (default)
- `opts` — opzioni tendina, separate da `|`
- `ok` — risposta corretta; più varianti separate da `,`
- `s` — spiegazione opzionale
- Risposta giusta → coriandoli; sbagliata → messaggio rosso

### Completa la frase con più caselle

```liquid
{% include fill-multi.html testo="Per scaldare di [1] K un chilo di acqua servono [4186|4.186] J." %}
```

- ogni risposta va fra `[ ]` e diventa una casella da riempire (niente tendina); varianti separate da `|`
- l'unità di misura si scrive fuori dalle parentesi, nel testo
- un solo ✓ controlla tutte le caselle; numeri accettati con virgola o punto
- `s` — spiegazione opzionale mostrata quando è tutto giusto

### Abbinamento a tre colonne

```liquid
{% capture _dati %}[
  {"l":"Lunghezza",         "m":"metro",       "r":"m"},
  {"l":"Massa",             "m":"chilogrammo", "r":"kg"},
  {"l":"Tempo",             "m":"secondo",     "r":"s"}
]{% endcapture %}
{% include match.html id="id-univoco" dati=_dati col1="Grandezza" col2="Unità SI" col3="Simbolo" %}
```

- `dati` — array JSON con `l`/`m`/`r` (left/middle/right); stesso indice = abbinamento corretto
- `col1`/`col2`/`col3` — intestazioni delle tre colonne
- `id` — ID univoco (usare un ID diverso per ogni widget nella stessa pagina)
- Lo studente clicca i pallini per tracciare linee di collegamento
- Bottone **Verifica** → linee verdi/rosse + coriandoli se tutto corretto
- Bottone **Mescola** → nuova disposizione casuale
- Nascosto in stampa PDF

### Classificazione drag-and-drop

```liquid
{% capture _s %}[
  {"t":"Velocità","c":0},{"t":"Forza","c":0},
  {"t":"Lunghezza","c":1},{"t":"Massa","c":1}
]{% endcapture %}
{% include sort.html id="id-univoco" dati=_s col0="Grandezze derivate" col1="Grandezze fondamentali" %}
```

- `dati` — array JSON: `c=0` → colonna sinistra, `c=1` → colonna destra
- `col0`/`col1` — intestazioni delle due colonne
- Lo studente trascina le voci (funziona anche su touch/mobile)
- Verifica: chip verde/rosso + coriandoli se tutto giusto
- Nascosto in stampa PDF

### Tocca il più piccolo e il più grande (tabella di misurazioni)

```liquid
{% include misure-clic.html id="mc-matita" valori="12,3|12,5|12,4" unita="cm" simbolo="\ell" %}
```

- tabella delle misurazioni: lo studente tocca prima il valore più piccolo, poi il più grande (per la semidispersione); gli sbagli sono segnalati e contano per pallini e fuochi

### Scrivi e confronta (definizioni)

```liquid
{% include def-compare.html id="id-univoco"
   testo="Il Sistema Internazionale è..."
   link="#def-si"
   label="Confronta con la definizione nel riquadro" %}
```

- `testo` — incipit della definizione (mostrato sopra il campo)
- `link` — ancora nel testo a cui confrontarsi (es. `#def-si`)
- `label` — testo del link (default: "Confronta con la definizione nel testo")
- In stampa: il campo è visibile come area tratteggiata, il link sparisce

### Frayer Model

```liquid
{% include frayer.html id="id-univoco" termine="Densità" %}
```

- `id` — ID univoco (usare un ID diverso per ogni widget nella stessa pagina)
- `termine` — la parola/concetto al centro dello schema (obbligatorio)
- Quattro quadranti con caselle di testo libere per lo studente: Definizione, Caratteristiche essenziali, Esempi, Non-esempi
- Etichette personalizzabili (opzionali): `def_label`, `car_label`, `ex_label`, `nonex_label`
- Placeholder personalizzabili (opzionali): `def_hint`, `car_hint`, `ex_hint`, `nonex_hint`
- Nascosto in stampa PDF (come `fill-def`)

### Risposta aperta (prevedi / spiega / trova l'errore)

```liquid
{% capture _r %}Risposta possibile, mostrata dopo.{% endcapture %}
{% include risposta-aperta.html id="id-univoco" tipo="prevedi"
   domanda="Prima di guardare l'animazione: cosa succederà?" risposta=_r %}
```

- `tipo` — `"prevedi"` (prima di un'animazione), `"spiega"` (con parole tue), `"errore"` (trova l'errore)
- il pulsante "Confronta con una risposta possibile" si attiva solo dopo che lo studente ha scritto
- la risposta scritta resta salvata nel browser
- dentro un **Verifica Subito!** la risposta possibile non si mostra: c'è il pulsante «Invia al prof», e la risposta arriva nella pagina del docente solo quando lo studente lo preme

### Riflessione libera (nessuna risposta giusta)

```liquid
{% include riflessione.html id="inizio" etichetta="💭 Il punto di partenza"
   domanda="Che cosa sai già di…?" %}
...
{% include riflessione.html id="fine" rileggi="inizio" domanda="E adesso?" %}
```

- casella di testo salvata nel browser, senza "risposta possibile" da confrontare
- `rileggi` — id di una riflessione precedente: il suo testo compare sopra ("All'inizio avevi scritto…")

### Da che parte stai?

```liquid
{% include schierati.html id="sc-tecnologia" frase="La tecnologia basterà a fermare il riscaldamento globale." %}
```

- scala a cinque posizioni (per niente d'accordo … del tutto d'accordo) più un campo "Perché?"; nessuna risposta giusta

### Riquadro di un gruppo di lavoro

```liquid
{% include box-gruppo.html n="1" titolo="La fisica dell'effetto serra" domanda="Domanda guida" %}
Testo in Markdown.
{% include box-end.html %}
```

### Domanda a scelta multipla

```liquid
{% capture _o %}[{"v":"a","t":"Opzione A"},{"v":"b","t":"Opzione B"}]{% endcapture %}
{% include mcq.html id="id-univoco" opts=_o ok="b" s="Spiegazione." %}
```

## Schema riassuntivo (ogni capitolo)

Subito prima di `# Esercizi di riepilogo`:

```liquid
### Schema riassuntivo

{% include mappa.html id="gravitazione" %}
```

- mostra lo schema del prof, in `_data/mappe/<id>.json` (lo genera
  `strumenti/mappe_gen.py`: foglio 1000 × 707, riquadri con `**grassetto**`,
  `$formule$`, frecce, disegnini SVG; `simboli`/`unita` = pulsanti del
  capitolo nell'editor delle formule)
- «Modifica»: editor a tutto schermo (riquadri, frecce, colori, penna,
  formule con MathLive, senza LaTeX); la versione dello studente resta nel browser
- «Scarica PDF» (A4 orizzontale) e «Invia al prof»: arriva nella pagina del
  docente, scheda «Schemi», con l'orario d'invio. Dal pannello 👤 lo studente
  può inviare anche uno schema fatto a mano (PDF o foto) — sezione «Schemi per
  l'interrogazione»
- motore in `assets/js/mappa.js`, aspetto in `assets/css/mappa.css`

## Altri elementi

```
# Completamento studente
{% include fill-def.html id="id-univoco" prompt="Domanda per lo studente" %}

# Esercizio con soluzione nascosta
{% include spoiler.html testo="Mostra la soluzione" %}
Soluzione qui.
{% include spoiler-end.html %}

# Video YouTube (solo l'ID, non l'URL completo)
{% include video.html id="ID_YOUTUBE" didascalia="Descrizione" %}

# Video su siti che non si lasciano incorporare (BBC, ecc.): anteprima cliccabile, QR in stampa
{% include video-link.html url="https://..." img="/corsi/immagini/foo.webp" titolo="..." fonte="BBC Four" durata="3 min" %}

# Compiti
{% include homework.html testo="Titolo" descrizione="..." link="https://..." %}
```

## Formule

Sintassi identica a LaTeX:
- Inline: `$\vec{F} = m\vec{a}$`
- Display: `$$E = mc^2$$`
- Numerata: `\begin{equation}...\end{equation}`
- Tutti i comandi LaTeX standard funzionano: `\frac`, `\vec`, `\mathbf`, `\nabla`, `\partial`, `\int`, ecc.

## Conversione LaTeX → Jekyll

Quando Fulvio incolla del LaTeX grezzo, convertire così:
- `\begin{definition}...\end{definition}` → `{% include box-def.html %}...{% include box-end.html %}`
- `\begin{theorem}...\end{theorem}` → `{% include box-thm.html %}...{% include box-end.html %}`
- `\begin{proof}...\end{proof}` → `{% include box-proof.html %}...{% include box-end.html %}`
- `\begin{example}...\end{example}` → `{% include box-ex.html %}...{% include box-end.html %}`
- `\[...\]` → `$$...$$`
- `\section{Titolo}` → `### Titolo`
- `\subsection{Titolo}` → `#### Titolo`
- `\textbf{...}` → `**...**`
- `\emph{...}` → `*...*`
- `\begin{itemize}...\end{itemize}` → elenco Markdown con `-`
- `\begin{enumerate}...\end{enumerate}` → elenco Markdown con `1.`

## Chat con Gemini (widget interattivo AI)

Chat socratica (modello Llama via Groq). La chiave API **non** sta mai nelle pagine: la chat passa da un intermediario (Cloudflare Worker) il cui indirizzo è `chat_proxy_url` in `_config.yml`. Istruzioni in `strumenti/chat-proxy/LEGGIMI.md`.

```liquid
{% capture _system %}Sei il Prof. Bergadano...{% endcapture %}
{% include gemini-chat.html
   system=_system
   domanda="Testo della domanda (HTML ammesso, es. <em>corsivo</em>)"
   hint="Suggerimento opzionale mostrato sotto la domanda"
%}
```

Parametri:
- `system` — system prompt (via capture, obbligatorio)
- `domanda` — domanda di apertura (HTML ammesso, obbligatorio)
- `hint` — testo di suggerimento (opzionale)
- `apertura` — riga introduttiva prima della domanda (default: "Prima di cominciare, una domanda.")
- `docente` — nome mostrato nelle bolle AI (default: "Prof. Bergadano")
- `id` — ID univoco (default: "gc"), usare se ci sono più widget nella stessa pagina

## Quiz "Verifica Subito!"

Quiz vero/falso interattivo con coriandoli (risposta giusta) e fuochi d'artificio (tutto corretto).

```liquid
{% capture _q %}[
{"t":"Testo della domanda","ok":true,"s":"Spiegazione mostrata dopo la risposta."},
{"t":"Altra domanda","ok":false,"s":"Spiegazione."}
]{% endcapture %}
{% include quiz.html domande=_q label_si="Etichetta campo sì" label_no="Etichetta campo no" %}
```

Parametri:
- `domande` — array JSON delle domande (obbligatorio)
- `label_si` — etichetta del primo campo finale (default: "Un esempio corretto")
- `label_no` — etichetta del secondo campo finale (default: "Un controesempio")
- `id` — ID univoco del widget (default: "qgf"), usare se ci sono più quiz nella stessa pagina

Ogni domanda: `{"t": "testo", "ok": true/false, "s": "spiegazione"}`.
Si usa sempre dentro un box: `{% include box-ex.html testo="Verifica Subito!" %}` ... `{% include box-end.html %}`.

## Simulazioni interattive

Le simulazioni vanno scritte in JavaScript puro (no React, no framework).
Quando Fulvio chiede una simulazione, specificare:
- Cosa mostra visivamente (animazione, grafico, o entrambi)
- Quali parametri controlla lo studente (slider)
- Se serve un grafico affiancato (posizione vs tempo, ecc.)

**Ogni simulazione/animazione va scritta in un file a sé in `_includes/lab-virtuali/`**
(es. `_includes/lab-virtuali/spada-lab.html`), non incollata nel file `.md` del
capitolo: il markup (`<style>`/`<div>`/`<svg>` o `<canvas>`/`<script>`) sta
tutto lì, con un commento `{% comment %}...{% endcomment %}` in cima che
spiega cosa fa. Nel `.md` del capitolo resta solo la riga

```liquid
{% include lab-virtuali/spada-lab.html %}
```

così il file che Fulvio legge e modifica resta pulito. Questa regola vale
solo per le **animazioni/simulazioni autosufficienti** (che non dipendono da
numeri o testo specifici scritti nel corpo del capitolo): un esercizio con
valori (masse, prezzi, ecc.) citati nel testo circostante, o una domanda a
risposta numerica/multipla, resta invece nel `.md`, perché va letto insieme
al problema che pone. Attenzione anche a non spezzare un `<script>` che
gestisce insieme più widget (es. un tool più un esercizio nello stesso
blocco): se non è ovviamente separabile, meglio lasciarlo dov'è piuttosto che
rischiare di romperlo spostando lo script prima che il markup a cui si
riferisce sia stato scritto nella pagina.

## Consegna dei compiti e dubbi

Gli studenti entrano dal pulsante 👤 (o da `/consegna/`) con classe, codice
(es. GIUR, scelto dal docente) e un PIN che scelgono loro; le risposte ai
widget arrivano da sole al server (Cloudflare Worker + D1,
`strumenti/consegne/`), e il docente le vede in `/consegna/docente/`.
I compiti per lezione stanno in `_data/compiti.yml`. Attivo solo se
`consegne_url` in `_config.yml` non è vuoto.

- Nel server non devono mai finire nomi di studenti: solo codici.
- Notifiche al docente: bot Telegram (secret `TELEGRAM_TOKEN`, collegamento
  dalla pagina del docente, scheda Dati) e avvisi del browser con la pagina
  aperta. Istruzioni in `strumenti/consegne/LEGGIMI.md`.
- Tutti gli esercizi della teoria (qualunque nome: Verifica Subito!, Prova
  tu!, Isola le altre grandezze, completamenti, Frayer…) vengono numerati da
  soli (scripts.html: un'unica serie per capitolo, cerchietto accanto
  all'etichetta, ancora `#es-N`); nei compiti si assegnano con
  `esercizi: [3, 5]`. Non scrivere numeri a mano nelle etichette. Esclusi:
  esempi già risolti, simulazioni, esercizi di riepilogo (ex.html).
- Ogni nuovo widget con una risposta giusta/sbagliata deve, quando lo
  studente verifica, salvare con `_lvSave(ns, id, {..., ok: true/false})`
  oppure chiamare `if (window._lvEsito) _lvEsito(ns, id, giusto)`:
  altrimenti nella pagina del docente risulta solo "svolto".

## Pubblicazione

```bash
bundle exec jekyll serve        # anteprima locale su localhost:4000/bergadano-didattica/
git add . && git commit -m "descrizione" && git push   # pubblica su GitHub Pages
```
