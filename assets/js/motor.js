/* Motor de regras do Gerador de Pacientes.
   Junta os fatos publicados por cada bloco do caso, calcula fatos derivados (TFG, depuração de
   creatinina, idade fértil, fragilidade, metas, risco cardiovascular) e avalia os contratos dos
   medicamentos, as interações e as regras por condição clínica de window.GP_CON.
   Licença GPL-3.0. Lab Coral · UFPE. */
(function () {
  'use strict';
  var K = window.GP_CON;
  if (!K) return;
  var BLOCOS = ['perfil', 'situacao', 'queixa', 'experiencia', 'outros'];

  function arr(v) { return v == null ? [] : (Array.isArray(v) ? v : [v]); }
  function fmt(v) {
    if (typeof v !== 'number') return v == null ? '' : String(v);
    var r = Math.abs(v) >= 100 ? Math.round(v) : Math.abs(v) < 1 ? Math.round(v * 1000) / 1000 : Math.round(v * 10) / 10;
    return String(r).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  }
  function props(m) {
    var p = {}; p[m.k] = 1;
    (K.formulario[m.k].classes || []).forEach(function (c) { p[c] = 1; (K.classes[c] || []).forEach(function (x) { p[x] = 1; }); });
    return p;
  }

  /* ---------- 1. Fatos ---------- */
  function ckdEpi(cr, idade, sexo) {
    var f = sexo === 'F', k = f ? 0.7 : 0.9, a = f ? -0.241 : -0.302;
    return 142 * Math.pow(Math.min(cr / k, 1), a) * Math.pow(Math.max(cr / k, 1), -1.2) * Math.pow(0.9938, idade) * (f ? 1.012 : 1);
  }
  function fatos(c) {
    var B = {}; BLOCOS.forEach(function (b) { B[b] = K.blocos[b][c[b]] || {}; });
    var P = B.perfil, S = B.situacao;
    var F = { idade: P.idade, sexo: P.sexo, peso: P.peso, altura: P.altura, cond: {}, labs: {}, sint: {}, alergia: {}, fatos: {}, meds: [], origem: {} };
    function marca(campo, chave, bloco) { F.origem[campo + ':' + chave] = F.origem[campo + ':' + chave] || bloco; }
    ['fumante', 'alcool', 'gestante', 'visao', 'motora', 'acamado', 'quedas', 'disfagia', 'contracepcao'].forEach(function (k) { if (P[k] != null) { F.fatos[k] = P[k]; marca('fato', k, 'Perfil'); } });
    arr(P.cond).forEach(function (x) { F.cond[x] = 1; marca('cond', x, 'Perfil'); });
    arr(S.cond).forEach(function (x) { F.cond[x] = 1; marca('cond', x, 'Situação'); });
    Object.keys(S.labs || {}).forEach(function (k) { F.labs[k] = S.labs[k]; marca('lab', k, 'Situação'); });
    Object.keys(S.fatos || {}).forEach(function (k) { F.fatos[k] = S.fatos[k]; marca('fato', k, 'Situação'); });
    arr(S.sint).forEach(function (x) { F.sint[x] = 1; marca('sint', x, 'Situação'); });
    (S.meds || []).forEach(function (m) { F.meds.push(Object.assign({ bloco: 'Situação' }, m)); });
    arr(B.queixa.sint).forEach(function (x) { F.sint[x] = 1; marca('sint', x, 'Queixa'); });
    [['experiencia', 'Experiência'], ['outros', 'Outras informações'], ['perfil', 'Perfil']].forEach(function (par) {
      var X = B[par[0]], nome = par[1];
      Object.keys(X).forEach(function (k) {
        var v = X[k];
        if (par[0] === 'perfil' && k !== 'meds' && k !== 'automed') return;
        if (k === 'labs') Object.keys(v).forEach(function (l) { F.labs[l] = v[l]; F.origem['lab:' + l] = nome; });
        else if (k === 'alergia') arr(v).forEach(function (a) { F.alergia[a] = 1; marca('alergia', a, nome); });
        else if (k === 'cond') arr(v).forEach(function (x) { F.cond[x] = 1; marca('cond', x, nome); });
        else if (k === 'sint') arr(v).forEach(function (x) { F.sint[x] = 1; marca('sint', x, nome); });
        else if (k === 'meds') arr(v).forEach(function (mk) { if (!F.meds.some(function (m) { return m.k === mk; })) F.meds.push({ k: mk, dose: null, dose_dia: null, ativo: true, auto: arr(X.automed).indexOf(mk) >= 0, xr: !!K.formulario[mk].xr, bloco: nome }); });
        else if (k !== 'automed') { F.fatos[k] = v; marca('fato', k, nome); }
      });
    });
    if (F.fatos.gestante) F.gestante = true;
    if (F.fatos.fumante) F.fumante = true;
    F.alcool = F.fatos.alcool || null;
    F.contracepcao = F.fatos.contracepcao === undefined ? null : F.fatos.contracepcao;
    F.fertil = F.sexo === 'F' && F.idade >= 15 && F.idade <= 49 && !F.gestante;
    F.fragil = !!(F.fatos.acamado || F.fatos.quedas || F.cond.demencia || (F.idade >= 80 && F.fatos.motora));
    if (F.fatos.quedas) F.sint.queda = F.sint.queda || 0;
    // função renal
    if (F.labs.tfg != null) { F.tfg = F.labs.tfg; F.tfgOrigem = 'laboratório'; }
    else if (F.fatos.dialise) { F.tfg = 10; F.tfgOrigem = 'hemodiálise'; }
    else if (F.labs.creat != null && F.idade) { F.tfg = ckdEpi(F.labs.creat, F.idade, F.sexo); F.tfgOrigem = 'CKD-EPI 2021'; }
    if (F.labs.creat != null && F.idade && F.peso) F.clcr = (140 - F.idade) * F.peso / (72 * F.labs.creat) * (F.sexo === 'F' ? 0.85 : 1);
    if (F.tfg != null) { F.labs.tfg = F.tfg; F.origem['lab:tfg'] = F.origem['lab:tfg'] || F.origem['lab:creat']; }
    if (F.tfg != null && F.tfg < 60 && !F.cond.drc && (F.labs.creat != null)) F.drcProvavel = true;
    if (F.peso && F.altura) F.imc = F.peso / (F.altura * F.altura);
    F.meds.forEach(function (m) { m.p = props(m); m.nome = K.formulario[m.k].nome; });
    metas(F);
    return F;
  }

  /* ---------- 2. Metas e escores ---------- */
  function usa(F, cls, excl) { return F.meds.some(function (m) { return m.ativo && (!excl || excl.indexOf(m) < 0) && arr(cls).some(function (x) { return m.p[x]; }); }); }
  function metas(F) {
    var L = F.labs, C = F.cond;
    var pa = (F.fragil || F.idade >= 80) ? [140, 90] : [130, 80];
    F.meta_pa = 'abaixo de ' + pa.join('/') + ' mmHg' + (pa[0] === 140 ? ', individualizada por fragilidade ou idade' : '');
    F.pa_fora = L.pas != null && (L.pas >= pa[0] || L.pad >= pa[1]);
    var mh = 7, mt = 'abaixo de 7%';
    if (F.fragil) { mh = 8; mt = 'abaixo de 8% na pessoa idosa frágil'; }
    else if (F.tfg != null && F.tfg < 45) { mh = 8; mt = 'até 7,9% com TFG abaixo de 45'; }
    else if (F.idade >= 65) { mh = 7.5; mt = 'abaixo de 7,5% na pessoa idosa robusta'; }
    F.meta_hba1c_v = mh; F.meta_hba1c = mt;
    F.hba1c_fora = L.hba1c != null && L.hba1c >= mh;
    F.supertrat = L.hba1c != null && usa(F, 'hipoglic') && ((mh >= 7.5 && L.hba1c < 7) || L.hba1c < 6);
    var ascvd = C.dac || C.avc || C.dap, dm = C.dm2 || C.dm1;
    var altos = [F.idade >= 65, dm, C.has, F.tfg != null && F.tfg < 60, F.fumante, L.ldl >= 190].filter(Boolean).length;
    var r;
    if (ascvd) r = altos >= 2 ? 'extremo' : 'muito alto';
    else if (dm && ((F.tfg != null && F.tfg < 60) || L.rac >= 30 || L.ldl >= 190 || C.drc)) r = 'muito alto';
    else if ((dm && ((F.sexo === 'M' && F.idade >= 50) || (F.sexo === 'F' && F.idade >= 56) || C.has || F.fumante)) || C.drc || L.ldl >= 190) r = 'alto';
    else if (dm || C.has || F.fumante || F.idade >= 55) r = 'intermediário';
    else r = 'baixo';
    var ml = { 'baixo': 115, 'intermediário': 100, 'alto': 70, 'muito alto': 50, 'extremo': 40 }[r];
    F.risco_cv = r; F.meta_ldl_v = ml; F.meta_ldl = 'abaixo de ' + ml + ' mg/dL';
    F.ldl_fora = L.ldl != null && L.ldl >= ml;
    F.cardiorrenal = !!(ascvd || C.ic || C.drc || (F.tfg != null && F.tfg < 60) || L.rac >= 30);
    F.chads = (C.ic ? 1 : 0) + (C.has ? 1 : 0) + (F.idade >= 75 ? 2 : (F.idade >= 65 ? 1 : 0)) + (dm ? 1 : 0) + (C.avc ? 2 : 0) + ((C.dac || C.dap) ? 1 : 0);
    var ativos = F.meds.filter(function (m) { return m.ativo; });
    F.acb = ativos.reduce(function (n, m) { return n + (K.formulario[m.k].acb || 0); }, 0);
    F.sedativos = ativos.filter(function (m) { return m.p.sedativo; }).length;
    var qt = ativos.filter(function (m) { return m.p.qt || (m.k === 'citalopram' && m.dose_dia > 20); });
    F.qt = qt.length; F.lista_qt = qt.map(function (m) { return m.nome; }).join(', ');
  }

  /* ---------- 3. Avaliador de condições ---------- */
  function avalia(q, F, med, excl) {
    if (!q) return true;
    excl = excl || (med ? [med] : []);
    return Object.keys(q).every(function (k) {
      var v = q[k], L = F.labs;
      switch (k) {
        case 'tfg<': return F.tfg != null && F.tfg < v;
        case 'tfg>=': return F.tfg != null && F.tfg >= v;
        case 'tfg?': return (F.tfg != null) === v;
        case 'clcr<': return F.clcr != null && F.clcr < v;
        case 'clcr>=': return F.clcr != null && F.clcr >= v;
        case 'idade>=': return F.idade >= v;
        case 'idade<': return F.idade < v;
        case 'peso>=': return F.peso != null && F.peso >= v;
        case 'peso<': return F.peso != null && F.peso < v;
        case 'sexo': return F.sexo === v;
        case 'fertil': return F.fertil === v;
        case 'gestante': return !!F.gestante === v;
        case 'fumante': return !!F.fumante === v;
        case 'fragil': return F.fragil === v;
        case 'contracepcao': return v === false ? F.contracepcao !== true : F.contracepcao === v;
        case 'alcool': return v === 'qualquer' ? !!F.alcool : F.alcool === v;
        case 'cond': return arr(v).some(function (x) { return F.cond[x]; });
        case 'sem_cond': return !arr(v).some(function (x) { return F.cond[x]; });
        case 'sint': return arr(v).some(function (x) { return x in F.sint; });
        case 'lab>': return L[v[0]] != null && L[v[0]] > v[1];
        case 'lab<': return L[v[0]] != null && L[v[0]] < v[1];
        case 'sem_lab': return L[v] == null;
        case 'dose>': return med && med.dose_dia != null && med.dose_dia > v;
        case 'dose<': return med && med.dose_dia != null && med.dose_dia < v;
        case 'dose_a>': return med && med.dose_dia != null && med.dose_dia > v;
        case 'classe': return usa(F, v, excl);
        case 'sem_classe': return !F.meds.some(function (m) { return excl.indexOf(m) < 0 && arr(v).some(function (x) { return m.p[x]; }); });
        case 'droga': return F.meds.some(function (m) { return m.ativo && excl.indexOf(m) < 0 && arr(v).indexOf(m.k) >= 0; });
        case 'sem_droga': return !F.meds.some(function (m) { return arr(v).indexOf(m.k) >= 0; });
        case 'alergia': return !!F.alergia[v];
        case 'fato': return !!(F.fatos[v] || (v === 'quedas' && 'queda' in F.sint));
        case 'sem_fato': return !F.fatos[v];
        case 'ativo': return med ? med.ativo === v : true;
        case 'sn': return med ? !!med.sn === v : false;
        case 'xr': return med ? !!med.xr === v : false;
        case 'any': return v.some(function (x) { return avalia(x, F, med, excl); });
        case 'all': return v.every(function (x) { return avalia(x, F, med, excl); });
        case 'not': return !avalia(v, F, med, excl);
        case 'pa_fora': return F.pa_fora === v;
        case 'hba1c_fora': return F.hba1c_fora === v;
        case 'ldl_fora': return F.ldl_fora === v;
        case 'supertrat': return F.supertrat === v;
        case 'cardiorrenal': return F.cardiorrenal === v;
        case 'acb>=': return F.acb >= v;
        case 'sedativos>=': return F.sedativos >= v;
        case 'qt>=': return F.qt >= v;
        default: return false;
      }
    });
  }

  /* ---------- 4. Textos e rastreabilidade ---------- */
  function texto(t, F, med, a, b) {
    return t.replace(/\{(\w+)\}/g, function (_, k) {
      if (k === 'med') return med ? med.nome : '';
      if (k === 'a') return a ? a.nome : ''; if (k === 'b') return b ? b.nome : '';
      if (k === 'dose') return med ? fmt(med.dose_dia) : '';
      if (k === 'tfg') return F.tfg != null ? String(Math.round(F.tfg)) : 'não estimada';
      if (F.labs[k] != null) return fmt(F.labs[k]);
      if (F[k] != null) return fmt(F[k]);
      return '';
    });
  }
  var NOMES_FATO = { idade: 'idade', sexo: 'sexo', peso: 'peso', gestante: 'gestação', fertil: 'idade fértil', fragil: 'fragilidade', alcool: 'consumo de álcool', fumante: 'tabagismo', contracepcao: 'contracepção' };
  function rastro(q, F, med) {
    var s = {};
    function add(b, x) { if (b) (s[b] = s[b] || {})[x] = 1; }
    (function vai(q) {
      Object.keys(q || {}).forEach(function (k) {
        var v = q[k];
        if (k === 'any') { v.filter(function (x) { return avalia(x, F, med); }).forEach(vai); return; }
        if (k === 'all') { v.forEach(vai); return; }
        if (k === 'pa_fora') { add(F.origem['lab:pas'], 'PA'); if (F.fragil || F.idade >= 80) add('Perfil', 'meta individual'); return; }
        if (k === 'hba1c_fora' || k === 'supertrat') { add(F.origem['lab:hba1c'], 'HbA1c'); if (F.meta_hba1c_v !== 7) add('Perfil', 'meta individual'); return; }
        if (k === 'ldl_fora') { add(F.origem['lab:ldl'], 'LDL'); add('Perfil', 'risco cardiovascular'); return; }
        if (k === 'cardiorrenal') { ['dac', 'avc', 'dap', 'ic', 'drc'].forEach(function (x) { if (F.cond[x]) add(F.origem['cond:' + x], 'condição'); }); if (F.tfg < 60) add(F.origem['lab:creat'] || F.origem['lab:tfg'], 'função renal'); return; }
        if (k === 'acb>=' || k === 'sedativos>=' || k === 'qt>=') { F.meds.forEach(function (m) { if (m.ativo && ((k === 'acb>=' && K.formulario[m.k].acb) || (k === 'sedativos>=' && m.p.sedativo) || (k === 'qt>=' && m.p.qt))) add(m.bloco, m.nome); }); return; }
        if (/^tfg|^clcr/.test(k)) { add(F.origem['lab:tfg'] || F.origem['lab:creat'], F.tfgOrigem === 'laboratório' ? 'TFG do laboratório' : (F.tfgOrigem === 'hemodiálise' ? 'hemodiálise' : 'creatinina')); if (F.tfgOrigem === 'CKD-EPI 2021') add('Perfil', 'idade e sexo'); if (/^clcr/.test(k)) add('Perfil', 'peso'); }
        else if (/^idade|^peso/.test(k) || k === 'sexo') add('Perfil', NOMES_FATO[k.replace(/[<>=]+/, '')] || k);
        else if (k === 'fertil' || k === 'gestante' || k === 'fumante' || k === 'alcool') add('Perfil', NOMES_FATO[k]);
        else if (k === 'contracepcao') add(F.origem['fato:contracepcao'] || 'Perfil', 'contracepção');
        else if (k === 'fragil') add(F.fatos.quedas ? F.origem['fato:quedas'] : 'Perfil', 'fragilidade');
        else if (k === 'cond') arr(v).forEach(function (x) { if (F.cond[x]) add(F.origem['cond:' + x], 'condição'); });
        else if (k === 'sint') arr(v).forEach(function (x) { if (x in F.sint) add(F.origem['sint:' + x], 'sintoma'); });
        else if (k === 'lab>' || k === 'lab<') add(F.origem['lab:' + v[0]], 'exame');
        else if (k === 'alergia') add(F.origem['alergia:' + v], 'alergia');
        else if (k === 'fato') add(F.origem['fato:' + v] || (v === 'quedas' ? F.origem['sint:queda'] : null), v.replace(/_/g, ' '));
        else if (k === 'classe' || k === 'droga') F.meds.forEach(function (m) { if (m !== med && m.ativo && (arr(v).indexOf(m.k) >= 0 || arr(v).some(function (x) { return m.p[x]; }))) add(m.bloco, m.nome); });
      });
    })(q);
    if (med) add(med.bloco, med.nome);
    return Object.keys(s).map(function (b) { return b + ' (' + Object.keys(s[b]).join(', ') + ')'; });
  }

  /* ---------- 5. Problemas ---------- */
  function problemas(c) {
    var F = fatos(c), L = [];
    function add(cod, alvo, t, ess, ref, por) {
      L.push({ c: cod, alvo: alvo, e: t + (ref ? ' Fonte: ' + K.refs[ref] + '.' : ''), ess: !!ess, origem: 'Cruzamento entre blocos', por: por });
    }
    F.meds.forEach(function (m) {
      (K.formulario[m.k].regras || []).forEach(function (r) {
        if (!m.ativo && (r.c === 'sp13' || r.c === 'sp14' || /^re/.test(r.c) || /^mo/.test(r.c) || /^ad/.test(r.c))) return;
        if (avalia(r.q, F, m)) add(r.c, m.nome, texto(r.t, F, m), r.e, r.r, rastro(r.q, F, m));
      });
      if (m.auto && m.ativo) add('ad13', m.nome, 'Uso de ' + m.nome + ' por conta própria (automedicação).', false, null, [m.bloco + ' (automedicação)']);
    });
    var ativos = F.meds.filter(function (m) { return m.ativo; });
    function casa(x, m) { return m.k === x || !!m.p[x]; }
    K.interacoes.forEach(function (r) {
      if (r.c === 'sp12' && F.fatos.conciliacao) return;
      for (var i = 0; i < ativos.length; i++) for (var j = 0; j < ativos.length; j++) {
        if (i === j) continue;
        var A = ativos[i], Bm = ativos[j];
        if (r.a === r.b && i > j) continue;
        if (A.k === Bm.k) continue;
        if (!casa(r.a, A) || !casa(r.b, Bm)) continue;
        if (r.tambem && !avalia(r.tambem, F, A, [A, Bm])) continue;
        add(r.c, A.nome + ' + ' + Bm.nome, texto(r.t, F, null, A, Bm), r.e, r.r, [A.bloco + ' (' + A.nome + ')', Bm.bloco + ' (' + Bm.nome + ')'].filter(function (x, k, a) { return a.indexOf(x) === k; }));
      }
    });
    K.condicoes.forEach(function (r) { if (avalia(r.q, F, null)) add(r.c, r.alvo, texto(r.t, F), r.e, r.r, rastro(r.q, F, null)); });
    // a mesma regra pode chegar por caminhos diferentes: fica a de maior peso
    var vistos = {}, out = [];
    L.forEach(function (a) {
      var ch = a.c + '|' + a.alvo.toLowerCase();
      if (vistos[ch] != null) { if (a.ess && !out[vistos[ch]].ess) out[vistos[ch]] = a; return; }
      vistos[ch] = out.length; out.push(a);
    });
    // não se ajusta a dose de um medicamento que é contraindicado para este paciente
    var contra = {}; out.forEach(function (a) { if (a.c === 'sp9' && a.ess) contra[a.alvo.toLowerCase()] = 1; });
    out = out.filter(function (a) { return !((a.c === 'sp4' || a.c === 'sp5') && contra[a.alvo.toLowerCase()]); });
    // a interação "tripla ameaça" já contém a dupla
    return out.filter(function (a) { return !(a.c === 'sp13' && !a.ess && out.some(function (b) { return b !== a && b.c === a.c && b.ess && b.alvo === a.alvo; })); });
  }

  /* Um trecho de situação ou de outras informações combina com o perfil i? */
  function combina(D, i, b, j) {
      var P = D.perfil[i], po = K.blocos.perfil[i] || {}, ok = true, bl = K.blocos[b][j] || {}, r = (K.requer[b] || {})[j] || {};
      /* obesidade só com IMC conhecido e de 30 kg/m² ou mais */
      if (arr(bl.cond).indexOf('obesidade') >= 0 && !(po.peso && po.altura && po.peso / (po.altura * po.altura) >= 30)) ok = false;
      if (r.sexo && P.sexo !== r.sexo) ok = false;
      if (r.idade_min != null && !(P.idade >= r.idade_min)) ok = false;
      if (r.idade_max != null && !(P.idade <= r.idade_max)) ok = false;
      if (r.gestante === false && po.gestante) ok = false;
      if (b === 'outros' && po.contracepcao != null && bl.contracepcao != null && po.contracepcao !== bl.contracepcao) ok = false;
      return ok;
  }
  function compativel(c, D) { return combina(D, c.perfil, 'situacao', c.situacao) && combina(D, c.perfil, 'outros', c.outros); }
  /* Total de casos possíveis: só conta as combinações que o sorteio aceita */
  function total(D) {
    function n(i, b) { return D[b].reduce(function (s, x, j) { return s + (combina(D, i, b, j) ? 1 : 0); }, 0); }
    return D.perfil.reduce(function (s, x, i) { return s + n(i, 'situacao') * n(i, 'outros'); }, 0) * D.queixa.length * D.experiencia.length;
  }

  window.GP_MOTOR = { fatos: fatos, problemas: problemas, avalia: avalia, compativel: compativel, combina: combina, total: total, ckdEpi: ckdEpi, fmt: fmt };
})();
