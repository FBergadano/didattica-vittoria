# Genera gli schemi riassuntivi del prof (_data/mappe/*.json), mostrati da _includes/mappa.html.
# Uso: python3 strumenti/mappe_gen.py   (riscrive tutti i file in _data/mappe)
# Foglio di 1000 × 707; testo dei riquadri: **grassetto**, $formula$, \n per andare a capo.
import json, math, os, sys
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_data', 'mappe')  # scrive i file _data/mappe/*.json

def fr(x1, y1, x2, y2, c='#475569', w=1.8, h=6):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - h * math.cos(a) + h * .55 * math.sin(a), y2 - h * math.sin(a) - h * .55 * math.cos(a))
    p2 = (x2 - h * math.cos(a) - h * .55 * math.sin(a), y2 - h * math.sin(a) + h * .55 * math.cos(a))
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - h*.8*math.cos(a):.1f}" y2="{y2 - h*.8*math.sin(a):.1f}" stroke="{c}" stroke-width="{w}"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>')
def svg(vb, body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{body}</svg>'
def txt(x, y, t, size=12, c='#1f2937', it=True, anchor='middle'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-family="serif"{" font-style=\"italic\"" if it else ""}>{t}</text>'
def sfera(cx, cy, r, fill='#cbd5e1', st='#475569', lab=None, size=13):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{st}" stroke-width="1.5"/>'
    if lab: s += txt(cx, cy + size * .35, lab, size)
    return s
def radiali(cx, cy, r1, r2, n, verso_dentro=True, c='#0284c7', off=0):
    s = ''
    for k in range(n):
        a = 2 * math.pi * k / n + off
        xa, ya = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        xb, yb = cx + r2 * math.cos(a), cy + r2 * math.sin(a)
        s += fr(xa, ya, xb, yb, c, 1.4, 5) if verso_dentro else fr(xb, yb, xa, ya, c, 1.4, 5)
    return s

class M:
    def __init__(s, titolo, simboli, unita):
        s.d = {'titolo': titolo, 'simboli': simboli, 'unita': unita, 'nodi': [], 'frecce': [], 'tratti': []}
        s.k = 0
    def box(s, x, y, w, h, testo, colore='bianco', stile=None):
        s.k += 1; i = f'n{s.k}'
        n = {'id': i, 'x': x, 'y': y, 'w': w, 'h': h, 'testo': testo, 'colore': colore}
        if stile: n['stile'] = stile
        s.d['nodi'].append(n); return i
    def dis(s, x, y, w, h, body):
        s.k += 1; i = f'd{s.k}'
        s.d['nodi'].append({'id': i, 'x': x, 'y': y, 'w': w, 'h': h, 'svg': body}); return i
    def fr(s, a, b, testo='', tipo='freccia', colore='grigio'):
        f = {'id': f'f{len(s.d["frecce"])+1}', 'da': a, 'a': b, 'tipo': tipo, 'colore': colore}
        if testo: f['testo'] = testo
        s.d['frecce'].append(f)
    def salva(s, nome):
        with open(os.path.join(OUT, nome + '.json'), 'w') as f: json.dump(s.d, f, ensure_ascii=False, indent=1)

# ═════════ GRAVITAZIONE ═════════
# Tabella 2 × 2: due fasce colorate (righe: vettoriali / scalari) che contengono il proprio nome e
# le proprie caselle, e due cornici tratteggiate (colonne: due masse / una massa) che partono
# dall'intestazione e scendono fino in fondo.
def tabella(mm, y0, hh, righe, cA, cB):
    """righe: lista di (altezza, colore, etichetta). Fasce colorate (righe) che contengono il proprio
    nome e le proprie caselle; cornici tratteggiate (colonne) che partono dall'intestazione.
    Restituisce A, B, CW e la lista delle (y, h) utili per le caselle di ogni riga."""
    A, B, CW = 175, 600, 390
    y = y0 + hh + 14; caselle = []
    for (h, colore, etich) in righe:
        mm.box(6, y, 988, h, '', colore, 'gruppo'); caselle.append((y, h, colore, etich)); y += h + 10
    yfine = y - 10
    mm.box(A - 8, y0, CW + 16, yfine - y0 + 8, '', 'grigio', 'cornice')
    mm.box(B - 8, y0, CW + 16, yfine - y0 + 8, '', 'grigio', 'cornice')
    mm.box(A, y0 + 6, CW, hh, cA, 'grigio', 'testata')
    mm.box(B, y0 + 6, CW, hh, cB, 'grigio', 'testata')
    out = []
    for (yy, h, colore, etich) in caselle:
        mm.box(14, yy + 8, 148, h - 16, etich, colore, 'etichetta'); out.append((yy + 8, h - 16))
    return A, B, CW, out, yfine

g = M('La gravitazione',
      ['G', 'M', 'm', 'r', '\\vec F', '\\vec g', 'U', 'V', 'K', 'E', 'M_\\oplus', '\\vec F_{tot}', '\\vec g_{tot}'],
      ['N', 'J', 'kg', 'm', 's', '\\text{N/kg}', '\\text{J/kg}', '\\text{N}\\cdot\\text{m}^2/\\text{kg}^2'])
g.box(300, 4, 400, 34, 'La gravitazione', 'azzurro', 'titolo')
A, B, CW, rr, yfine = tabella(g, 40, 40, [(178, 'viola', 'Grandezze vettoriali\n(frecce)'), (152, 'arancio', 'Grandezze scalari\n(numeri con segno)')],
  '**Due masse** $M$ e $m$ a distanza $r$', '**Una massa sola** $M$: il campo che genera')
(yv, hv), (ys, hs) = rr
F = g.box(A, yv, CW, hv,
  '**Forza gravitazionale** $\\vec F$\n'
  '$F = G\\,\\dfrac{M\\,m}{r^2}$\n'
  'sempre attrattiva, lungo la retta che unisce le masse; uguale e opposta sulle due masse\n'
  '$[F] = \\text{N}$\n$G = 6{,}67\\times10^{-11}\\ \\text{N}\\cdot\\text{m}^2/\\text{kg}^2$', 'bianco')
g.dis(A + 245, yv + hv - 60, 140, 56, svg('0 0 140 56',
  sfera(26, 30, 17, lab='M') + sfera(116, 30, 9, lab='m', size=11) + fr(45, 30, 70, 30, '#7c3aed') + fr(105, 30, 80, 30, '#7c3aed')
  + txt(58, 20, 'F', 11, '#7c3aed') + txt(93, 20, 'F', 11, '#7c3aed')))
gg = g.box(B, yv, CW, hv,
  '**Campo gravitazionale** $\\vec g$\n'
  '$g = G\\,\\dfrac{M}{r^2}$    $\\vec g = \\dfrac{\\vec F}{m}$\n'
  'punta verso $M$; non dipende dalla massa esploratrice $m$\n'
  '$[g] = \\text{N/kg}$', 'bianco')
g.dis(B + 280, yv + hv - 88, 104, 84, svg('0 0 120 84', sfera(60, 42, 13, lab='M', size=11) + radiali(60, 42, 38, 18, 6, True, '#7c3aed')))
U = g.box(A, ys, CW, hs,
  '**Energia potenziale gravitazionale** $U$\n'
  '$U = -G\\,\\dfrac{M\\,m}{r}$\n'
  'sempre negativa; vale 0 a distanza infinita\n'
  '$[U] = \\text{J}$', 'bianco')
V = g.box(B, ys, CW, hs,
  '**Potenziale gravitazionale** $V$\n'
  '$V = \\dfrac{U}{m} = -G\\,\\dfrac{M}{r}$\n'
  'non dipende da $m$\n'
  '$[V] = \\text{J/kg}$', 'bianco')
g.fr(F, gg, '$\\div\\, m$', 'freccia', 'viola')
g.fr(U, V, '$\\div\\, m$', 'freccia', 'arancio')
Y = ys + hs + 22
HB = 700 - Y
so = g.box(10, Y, 300, HB,
  '**Sovrapposizione degli effetti**\n'
  'con più masse, ognuna agisce come se le altre non ci fossero\n'
  '$\\vec F_{tot} = \\vec F_1 + \\vec F_2 + \\cdots$\n$\\vec g_{tot} = \\vec g_1 + \\vec g_2 + \\cdots$\n'
  'somma **vettoriale** (regola del parallelogramma)\n'
  '$U_{tot} = U_1 + U_2 + \\cdots$\n$V_{tot} = V_1 + V_2 + \\cdots$\n'
  'somma **algebrica** (con i segni)', 'verde')
mo = g.box(320, Y, 260, HB,
  '**Moto in un campo**\n'
  'forza peso: $\\vec F = m\\,\\vec g$\n'
  'accelerazione: $\\vec a = \\vec g$ (non dipende da $m$)', 'giallo')
li = g.box(590, Y, 400, HB,
  '**Linee di campo**\n'
  'in ogni punto tangenti a $\\vec g$\n'
  'più fitte dove il campo è più intenso\n'
  'entrano nella massa', 'azzurro')
g.dis(880, Y + HB - 100, 96, 96, svg('0 0 90 90', sfera(45, 45, 9) + radiali(45, 45, 44, 13, 8, True, '#0284c7')))
g.salva('gravitazione')

def carica(cx, cy, r, segno, size=12):
    f, st = ('#fecdd3', '#be123c') if segno == '+' else ('#bfdbfe', '#1d4ed8')
    return sfera(cx, cy, r, f, st) + f'<text x="{cx}" y="{cy + size*.36:.1f}" font-size="{size}" text-anchor="middle" fill="{st}" font-weight="700">{segno}</text>'

# ═════════ ELETTROSTATICA, PARTE 1 ═════════
SIMB_E = ['Q', 'q', 'q_1', 'q_2', 'e', 'k', 'r', '\\vec F', '\\vec E', 'U', 'V', '\\Delta V', 'n_p', 'n_e', '\\vec F_{tot}', '\\vec E_{tot}']
UNI_E = ['C', 'N', 'J', 'V', 'm', 'kg', '\\text{N/C}', '\\text{J/C}', '\\text{N}\\cdot\\text{m}^2/\\text{C}^2']
e = M("L'elettrostatica (parte 1)", SIMB_E, UNI_E)
e.box(250, 2, 500, 32, "Carica e forza elettrica", 'azzurro', 'titolo')
e.box(10, 38, 300, 150, '**Carica elettrica** $Q$, $[Q] = \\text C$\n'
  'quantizzata: $Q = n\\,e$, con $n = n_p - n_e$\n$e = 1{,}6\\times10^{-19}\\ \\text C$\n'
  'si **conserva**: non si crea e non si distrugge\n'
  'si spostano solo gli elettroni', 'azzurro')
e.box(320, 38, 260, 150, '**Conduttori e isolanti**\n'
  'conduttori: hanno cariche libere di muoversi in tutto il corpo\n'
  'isolanti: le cariche restano legate agli atomi', 'grigio')
e.box(590, 38, 400, 150, '**Elettrizzazione**\n'
  'strofinio: i due corpi si caricano con segni **opposti**\n'
  'contatto (conduttori): segno **uguale** a quello del corpo carico\n'
  'polarizzazione: le cariche si separano, il totale resta zero\n'
  'induzione: polarizzazione + collegamento a terra → segno **opposto**', 'rosa')
F = e.box(10, 200, 480, 235, '**Forza elettrica** (legge di Coulomb)\n'
  '$F = k\\,\\dfrac{\\lvert q_1\\, q_2\\rvert}{r^2}$\n'
  'lungo la retta che unisce le cariche (forza centrale)\n'
  'repulsiva fra cariche dello stesso segno, attrattiva fra segni opposti\n'
  'uguale e opposta sulle due cariche\n'
  '$[F] = \\text N$', 'viola')
e.dis(340, 435 - 64, 135, 58, svg('0 0 135 50', carica(45, 25, 12, '+') + carica(90, 25, 12, '+') + fr(30, 25, 6, 25, '#7c3aed') + fr(105, 25, 129, 25, '#7c3aed')))
K = e.box(500, 200, 490, 235, '**La costante di Coulomb** $k$\n'
  '$[k] = \\text N\\cdot\\text m^2/\\text C^2$\n'
  'nel vuoto $k = 8{,}99\\times10^{9}\\ \\text N\\cdot\\text m^2/\\text C^2$: il suo valore più grande\n'
  'dipende dal materiale: in un materiale è più piccola, perché il materiale si polarizza e **scherma** le cariche\n'
  'più il materiale si polarizza, più $k$ è piccola\n'
  'a parità di cariche e distanza, la forza diventa più piccola tante volte quante diventa più piccola $k$', 'arancio')
e.fr(K, F, '', 'tratteggiata', 'arancio')
e.box(10, 447, 480, 256, '**Sovrapposizione degli effetti**\n'
  'con più cariche, ognuna esercita la propria forza come se le altre non ci fossero\n'
  '$\\vec F_{tot} = \\vec F_1 + \\vec F_2 + \\cdots$\n'
  'somma **vettoriale** (regola del parallelogramma)', 'verde')
e.box(500, 447, 490, 256, '**Forza elettrica e gravità**\n'
  'stessa forma: dipendono da $1/r^2$, sono forze centrali e a distanza\n'
  'la gravità attrae sempre; la forza elettrica può anche respingere\n'
  '$k$ è enormemente più grande di $G$: fra particelle cariche la forza elettrica è enormemente più intensa\n'
  'su larga scala vince la gravità, perché la materia è quasi esattamente neutra', 'giallo')
e.salva('elettrostatica-1')

# ═════════ ELETTROSTATICA, PARTE 2 ═════════
e = M("L'elettrostatica (parte 2)", SIMB_E + ['K', 'm_e', 'm_p', '\\vec a'], UNI_E)
e.box(250, 2, 500, 32, "Campo ed energia elettrica", 'azzurro', 'titolo')
A, B, CW, rr, yfine = tabella(e, 38, 36, [(165, 'viola', 'Grandezze vettoriali\n(frecce)\ncon più cariche: somma **vettoriale**'),
                                          (135, 'arancio', 'Grandezze scalari\n(numeri con segno)\ncon più cariche: somma **algebrica**')],
  '**Due cariche** $Q$ e $q$ a distanza $r$', '**Una carica sola** $Q$: il campo che genera')
(yv, hv), (ys, hs) = rr
F = e.box(A, yv, CW, hv, '**Forza elettrica** (legge di Coulomb)\n'
  '$F = k\\,\\dfrac{\\lvert Q\\, q\\rvert}{r^2}$\n'
  'repulsiva fra cariche dello stesso segno, attrattiva fra segni opposti\n'
  '$[F] = \\text N$', 'bianco')
E = e.box(B, yv, CW, hv, '**Campo elettrico** $\\vec E$\n'
  '$E = k\\,\\dfrac{\\lvert Q\\rvert}{r^2}$    $\\vec E = \\dfrac{\\vec F}{q}$\n'
  'non dipende dalla carica di prova $q$\n'
  'si allontana dalle cariche positive, punta verso le negative\n'
  '$[E] = \\text{N/C}$', 'bianco')
e.dis(B + CW - 84, yv + 4, 80, 80, svg('0 0 82 82', carica(41, 41, 11, '+') + radiali(41, 41, 15, 38, 8, True, '#7c3aed')))
U = e.box(A, ys, CW, hs, '**Energia potenziale elettrica** $U$\n'
  '$U = k\\,\\dfrac{Q\\,q}{r}$ (cariche con il loro segno)\n'
  'negativa se si attraggono, positiva se si respingono; zero a distanza infinita\n$[U] = \\text J$', 'bianco')
V = e.box(B, ys, CW, hs, '**Potenziale elettrico** $V$\n'
  '$V = \\dfrac{U}{q} = k\\,\\dfrac{Q}{r}$ ($Q$ con il suo segno)\n'
  'non dipende dalla carica di prova; $U = q\\,V$\n'
  '$[V] = \\text V = \\text{J/C}$ (volt)', 'bianco')
e.fr(F, E, '$\\div\\, q$', 'freccia', 'viola')
e.fr(U, V, '$\\div\\, q$', 'freccia', 'arancio')
Y = yfine + 16
H1 = 135
li = e.box(10, Y, 320, H1, '**Linee di campo**\n'
  'tangenti a $\\vec E$; escono da +, entrano in −\n'
  'non si incrociano mai; più fitte dove $E$ è più intenso\n'
  '**campo uniforme** fra due lastre con segni opposti: linee parallele ed equidistanti, dalla + alla −', 'azzurro')
eq = e.box(340, Y, 320, H1, '**Superfici equipotenziali**\n'
  'punti con lo stesso $V$; sempre $\\perp$ alle linee di campo\n'
  'per una carica: sfere concentriche\nfra due lastre: piani paralleli alle lastre', 'azzurro')
dv = e.box(670, Y, 320, H1, '**Differenza di potenziale** (tensione)\n'
  '$\\Delta V = V_{arrivo} - V_{partenza}$, in volt\n'
  '$\\Delta U = q\\,\\Delta V$\n'
  'senza differenza di potenziale una carica lasciata libera non si muove', 'viola')
Y2 = Y + H1 + 10
HB = 703 - Y2
fo = e.box(10, Y2, 320, HB, '**Una carica in un campo**\n'
  '$\\vec F = q\\,\\vec E$ (verso opposto a $\\vec E$ se $q<0$)\n'
  '$\\vec a = \\dfrac{q}{m}\\,\\vec E$: dipende dalla particella\n'
  'il peso di elettroni e protoni si trascura', 'giallo')
en = e.box(340, Y2, 320, HB, '**Il moto con l\'energia**\n'
  '$K + U$ resta costante\n'
  'ogni carica va verso $U$ più bassa: le positive verso $V$ più basso, le negative verso $V$ più alto\n'
  'partendo da ferma: $K = \\lvert q\\rvert\\,\\lvert\\Delta V\\rvert$', 'giallo')
mi = e.box(670, Y2, 320, HB, '**Esperimento di Millikan**\n'
  'goccioline d\'olio cariche ferme fra due lastre: $\\lvert q\\rvert\\,E = m\\,g$\n'
  'le cariche misurate sono sempre multipli interi di $e$: la carica è quantizzata', 'rosa')
e.fr(V, dv, '', 'tratteggiata', 'viola')
e.salva('elettrostatica-2')

# ═════════ MISURAZIONE ═════════
m = M('La misura',
      ['\\times10^{n}', '10^{-3}', '10^{3}', '\\ell', '\\mu', '\\text{k}', '\\text{M}', '\\text{G}', '\\text{c}', '\\text{m}', '\\text{n}'],
      ['m', 'kg', 's', 'K', 'A', 'mol', 'cd', '\\text{m}^2', '\\text{m}^3', '\\text{dm}^3', '\\text{cm}^3', '\\ell'])
m.box(300, 6, 400, 36, 'La misura', 'azzurro', 'titolo')
si = m.box(10, 52, 300, 215, '**Sistema Internazionale (SI)**\n7 grandezze fondamentali:\n'
  'lunghezza — metro (m)\nmassa — chilogrammo (kg)\ntempo — secondo (s)\ntemperatura — kelvin (K)\n'
  'corrente elettrica — ampere (A)\nquantità di sostanza — mole (mol)\nintensità luminosa — candela (cd)', 'azzurro')
de = m.box(10, 305, 300, 95, '**Grandezze derivate**\nsi ottengono dalle fondamentali con le formule\n'
  'area: $\\text m^2$, volume: $\\text m^3$\n$1\\ \\ell = 1\\ \\text{dm}^3$', 'verde')
ns = m.box(355, 52, 300, 110, '**Notazione scientifica**\n$a\\times10^{n}$ con $1 \\le a < 10$\n'
  '$n > 0$: numero grande; $n < 0$: numero piccolo\n'
  'sulla calcolatrice: E al posto di $\\times10$', 'viola')
op = m.box(355, 205, 300, 150, '**Operazioni**\n'
  '$(a\\times10^{n})\\cdot(b\\times10^{m}) = a b\\times10^{n+m}$\n'
  '$\\dfrac{a\\times10^{n}}{b\\times10^{m}} = \\dfrac{a}{b}\\times10^{n-m}$\n'
  'somma: prima lo stesso esponente, poi $(a \\pm b)\\times10^{n}$', 'viola')
te = m.box(700, 52, 290, 90, '**Il tempo** (non decimale)\n$1\\ \\text{min} = 60\\ \\text s$\n$1\\ \\text h = 3600\\ \\text s$', 'grigio')
co = m.box(700, 185, 290, 195, '**Convertire fra prefissi**\nconta i salti sulla retta dei prefissi: il numero di salti è l\'esponente\n'
  'salti verso destra: esponente **negativo**\nsalti verso sinistra: esponente **positivo**\n'
  'aree: ogni salto vale il **doppio**\nvolumi: ogni salto vale il **triplo**', 'arancio')
pr = m.box(10, 425, 980, 270, '**Prefissi** e retta dei prefissi\nsono gli stessi per tutte le unità di misura', 'giallo')
P = [('p', 'pico', '10⁻¹²', 40), ('n', 'nano', '10⁻⁹', 125), ('μ', 'micro', '10⁻⁶', 210), ('m', 'milli', '10⁻³', 295),
     ('c', 'centi', '10⁻²', 350), ('d', 'deci', '10⁻¹', 405), ('—', 'unità', '10⁰', 460), ('da', 'deca', '10¹', 515),
     ('h', 'etto', '10²', 570), ('k', 'kilo', '10³', 625), ('M', 'Mega', '10⁶', 710), ('G', 'Giga', '10⁹', 795), ('T', 'Tera', '10¹²', 880)]
corpo = fr(15, 60, 935, 60, '#374151', 2, 9)
for (sim, nome, pot, x) in P:
    grande = sim in ('p', 'n', 'μ', 'm', '—', 'k', 'M', 'G', 'T')
    corpo += f'<line x1="{x}" y1="{48 if grande else 52}" x2="{x}" y2="{72 if grande else 68}" stroke="#7c3aed" stroke-width="{2.5 if grande else 1.6}"/>'
    corpo += txt(x, 36, sim, 20 if grande else 16, '#1f2937', False)
    corpo += txt(x, 92, pot, 14, '#7c3aed', False)
    corpo += txt(x, 112, nome, 12, '#64748b', False)
m.dis(20, 490, 960, 125, svg('0 0 960 125', corpo))
m.fr(si, de); m.fr(ns, op); m.fr(pr, co)
m.salva('misurazione')

# ═════════ GRANDEZZE E VARIAZIONE ═════════
v = M('Grandezze unitarie e variazione',
      ['x', 'y', 'z', '[x]', '\\Delta x', 'x_f', 'x_i', '\\Delta t', '\\Delta s', '\\text{var}_{x,t}', '\\text{var}_{x,s}'],
      ['m', 'kg', 's', 'h', '€', '\\text{km/h}', '\\text{kg/m}^3', '€/\\text{kg}'])
v.box(250, 6, 500, 36, 'Grandezze unitarie e variazione', 'azzurro', 'titolo')
gu = v.box(10, 52, 290, 130, '**Grandezza unitaria**\nrapporto tra due grandezze\n'
  '$\\text{gr. unitaria} = \\dfrac{\\text{grandezza 1}}{\\text{grandezza 2}}$\nsi misura in (unità della grandezza 1)/(unità della grandezza 2)', 'azzurro')
pp = v.box(10, 235, 290, 140, '**Proporzionalità** in $x = \\dfrac{y}{z}$\n'
  '$x$ e $y$ **direttamente** proporzionali: se $y$ cresce, $x$ cresce\n'
  '$x$ e $z$ **inversamente** proporzionali: se $z$ cresce, $x$ cala', 'verde')
uf = v.box(355, 52, 290, 105, '**Dalla formula all\'unità**\n'
  '$x = \\dfrac{y}{z} \;\\Rightarrow\; [x] = \\dfrac{[y]}{[z]}$\n'
  '$x = y\\cdot z \;\\Rightarrow\; [x] = [y]\\times[z]$', 'viola')
fu = v.box(355, 215, 290, 105, '**Dall\'unità alla formula**\n'
  'se $[x] = A/B$, probabilmente $x$ è il rapporto tra una grandezza misurata in $A$ e una misurata in $B$', 'viola')
inv = v.box(700, 52, 290, 250, '**Invertire una formula**\n'
  'si fa la **stessa operazione** su entrambi i membri, finché la grandezza cercata resta da sola\n'
  'mosse: moltiplicare o dividere entrambi i membri per una grandezza\n'
  'scambiare i membri è sempre permesso\n'
  'cerca la strada con meno mosse', 'arancio')
va = v.box(355, 405, 290, 105, '**Variazione**\n$\\Delta x = x_f - x_i$\n'
  '$\\Delta x > 0$: $x$ aumenta; $\\Delta x < 0$: diminuisce', 'giallo')
vt = v.box(10, 560, 290, 110, '**Variazione nel tempo**\n$\\text{var}_{x,t} = \\dfrac{\\Delta x}{\\Delta t}$\n'
  'unità: quella di $x$ divisa per un tempo', 'giallo')
vs = v.box(700, 560, 290, 110, '**Variazione nello spazio**\n$\\text{var}_{x,s} = \\dfrac{\\Delta x}{\\Delta s}$\n'
  'unità: quella di $x$ divisa per una lunghezza', 'giallo')
v.fr(gu, pp); v.fr(uf, fu, '', 'doppia'); v.fr(va, vt); v.fr(va, vs)
v.fr(gu, uf, 'unità', 'tratteggiata')
v.salva('grandezze-variazione')

# ═════════ ENERGIA ═════════
en = M("L'energia",
       ['L', 'F', '\\Delta s', 'P', '\\Delta t', 'K', 'U', 'E', 'm', 'v', 'g', 'h', 'h_i', 'v_f', 'Q', '\\Delta E', '\\Delta K', 'L_{U\\to S}', 'L_{S\\to U}'],
       ['J', 'W', 'N', 'm', 's', 'kg', '\\text{m/s}', '\\text{m/s}^2', '\\text{J/s}'])
en.box(300, 6, 400, 36, "L'energia", 'azzurro', 'titolo')
E0 = en.box(10, 44, 290, 95, '**Energia** — si misura in joule (J)\nnon si crea e non si distrugge: si trasforma', 'azzurro', 'testata')
La = en.box(345, 44, 310, 125, '**Lavoro** $L$\n$L = F\\cdot\\Delta s$ (forza parallela allo spostamento)\n'
  '$L>0$ se concordi, $L<0$ se opposti, $L=0$ se perpendicolari\n$[L] = \\text J = \\text N\\cdot\\text m$', 'viola')
Po = en.box(705, 44, 285, 95, '**Potenza** $P$\n$P = \\dfrac{L}{\\Delta t}$\n$[P] = \\text W = \\text{J/s}$', 'viola')
Ki = en.box(110, 215, 330, 95, '**Energia cinetica** $K$\n$K = \\dfrac12\\, m\\, v^2$\n'
  'teorema: $L_{tot} = \\Delta K$', 'verde')
Up = en.box(560, 215, 330, 95, '**Energia potenziale gravitazionale** $U$\n$U = m\\,g\\,h$\n'
  'quando il corpo sale di $h$ il peso compie $L = -m g h$', 'verde')
Me = en.box(350, 360, 300, 62, '**Energia meccanica**\n$E = K + U$', 'giallo', 'testata')
Is = en.box(40, 470, 400, 105, '**Sistema isolato**\n$E$ costante: $K_i + U_i = K_f + U_f$\n'
  'caduta da $h_i$: $v_f = \\sqrt{2\\,g\\,h_i}$', 'giallo')
NI = en.box(560, 470, 400, 110, '**Sistema non isolato**\nscambia lavoro con l\'Universo: $\\Delta E = L$\n'
  '$L = L_{U\\to S} - L_{S\\to U}$', 'arancio')
Ca = en.box(560, 618, 400, 82, '**Calore** $Q$\nl\'energia meccanica dissipata (attriti) diventa calore\n$[Q] = \\text J$', 'rosa')
en.fr(La, Po, '$\\div\\,\\Delta t$'); en.fr(La, Ki, '$L = \\Delta K$'); en.fr(La, Up)
en.fr(Ki, Me); en.fr(Up, Me)
en.fr(Me, Is, 'nessuno scambio'); en.fr(Me, NI, 'scambio di lavoro'); en.fr(NI, Ca, 'dissipazione')
en.salva('energia')

# ═════════ CALORE ═════════
c = M('Calore e temperatura',
      ['Q', 'T', 'T_i', 'T_f', '\\Delta T', 'c', 'm', '\\alpha', 'L_i', '\\Delta L', 'P', '\\Delta t', 'k', 'A', '\\Delta x', '^\\circ\\text{C}'],
      ['J', 'K', 'W', 'kg', 'm', '\\text{m}^2', '\\text{J/(kg K)}', '\\text{K}^{-1}'])
c.box(300, 6, 400, 36, 'Calore e temperatura', 'azzurro', 'titolo')
Q = c.box(10, 52, 290, 120, '**Calore** $Q$, $[Q] = \\text J$\nenergia che passa da un corpo a un altro\n'
  'va dal corpo più caldo al più freddo, fino all\'**equilibrio termico**', 'rosa')
sQ = c.box(10, 225, 290, 100, '**Segno del calore**\n$Q > 0$: entra nel sistema\n$Q < 0$: esce dal sistema\n$Q = 0$: nessuno scambio', 'rosa')
T = c.box(355, 52, 290, 120, '**Temperatura** $T$, $[T] = \\text K$\n'
  '$T^{\\text K} = T^{^\\circ\\text C} + 273{,}15$\nmisura l\'**agitazione termica** delle particelle', 'arancio')
Di = c.box(355, 225, 290, 85, '**Dilatazione termica**\n$\\Delta L = \\alpha\\,L_i\\,\\Delta T$\n$[\\alpha] = 1/\\text K$', 'arancio')
Cm = c.box(700, 52, 290, 160, '**Calorimetria**\n$Q = c\\,m\\,\\Delta T$\n'
  '$c$ = calore specifico: il calore che serve per scaldare di 1 K un kg di materiale\n$[c] = \\text J/(\\text{kg}\\cdot\\text K)$', 'viola')
Pt = c.box(355, 385, 290, 75, '**Potenza termica**\n$P = \\dfrac{Q}{\\Delta t}$, $[P] = \\text W$', 'viola')
Co = c.box(10, 540, 290, 110, '**Conduzione** (nei solidi)\nlegge di Fourier:\n$P = k\\,A\\,\\dfrac{\\Delta T}{\\Delta x}$', 'azzurro')
Cv = c.box(355, 540, 290, 110, '**Convezione** (liquidi e gas)\nspostamento di materia dovuto a una differenza di temperatura', 'azzurro')
Ir = c.box(700, 540, 290, 110, '**Irraggiamento**\nemissione di radiazione elettromagnetica: funziona anche nel vuoto', 'azzurro')
c.fr(Q, sQ); c.fr(T, Di, '$\\Delta T$'); c.fr(T, Cm, '$\\Delta T$')
c.fr(Pt, Co); c.fr(Pt, Cv); c.fr(Pt, Ir); c.fr(sQ, Pt, 'come si trasmette', 'tratteggiata')
c.salva('calore')
print('ok')

# ═════════ LA FUNZIONE ESPONENZIALE ═════════
def grafico_esp(base, w=150, h=96, col='#c2410c'):
    """Piccolo grafico di y = base^x, con gli assi e l'asintoto y = 0 tratteggiato."""
    x0, y0, ux, uy = w / 2, h - 12, w / 7, (h - 18) / 5
    d, primo = '', True
    for i in range(141):
        x = -3.5 + 7 * i / 140; y = base ** x
        if y > 5.3: primo = True; continue
        d += ('M' if primo else 'L') + f'{x0 + x * ux:.1f},{y0 - y * uy:.1f}'; primo = False
    return svg(f'0 0 {w} {h}',
        f'<line x1="4" y1="{y0}" x2="{w - 4}" y2="{y0}" stroke="#7c3aed" stroke-width="2" stroke-dasharray="5 4"/>'
        + fr(4, y0, w - 2, y0, '#334155', 1.2, 5) + fr(x0, h - 2, x0, 3, '#334155', 1.2, 5)
        + f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.4"/>'
        + f'<circle cx="{x0}" cy="{y0 - uy:.1f}" r="3" fill="#0e7490"/>')
def grafico_tr(fun, etich, ymin=-1.5, ymax=5, w=150, h=100):
    """Piccolo grafico: y = 2^x tratteggiato in grigio, la funzione trasformata in arancione, e un'etichetta."""
    x0, ux = w / 2, w / 7
    uy = (h - 22) / (ymax - ymin); y0 = 4 + ymax * uy
    def path(g, col, dash=''):
        d, primo = '', True
        for i in range(141):
            x = -3.5 + 7 * i / 140; y = g(x)
            if y > ymax + .2 or y < ymin - .2: primo = True; continue
            d += ('M' if primo else 'L') + f'{x0 + x * ux:.1f},{y0 - y * uy:.1f}'; primo = False
        return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.2"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
    return svg(f'0 0 {w} {h}',
        fr(4, y0, w - 2, y0, '#334155', 1.2, 5) + fr(x0, h - 16, x0, 2, '#334155', 1.2, 5)
        + path(lambda x: 2 ** x, '#94a3b8', '4 3') + path(fun, '#c2410c')
        + f'<text x="{w / 2}" y="{h - 3}" font-size="12" text-anchor="middle" fill="#9d174d" font-style="italic">{etich}</text>')
ep = M('La funzione esponenziale',
       ['a', 'x', 'y', 'f(x)', 'a^x', 'a^{-x}', 'a^0', '\\sqrt[n]{a}', '\\mathbb R', 'k', 'h', '-f(x)', 'f(-x)', '\\lvert f(x)\\rvert'],
       [])
ep.box(300, 2, 400, 32, 'La funzione esponenziale', 'azzurro', 'titolo')
De = ep.box(10, 40, 320, 168, '**Funzione esponenziale**\n$f(x) = a^x$, con $a > 0$ e $a \\neq 1$\n'
  '$a$: la base, il numero per cui si moltiplica a ogni passo\n$x$: il numero di passi\ndominio: $\\mathbb R$', 'azzurro')
Es = ep.box(340, 40, 320, 168, '**Passi zero, indietro, frazionari**\n$a^0 = 1$\n$a^{-n} = \\dfrac{1}{a^n}$: un passo indietro divide per $a$\n'
  '$a^{\\frac{m}{n}} = \\sqrt[n]{a^m}$: una frazione di passo è una radice', 'giallo')
Pr = ep.box(670, 40, 320, 168, '**Proprietà delle potenze**\n$a^m \\cdot a^n = a^{m+n}$\n$a^m : a^n = a^{m-n}$\n'
  '$\\left(a^m\\right)^n = a^{m\\cdot n}$\n$a^n \\cdot b^n = (a\\cdot b)^n$', 'verde')
G1 = ep.box(10, 222, 470, 232, '**Base maggiore di 1**: $a > 1$\npassa per $(0;1)$\nsta tutto sopra l\'asse $x$\n'
  '**crescente**, sempre più ripida verso destra\nasintoto $y = 0$ a sinistra', 'arancio')
ep.dis(320, 350, 150, 96, grafico_esp(2))
G2 = ep.box(520, 222, 470, 232, '**Base fra 0 e 1**: $0 < a < 1$\npassa per $(0;1)$\nsta tutto sopra l\'asse $x$\n'
  '**decrescente**\nasintoto $y = 0$ a destra\nè il simmetrico, rispetto all\'asse $y$, del grafico con la base capovolta', 'viola')
ep.dis(830, 350, 150, 96, grafico_esp(.5, col='#2563eb'))
ep.fr(G1, G2, 'simmetria rispetto all\'asse $y$', 'freccia', 'grigio')
T1 = ep.box(10, 468, 470, 235, '**Traslazioni** del grafico di $y = f(x)$\n'
  '$y = f(x) + k$: sale di $k$ (scende se $k < 0$); l\'asintoto diventa $y = k$\n'
  '$y = f(x - h)$: si sposta di $h$ verso **destra** (verso sinistra se $h < 0$)', 'rosa')
T2 = ep.box(520, 468, 470, 235, '**Riflessioni** e valore assoluto\n'
  '$y = -f(x)$: si ribalta rispetto all\'asse $x$\n$y = f(-x)$: si ribalta rispetto all\'asse $y$\n'
  '$y = \\lvert f(x) \\rvert$: la parte sotto l\'asse $x$ si ribalta sopra', 'rosa')
ep.dis(60, 590, 150, 100, grafico_tr(lambda x: 2 ** x + 1, 'f(x) + 1'))
ep.dis(270, 590, 150, 100, grafico_tr(lambda x: 2 ** (x - 2), 'f(x − 2)'))
ep.dis(570, 590, 150, 100, grafico_tr(lambda x: -(2 ** x), '−f(x)', ymin=-4, ymax=4))
ep.dis(780, 590, 150, 100, grafico_tr(lambda x: 2 ** (-x), 'f(−x)'))
ep.salva('esponenziale')
print('ok')
