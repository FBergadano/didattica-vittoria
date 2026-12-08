/* Controllo automatico dei numeri di una relazione di laboratorio «La densità del sasso»
   (modulo _includes/lab-virtuali/modulo-relazione-lab.html), usato dalla pagina del docente.
   Rifà ogni passaggio con i numeri dello studente (errore portato) e con le regole del capitolo
   (i.s. = metà della sensibilità, I = i.s. + semidispersione, i = I/x̄·100, S = πD²/4, i_S = 2 i_D,
   V = S·h, I_z = I_hi + I_hf, z = h_f − h_i, V_s = S·z, d = m/V_s, relative che si sommano).
   Segna ogni valore come 'r' (sbagliato) o 'o' (sospetto), con una spiegazione.
   ControlloRelazione.analizza(dati) → { chiavi: {"s,r,c": chiave}, iss: {chiave: [livello, messaggio]}, note: [...] } */
(function () {
  var L = { 'mm': 0.1, 'cm': 1, 'dm': 10, 'm': 100 };
  var A = { 'mm²': 0.01, 'cm²': 1, 'dm²': 100, 'm²': 1e4 };
  var V = { 'mm³': 0.001, 'cm³': 1, 'dm³': 1000, 'm³': 1e6, 'ml': 1, 'mℓ': 1, 'l': 1000, 'ℓ': 1000 };
  var M = { 'mg': 0.001, 'g': 1, 'kg': 1000 };
  var D = { 'g/cm³': 1, 'kg/m³': 0.001, 'g/mm³': 1000, 'g/ml': 1, 'kg/dm³': 1 };
  var DIM = { L: L, A: A, V: V, M: M, D: D, '%': { '%': 1 } };
  var BASE = { L: 1, A: 1, V: 1, M: 1, D: 1, '%': 1 }; // unità supposta se manca: cm, cm², cm³, g, g/cm³
  var STRANE = ['mg', 'g/mm³', 'kg/m³', 'm', 'dm', 'm²', 'dm²', 'm³', 'dm³', 'l', 'ℓ', 'ml', 'mℓ', 'g/ml', 'kg/dm³'];

  function etichetta(t) {
    return String(t).trim().replace(/=+$/, '').trim().replace(/\$/g, '').replace(/\\bar\{/g, 'bar{').replace(/\s/g, '');
  }
  // legge i campi: chiave -> [valore, unità], e la chiave di ogni casella "sezione,riga,casella"
  function leggi(dati) {
    var F = {}, chiavi = {};
    (dati.sezioni || []).forEach(function (s, si) {
      (s.righe || []).forEach(function (riga, ri) {
        var pend = [], cur = null, ris = false;
        riga.forEach(function (c, ci) {
          if (c.testo != null || c.stelle != null) return;
          if (c.t != null) {
            var t = String(c.t).trim();
            if (t.charAt(0) === '%') { pend.forEach(function (p) { F[p][1] = '%'; }); pend = []; cur = null; return; }
            var lab = etichetta(t);
            if (/^Risultato/.test(lab)) { cur = null; ris = true; return; }
            if (ris) { var x = lab.replace(/^=+/, ''); lab = { '(': 'RIS_d', '±': 'RIS_I', ')': 'RIS_u', 'd': null }.hasOwnProperty(x) ? { '(': 'RIS_d', '±': 'RIS_I', ')': 'RIS_u', 'd': null }[x] : lab; }
            cur = lab; return;
          }
          var v = String(c.v || '').trim();
          if (cur) {
            if (cur === 'RIS_u') { ['RIS_d', 'RIS_I'].forEach(function (p) { if (F[p]) F[p][1] = v || null; }); }
            else { F[cur] = [v, null]; pend.push(cur); chiavi[si + ',' + ri + ',' + ci] = cur; }
            cur = null;
          } else { pend.forEach(function (p) { F[p][1] = v || null; }); pend = []; }
        });
      });
    });
    return { F: F, chiavi: chiavi };
  }
  function num(s) {
    if (s == null) return null;
    s = String(s).trim();
    if (/^(nulla|zero|nessuna)$/i.test(s)) return 0;
    if (s.indexOf('=') >= 0) s = s.slice(s.lastIndexOf('=') + 1); // conto scritto nella casella: vale il numero dopo l'uguale
    s = s.replace(/\s/g, '').replace(/[Oo]/g, '0').replace(/(mm|cm|g)$/, '').replace(',', '.');
    if (!/^[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?$/.test(s)) return null;
    return parseFloat(s);
  }
  function dec(s) { s = String(s || '').trim().replace('.', ','); return s.indexOf(',') >= 0 ? s.split(',')[1].length : 0; }
  function fmt(x) {
    if (x === 0) return '0';
    var d = Math.min(4, Math.max(0, 2 - Math.floor(Math.log10(Math.abs(x)))));
    var s = x.toFixed(d);
    if (s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, '');
    return s.replace('.', ',');
  }

  function analizza(dati) {
    var letto = leggi(dati), Forig = letto.F, F = Forig, note = [];
    // tutte le lunghezze lasciate in mm ma scritte in cm?
    var Ds = ['D_1', 'D_2', 'D_3'].map(function (k) { return F[k] ? num(F[k][0]) : null; });
    var globale = Ds.every(function (x) { return x != null && x < 15; }) &&
      ['D_1', 'D_2', 'D_3'].every(function (k) { return F[k] && F[k][1] === 'mm'; }) &&
      ['h_{i,1}', 'h_{f,1}'].every(function (k) { var x = F[k] ? num(F[k][0]) : null; return (x == null ? 99 : x) < 30; });
    if (globale) {
      F = {};
      Object.keys(Forig).forEach(function (k) {
        var v = Forig[k][0], u = Forig[k][1];
        F[k] = [v, /^(sens|i\.s)/.test(k) ? u : ({ 'mm': 'cm', 'mm²': 'cm²', 'mm³': 'cm³' }[u] || u)];
      });
      note.push('Ha lasciato «mm» come unità in tutta la relazione, ma i numeri sono chiaramente in centimetri (cm², cm³): i conti li ho controllati leggendo cm.');
    }
    var iss = {}, fix = {};
    function raw(k) { return F[k] || [null, null]; }
    function flag(k, lev, msg) {
      var old = iss[k];
      if (old && old[0] === 'r' && lev === 'o') return;
      if (old && old[1].indexOf(msg) >= 0) return;
      iss[k] = old ? [lev === 'r' ? 'r' : old[0], old[1] + ' ' + msg] : [lev, msg];
    }
    function get(k, dim) {
      if (fix.hasOwnProperty(k)) return fix[k];
      var r = raw(k), x = num(r[0]);
      if (x == null) return null;
      if (dim === '%') return x;
      var tab = DIM[dim];
      return tab.hasOwnProperty(r[1]) ? x * tab[r[1]] : x * BASE[dim];
    }
    function cmp(k, dim, exp, what, o) {
      o = o || {};
      var tol = o.tol == null ? 0.04 : o.tol;
      var r = raw(k), v = r[0], u = r[1], x = num(v);
      if (exp == null || x == null || !isFinite(exp)) return;
      if (v && /[Oo]/.test(v)) flag(k, 'o', 'c\'è la lettera O al posto dello zero.');
      var tab = DIM[dim];
      var f = tab.hasOwnProperty(u) ? tab[u] : BASE[dim];
      var got = x * f;
      var ulp = o.esatto ? 0 : 0.5 * Math.pow(10, -dec(v)) * f * 1.2;
      function ok(g, e) { return Math.abs(g - e) <= Math.max(tol * Math.abs(e), ulp); }
      if (ok(got, exp)) return true;
      if (o.alt != null && ok(got, o.alt)) return true;
      if (!o.esatto && dec(v) > 0 && Math.abs(got - exp) <= Math.pow(10, -dec(v)) * f * 1.01) {
        flag(k, 'o', 'arrotondato male: ' + fmt(exp / f) + ' si arrotonda a ' + (exp / f).toFixed(dec(v)).replace('.', ',') + '.');
        return true;
      }
      if (dim !== '%') {
        for (var uu in tab) {
          if (uu !== u && STRANE.indexOf(uu) < 0 && ok(x * tab[uu], exp)) {
            flag(k, 'r', 'il numero è giusto, ma l\'unità è ' + uu + ', non ' + (u || 'assente') + '.');
            fix[k] = x * tab[uu]; return false;
          }
        }
      }
      flag(k, 'r', what + '; con i suoi numeri dovrebbe venire circa ' + fmt(exp / f) + (dim === '%' ? ' %' : (u ? ' ' + u : '')) + '.');
      return false;
    }

    // --- strumenti
    var sr = get('sensibilitàrighello', 'L'), ir = get('i.s.righello', 'L');
    var sb = get('sensibilitàbilancia', 'M'), ib = get('i.s.bilancia', 'M');
    if (sr != null) {
      if (sr > 1) flag('sensibilitàrighello', 'r', 'non è la sensibilità di un righello (la distanza fra due tacche, di solito 1 mm).');
      else if (Math.abs(sr - 0.1) > 1e-9) flag('sensibilitàrighello', 'o', 'un righello ha di solito la sensibilità di 1 mm.');
    }
    if (sr != null && ir != null && sr <= 1) cmp('i.s.righello', 'L', sr / 2, 'l\'i.s. è metà della sensibilità', { esatto: true, alt: 0.05 });
    if (sb != null && ib != null) cmp('i.s.bilancia', 'M', sb / 2, 'l\'i.s. è metà della sensibilità', { esatto: true });
    if (sb != null && sb > 50) flag('sensibilitàbilancia', 'o', 'sensibilità molto grande per una bilancia.');
    // misure in mm che sono centimetri
    ['D_1', 'D_2', 'D_3', 'h_{i,1}', 'h_{i,2}', 'h_{i,3}', 'h_{f,1}', 'h_{f,2}', 'h_{f,3}'].forEach(function (k) {
      var r = raw(k), x = num(r[0]);
      if (x != null && r[1] === 'mm' && x < 15) { flag(k, 'o', 'è quasi certamente in centimetri, non in millimetri (l\'unità è rimasta mm).'); fix[k] = x; }
    });
    ['m_1', 'm_2', 'm_3'].forEach(function (k) { var x = get(k, 'M'); if (x != null && x < 15) flag(k, 'o', 'sasso molto leggero: pochi grammi.'); });
    // --- misure ripetute
    var gruppi = [
      [['D_1', 'D_2', 'D_3'], 'bar{D}', 's_D', 'I_D', 'i_D', 'L', ir],
      [['h_{i,1}', 'h_{i,2}', 'h_{i,3}'], 'bar{h}_i', 's_{h_i}', 'I_{h_i}', 'i_{h_i}', 'L', ir],
      [['h_{f,1}', 'h_{f,2}', 'h_{f,3}'], 'bar{h}_f', 's_{h_f}', 'I_{h_f}', 'i_{h_f}', 'L', ir],
      [['m_1', 'm_2', 'm_3'], 'bar{m}', 's_m', 'I_m', 'i_m', 'M', ib]];
    gruppi.forEach(function (g) {
      var ks = g[0], kb = g[1], ks_ = g[2], kI = g[3], ki = g[4], dim = g[5], isv = g[6];
      var xs = ks.map(function (k) { return get(k, dim); });
      if (xs.some(function (x) { return x == null; })) return;
      var mean = (xs[0] + xs[1] + xs[2]) / 3, sd = (Math.max.apply(null, xs) - Math.min.apply(null, xs)) / 2;
      cmp(kb, dim, mean, 'la media delle tre misure', { tol: 0.006 });
      cmp(ks_, dim, sd, 'la semidispersione è (massimo − minimo)/2', { tol: 0.001 });
      var bar = get(kb, dim), s_ = get(ks_, dim), I = get(kI, dim);
      var sens = dim === 'L' ? sr : sb;
      if (isv != null && s_ != null) cmp(kI, dim, isv + s_, 'I = i.s. + semidispersione', { tol: 0.001, alt: sens ? sens / 2 + s_ : null });
      if (I != null && bar) cmp(ki, '%', I / bar * 100, 'i = I / media · 100');
      if (bar && sd > 0.1 * bar) ks.forEach(function (k) { flag(k, 'o', 'le tre misure sono molto diverse fra loro.'); });
    });
    // --- plausibilità
    function plaus(k, dim, lo, hi, msg) { var x = get(k, dim); if (x != null && !(x >= lo && x <= hi)) flag(k, 'o', msg); }
    ['D_1', 'D_2', 'D_3'].forEach(function (k) { plaus(k, 'L', 4, 15, 'diametro strano per un bicchiere: controlla le unità.'); });
    ['h_{i,1}', 'h_{i,2}', 'h_{i,3}', 'h_{f,1}', 'h_{f,2}', 'h_{f,3}'].forEach(function (k) { plaus(k, 'L', 1.5, 25, 'altezza d\'acqua strana per un bicchiere: controlla le unità.'); });
    ['m_1', 'm_2', 'm_3'].forEach(function (k) { plaus(k, 'M', 0, 1500, 'massa strana per un sasso che sta in un bicchiere.'); });
    // --- area
    var Dm = get('bar{D}', 'L'), iD = get('i_D', '%');
    if (Dm) cmp('S', 'A', Math.PI * Dm * Dm / 4, 'S = π·D²/4', { tol: 0.02 });
    var S = get('S', 'A'), iS = get('i_S', '%');
    if (iD != null) cmp('i_S', '%', 2 * iD, 'i_S = 2·i_D (S contiene D²)');
    if (S && iS != null) cmp('I_S', 'A', S * iS / 100, 'I_S = S·i_S/100');
    // --- volume iniziale
    var hi = get('bar{h}_i', 'L'), ihi = get('i_{h_i}', '%');
    if (S && hi) cmp('V_i', 'V', S * hi, 'V_i = S·h_i', { tol: 0.03 });
    if (iS != null && ihi != null) cmp('i_{V_i}', '%', iS + ihi, 'i_{V_i} = i_S + i_{h_i}');
    var Vi = get('V_i', 'V'), iVi = get('i_{V_i}', '%');
    if (Vi && iVi != null) cmp('I_{V_i}', 'V', Vi * iVi / 100, 'I_{V_i} = V_i·i_{V_i}/100');
    // --- z e volume del sasso
    var hf = get('bar{h}_f', 'L'), Ihi = get('I_{h_i}', 'L'), Ihf = get('I_{h_f}', 'L');
    if (hf != null && hi != null) {
      cmp('z', 'L', hf - hi, 'z = h_f − h_i', { tol: 0.001 });
      if (hf <= hi) flag('bar{h}_f', 'r', 'l\'acqua con il sasso dovrebbe essere più alta di prima.');
    }
    var z = get('z', 'L');
    if (Ihi != null && Ihf != null) cmp('I_z', 'L', Ihi + Ihf, 'I_z = I_{h_i} + I_{h_f} (in una differenza le I si sommano)', { tol: 0.001 });
    var Iz = get('I_z', 'L');
    if (Iz != null && z) cmp('i_z', '%', Iz / z * 100, 'i_z = I_z / z · 100');
    var iz = get('i_z', '%');
    if (S && z) cmp('V_s', 'V', S * z, 'V_s = S·z', { tol: 0.03 });
    if (iS != null && iz != null) cmp('i_{V_s}', '%', iS + iz, 'i_{V_s} = i_S + i_z');
    var Vs = get('V_s', 'V'), iVs = get('i_{V_s}', '%');
    if (Vs && iVs != null) cmp('I_{V_s}', 'V', Vs * iVs / 100, 'I_{V_s} = V_s·i_{V_s}/100');
    // --- densità
    var m = get('bar{m}', 'M'), im = get('i_m', '%');
    if (m && Vs) cmp('d', 'D', m / Vs, 'd = m / V_s');
    if (im != null && iVs != null) cmp('i_d', '%', im + iVs, 'i_d = i_m + i_{V_s}');
    var d = get('d', 'D'), id_ = get('i_d', '%');
    if (d && id_ != null) cmp('I_d', 'D', d * id_ / 100, 'I_d = d·i_d/100');
    if (d != null) {
      if (d < 1) flag('d', 'o', 'un sasso con densità minore di 1 g/cm³ galleggerebbe.');
      else if (!(d >= 2 && d <= 3.5)) flag('d', 'o', 'densità strana per un sasso (di solito fra 2,2 e 3 g/cm³).');
    }
    // risultato finale coerente con i valori calcolati sopra
    [['RIS_d', 'd'], ['RIS_I', 'I_d']].forEach(function (p) {
      var vr = raw(p[0])[0], xr = num(vr), xv = num(raw(p[1])[0]);
      if (xr == null || xv == null) return;
      if (Math.abs(xr - xv) > Math.max(0.5 * Math.pow(10, -dec(vr)) * 1.01, 1e-9))
        flag(p[0], 'r', 'nel risultato scrive ' + vr + ', ma prima ha ' + p[1] + ' = ' + raw(p[1])[0] + '.');
    });
    var Izz = get('I_z', 'L');
    if (Izz && z && Izz >= z) flag('I_z', 'o', 'l\'incertezza è grande quanto (o più di) z: il sasso ha alzato l\'acqua troppo poco per misurare bene.');
    Object.keys(F).forEach(function (k) {
      var v = F[k][0], u = F[k][1];
      if (u === '%' && (num(v) || 0) > 100) flag(k, 'o', 'incertezza relativa sopra il 100%: la misura non direbbe più nulla.');
      if (v && u == null && /^(D_|h_|m_|bar|s_|I_|S|V|z)/.test(k)) flag(k, 'o', 'manca l\'unità di misura.');
      if (v && k !== 'Data:' && num(v) == null) flag(k, 'r', 'non è un numero: non si capisce che valore intende.');
      else if (v && /=/.test(v) && k !== 'Data:') flag(k, 'o', 'ha scritto il conto nella casella: ho letto il numero dopo l\'uguale.');
      else if (v && /^[a-z]+$/i.test(v.trim())) flag(k, 'o', 'ha scritto il valore a parole: l\'ho letto come 0.');
    });
    return { chiavi: letto.chiavi, iss: iss, note: note };
  }
  window.ControlloRelazione = { analizza: analizza };
})();
