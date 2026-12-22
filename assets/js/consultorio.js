/* Gerador de Pacientes · consultório farmacêutico virtual
 * Copyright (C) 2020-2026 Wallace Entringer Bottacin e Wadham Entringer Bottacin. GPL-3.0-or-later.
 * Tudo roda no navegador. O progresso fica só neste aparelho (localStorage).
 */
(function () {
  'use strict';
  var D = window.GP_DADOS, G = window.GP_GAB;
  var BLOCOS = [
    { k: 'perfil', nome: 'Perfil do paciente' }, { k: 'situacao', nome: 'Situação clínica' }, { k: 'queixa', nome: 'Queixa' },
    { k: 'experiencia', nome: 'Experiência com a medicação' }, { k: 'outros', nome: 'Outras informações' }
  ];
  var $ = function (id) { return document.getElementById(id); };
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function norm(s) { return (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); }
  function sorteia(a) { return a[Math.floor(Math.random() * a.length)]; }
  function embaralha(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  var calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var NS = 'http://www.w3.org/2000/svg', ARTE = window.GP_ARTE;
  var ICO = {
    estetoscopio: '<path d="M5 3v5a5 5 0 0 0 10 0V3"/><path d="M10 13v3a4 4 0 0 0 8 0v-3"/><circle cx="18" cy="11" r="2"/>',
    ouvido: '<path d="M7 9a5 5 0 0 1 10 0c0 3-3 4-3 7a3 3 0 0 1-6 0"/><path d="M10 10a2 2 0 0 1 4 0"/>',
    estrela: '<path d="M12 3l2.8 5.8 6.2.8-4.5 4.4 1.1 6.2L12 17.3l-5.6 2.9 1.1-6.2L3 9.6l6.2-.8z"/>',
    lupa: '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    sirene: '<path d="M6 18v-6a6 6 0 0 1 12 0v6"/><path d="M4 18h16v3H4z"/><path d="M12 2v2M3.5 5.5l1.5 1.5M20.5 5.5L19 7"/>',
    pecas: '<path d="M4 8h4a2 2 0 1 1 4 0h4v4a2 2 0 1 1 0 4v4H4z"/>',
    capsula: '<path d="M8.5 15.5l7-7a3.5 3.5 0 0 0-5-5l-7 7a3.5 3.5 0 0 0 5 5z"/><path d="M7 7l5 5"/>',
    casa: '<path d="M4 10l8-6 8 6v10H4z"/><path d="M10 20v-6h4v6"/>',
    calculadora: '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>',
    hospital: '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M12 8v8M8 12h8"/>',
    prancheta: '<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4V3h6v1M9 10h6M9 14h6M9 18h3"/>',
    chama: '<path d="M12 3c1 3 5 5 5 10a5 5 0 0 1-10 0c0-3 2-4 2-6 1 1 2 2 2 4 1-2 1-5 1-8z"/>',
    coracao: '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
    relogio: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    cadeado: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    check: '<path d="M5 12l5 5 9-10"/>',
    xis: '<path d="M6 6l12 12M18 6L6 18"/>',
    trofeu: '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 20h8"/>',
    seta: '<path d="M5 12h14M13 6l6 6-6 6"/>',
    alvo: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><path d="M12 12h.01"/>',
    nivel: '<path d="M4 20V14M10 20V9M16 20V5M22 20H2"/>',
    celular: '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    cheia: '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
    calendario: '<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M8 3v4M16 3v4M4 10h16M9 15l2 2 4-4"/>',
    pessoa: '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-5 4-7 8-7s8 2 8 7"/>',
    globo: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c4 5 4 13 0 18M12 3c-4 5-4 13 0 18"/>',
    sol: '<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6L7 7M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/>',
    meiodia: '<path d="M5 3v8a3 3 0 0 0 6 0V3M8 11v10M17 3c-3 2-3 8 0 9v9"/>',
    lua: '<path d="M20 14A8 8 0 1 1 10 4a7 7 0 0 0 10 10z"/>',
    vinculo: '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/><path d="M9 11h6M12 8v6"/>'
  };
  function ico(n, cls) { var v = document.createElementNS(NS, 'svg'); v.setAttribute('viewBox', '0 0 24 24'); v.setAttribute('class', 'ico-s' + (cls ? ' ' + cls : '')); v.setAttribute('aria-hidden', 'true'); v.innerHTML = ICO[n] || ''; return v; }
  var NOME_PF = {}, GRUPO_PF = {};
  G.grupos.forEach(function (g) { g[2].forEach(function (x) { NOME_PF[x[0]] = x[1]; GRUPO_PF[x[0]] = g[1]; }); });
  var NOME_IV = {}; G.interv.forEach(function (x) { NOME_IV[x[0]] = x[1]; });

  /* ---------- Progresso salvo no aparelho ---------- */
  var CH = 'gp_jogo_v1';
  var E = { xp: 0, consultas: 0, tres: 0, conq: [], quiz: { feitos: 0, acertos: 0, seq: 0, melhor: 0 }, som: true };
  try { var sv = JSON.parse(localStorage.getItem(CH) || 'null'); if (sv) for (var k in sv) E[k] = sv[k]; } catch (e) { }
  function salvar() { if (document.body.classList.contains('proj')) return; try { localStorage.setItem(CH, JSON.stringify(E)); } catch (e) { } }
  var NIVEIS = [[0, 'Calouro'], [150, 'Estagiário'], [400, 'Residente'], [800, 'Farmacêutico clínico'], [1500, 'Especialista'], [2500, 'Preceptor']];
  function nivel(x) { var n = 0; NIVEIS.forEach(function (v, i) { if (x >= v[0]) n = i; }); return n; }
  var CONQ = {
    primeira: ['estetoscopio', 'Primeiro atendimento', 'Concluiu a primeira consulta.'],
    escuta: ['ouvido', 'Escuta ativa', 'Abriu a anamnese com uma pergunta aberta e não deixou nada de fora.'],
    estrelas: ['estrela', 'Consulta exemplar', 'Fez uma consulta com 3 estrelas.', 'prata'],
    olho: ['lupa', 'Olho clínico', 'Encontrou todos os problemas essenciais de um caso.', 'prata'],
    alarme: ['sirene', 'Sinal de alarme', 'Reconheceu uma queixa que exigia encaminhamento urgente.'],
    concilia: ['pecas', 'Conciliador', 'Achou uma discrepância entre prescrições.'],
    ram: ['capsula', 'Farmacovigilante', 'Identificou uma reação adversa.'],
    armario: ['casa', 'Guardião do armário', 'Percebeu um problema de armazenamento.'],
    calculo: ['calculadora', 'Conta certa', 'Calculou e classificou o IMC corretamente.'],
    plantao: ['hospital', 'Plantão completo', 'Concluiu 10 consultas.', 'prata'],
    ficha: ['prancheta', 'Ficha na ponta da língua', 'Acertou 20 questões no treino dos problemas.', 'prata'],
    seq10: ['chama', 'Dez seguidas', 'Acertou 10 questões seguidas no treino.', 'ouro'],
    vinculo: ['vinculo', 'Vínculo', 'Terminou uma consulta com a confiança do paciente acima de 90.', 'prata'],
    plantaoPerfeito: ['trofeu', 'Plantão perfeito', 'Fechou um plantão de treino sem perder nenhuma vida.', 'ouro'],
    identidade: ['pessoa', 'Identidade profissional', 'Montou o seu personagem.'],
    missao: ['alvo', 'Dia completo', 'Cumpriu as três missões do dia.'],
    dias3: ['calendario', 'Constância', 'Estudou em 3 dias diferentes.'],
    dias10: ['calendario', 'Hábito de estudo', 'Estudou em 10 dias diferentes.', 'prata'],
    passa5: ['globo', 'Passaporte aberto', 'Ganhou 5 carimbos no passaporte clínico.'],
    passa15: ['globo', 'Clínica ampliada', 'Ganhou 15 carimbos no passaporte clínico.', 'prata'],
    passaTudo: ['globo', 'Volta completa', 'Carimbou todas as condições do passaporte.', 'ouro'],
    gestante: ['coracao', 'Cuidado em dobro', 'Atendeu uma gestante.'],
    longevo: ['coracao', 'Longevidade', 'Atendeu uma pessoa com 80 anos ou mais.'],
    retorno: ['calendario', 'Alta satisfação', 'Resolveu todos os problemas essenciais e o paciente voltou para agradecer.', 'prata'],
    semana: ['trofeu', 'Caso da semana', 'Fez 65 pontos ou mais no desafio da semana.', 'prata'],
    ouro: ['nivel', 'Domínio', 'Conquistou selo ouro em uma competência.', 'ouro'],
    equilibrio: ['nivel', 'Clínico completo', 'Tem selo prata ou ouro nas cinco competências.', 'ouro']
  };

  /* Som e vibração */
  var ac = null;
  function tom(fs, d) { if (!E.som) return; try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); fs.forEach(function (f, i) { var o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + i * d; o.frequency.value = f; g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.16, t + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t + d); o.connect(g); g.connect(ac.destination); o.start(t); o.stop(t + d + 0.02); }); } catch (e) { } }
  function vibra(p) { if (navigator.vibrate) try { navigator.vibrate(p); } catch (e) { } }
  var SOM = { ok: function () { tom([660, 880], 0.09); vibra(25); }, erro: function () { tom([300, 220], 0.13); vibra([50, 40, 50]); }, fim: function () { tom([523, 659, 784, 1047], 0.11); vibra([40, 30, 40, 30, 120]); }, campainha: function () { tom([784, 622], 0.32); vibra(30); }, moeda: function () { tom([988, 1319], 0.07); }, tique: function () { tom([1200], 0.03); }, clique: function () { tom([740], 0.05); } };

  var toasts = el('div', 'toasts'); toasts.setAttribute('role', 'status'); toasts.setAttribute('aria-live', 'polite'); document.body.appendChild(toasts);
  function toast(ic, t, x, conq) { var ja = [].slice.call(document.querySelectorAll('.toast')).some(function (o) { return o.dataset.t === t; }); if (ja) return; var b = el('div', 'toast'), ti = el('span', 'toast-i'); b.dataset.t = t; if (conq) { b.classList.add('t-conq'); ti.appendChild(ARTE.medalha(CONQ[conq][3] || 'bronze', ICO[ic], true)); } else if (ICO[ic]) ti.appendChild(ico(ic)); else ti.textContent = ic; b.appendChild(ti); var d = el('div'); d.appendChild(el('strong', null, t)); if (x) d.appendChild(el('p', null, x)); b.appendChild(d); toasts.appendChild(b); setTimeout(function () { b.classList.add('sai'); setTimeout(function () { b.remove(); }, 400); }, 3800); }
  function conquista(id) { if (E.conq.indexOf(id) >= 0 || document.body.classList.contains('proj')) return; E.conq.push(id); salvar(); var c = CONQ[id]; toast(c[0], 'Conquista: ' + c[1], c[2], id); }
  function ganhaXp(n) {
    if (document.body.classList.contains('proj')) return;
    var a = nivel(E.xp); E.xp += n; salvar(); hud();
    var b = nivel(E.xp); if (b > a) { SOM.fim(); toast('nivel', 'Novo nível: ' + NIVEIS[b][1], 'Você chegou a ' + NIVEIS[b][0] + ' pontos de experiência.'); }
  }
  function hud() {
    $('hudXp').textContent = E.xp; $('hudNv').textContent = NIVEIS[nivel(E.xp)][1];
    var n = nivel(E.xp), prox = NIVEIS[n + 1];
    $('hudBarra').style.width = prox ? (100 * (E.xp - NIVEIS[n][0]) / (prox[0] - NIVEIS[n][0])) + '%' : '100%';
  }

  /* ---------- Caso ---------- */
  function codigo(c) { return BLOCOS.map(function (b) { return c[b.k].toString(36); }).join('-'); }
  function lerCodigo(s) {
    var p = (s || '').split('-').map(function (x) { return parseInt(x, 36); }), c = {}, ok = p.length === 5;
    BLOCOS.forEach(function (b, i) { if (!(p[i] >= 0 && p[i] < D[b.k].length)) ok = false; c[b.k] = p[i]; });
    return ok ? c : null;
  }
  function candidatos(k, f) {
    var idx = [];
    D[k].forEach(function (x, i) {
      if (k === 'perfil') {
        if (f.sexo && x.sexo !== f.sexo) return;
        if (f.idade === 'adulto' && !(x.idade < 60)) return;
        if (f.idade === 'idoso' && !(x.idade >= 60)) return;
      }
      if (k === 'situacao' && f.cron && x.cron.indexOf(f.cron) < 0) return;
      if (k === 'queixa' && f.queixa && x.tipo !== f.queixa) return;
      idx.push(i);
    });
    return idx;
  }
  /* Trechos que combinam com o resto do caso (perfil x situação x outras informações) */
  function candComp(k, f, c) {
    var M = window.GP_MOTOR, l = candidatos(k, f || {}); if (!M || !c) return l;
    if (k === 'perfil') return l.filter(function (i) { return M.combina(D, i, 'situacao', c.situacao) && (c.outros == null || M.combina(D, i, 'outros', c.outros)); });
    if (k === 'situacao' || k === 'outros') return l.filter(function (i) { return M.combina(D, c.perfil, k, i); });
    return l;
  }
  function sortear(k, f, evitar, c) { var l = candComp(k, f, c); if (l.length > 1 && evitar != null) l = l.filter(function (i) { return i !== evitar; }); return l.length ? sorteia(l) : -1; }
  function novoCaso(f) {
    /* Sorteia a situação e só depois um perfil que combine com ela: nunca devolve caso incompatível */
    var sits = candidatos('situacao', f || {});
    while (sits.length) {
      var s = sorteia(sits), c = { situacao: s }, p = sortear('perfil', f, null, c);
      if (p >= 0) {
        c = { perfil: p, situacao: s }; c.queixa = sortear('queixa', f); c.experiencia = sortear('experiencia', f); c.outros = sortear('outros', f, null, c);
        return c.queixa < 0 || c.experiencia < 0 || c.outros < 0 ? null : c;
      }
      sits = sits.filter(function (i) { return i !== s; });
    }
    return null;
  }

  function perfilDe(c) {
    var p = D.perfil[c.perfil], t = p.t;
    var nm = /^(?:(Sra?\.|Srta\.|Dona|Seu)\s+)?([A-ZÀ-Ú][a-zà-ú]+)/.exec(t);
    var peso = /(\d{2,3}(?:,\d)?)\s?kg/i.exec(t), alt = /(\d,\d{1,2})\s?(?:m\b|de altura)/i.exec(t);
    return { nome: nm ? ((nm[1] ? nm[1] + ' ' : '') + nm[2]) : 'Paciente', primeiro: nm ? nm[2] : 'Paciente', sexo: p.sexo, idade: p.idade,
      peso: peso ? parseFloat(peso[1].replace(',', '.')) : null, altura: alt ? parseFloat(alt[1].replace(',', '.')) : null };
  }
  function partes(c) {
    var t = D.situacao[c.situacao].t, r = { hmp: '', meds: [], grupos: [], exames: '', infos: [], perguntas: [] }, grupo = null;
    t.split('\n').forEach(function (l) {
      l = l.trim(); if (!l) return;
      var m;
      if ((m = /^HMP:\s*(.*)$/.exec(l))) { r.hmp = m[1]; return; }
      if (/^-\s+/.test(l)) { var it = l.replace(/^-\s+/, ''); r.meds.push(it); if (!grupo) { grupo = { titulo: 'Farmacoterapia atual', itens: [] }; r.grupos.push(grupo); } grupo.itens.push(it); return; }
      if (/:$/.test(l)) { grupo = { titulo: l.replace(/:$/, ''), itens: [] }; r.grupos.push(grupo); return; }
      if ((m = /^Exames:\s*(.*)$/.exec(l))) { r.exames = m[1]; return; }
      if ((m = /^Paciente questiona:\s*(.*)$/.exec(l))) { r.perguntas.push(m[1]); return; }
      if ((m = /^(Outros|Relatos|Informações relevantes|Informações):\s*(.*)$/.exec(l))) { r.infos.push(m[2]); return; }
      r.infos.push(l);
    });
    return r;
  }
  function tem(lista, re) { return lista.some(function (x) { return re.test(norm(x)); }); }
  function contexto(c) {
    var p = perfilDe(c), s = D.situacao[c.situacao], pt = partes(c), meds = pt.meds.map(norm);
    var tg = {}; Object.keys(G.perfil).forEach(function (k) { tg[k] = G.perfil[k].indexOf(c.perfil) >= 0; });
    return { p: p, s: s, pt: pt, meds: meds, tg: tg, idoso: p.idade >= 65, dm: s.cron.indexOf('Diabetes') >= 0, has: s.cron.indexOf('Hipertensão') >= 0,
      cv: /Diabetes|Infarto|Insuficiência/.test(s.cron.join(' ')), q: c.queixa, x: c.experiencia, o: c.outros,
      usa: function (re) { return meds.some(function (m) { return re.test(m); }); } };
  }

  /* ---------- Gabarito: trechos + regras que cruzam blocos ---------- */
  function gabarito(c) {
    var X = contexto(c), L = [];
    function add(arr, origem) { (arr || []).forEach(function (a) { L.push({ c: a[0], alvo: a[1], e: a[2], ess: !!a[3], origem: origem }); }); }
    add(G.situacao[c.situacao], 'Situação clínica'); add(G.experiencia[c.experiencia], 'Experiência com a medicação'); add(G.outros[c.outros], 'Outras informações');
    if (window.GP_MOTOR) GP_MOTOR.problemas(c).forEach(function (x) { L.push(x); });
    var vistos = {}, out = [];
    L.forEach(function (a) { var ch = a.c + '|' + norm(a.alvo); if (vistos[ch] != null) { if (a.ess && !out[vistos[ch]].ess) { a.origem = out[vistos[ch]].origem; out[vistos[ch]] = a; } return; } vistos[ch] = out.length; out.push(a); });
    return out;
  }
  function codigosEsperados(L) { var m = {}; L.forEach(function (a) { m[a.c] = m[a.c] || { c: a.c, ess: false, itens: [] }; m[a.c].ess = m[a.c].ess || a.ess; m[a.c].itens.push(a); }); return m; }

  /* Pressão muito alta: vale a conduta mais grave entre a queixa e a pressão.
     Diretriz Brasileira de Hipertensão Arterial 2025, seções 10 (gestação) e 11 (crise hipertensiva):
     PA de 180/110 mmHg ou mais sem lesão aguda de órgão-alvo é "elevação importante da PA" (o termo
     "urgência hipertensiva" saiu), com reavaliação ambulatorial em 1 a 7 dias. Tontura e cefaleia constam
     entre os sintomas a investigar, por isso aqui pedem avaliação no mesmo dia. Na gestação, 160/110 já é grave. */
  var PA_ALARME = /dor no peito|dor tor[áa]cica|falta de ar|vis[ãa]o (emba[çc]ada|dupla|turva)|perda de vis[ãa]o|confus[ãa]o|desmai|convuls|dificuldade para falar de repente|formigamento|dor de cabe[çc]a "muito forte/i;
  var PA_SINTOMA = /tontura|dor de cabe[çc]a|cefaleia|fraqueza/i;
  function condutaPA(c, X) {
    var L = window.GP_MOTOR ? GP_MOTOR.fatos(c).labs : {}; if (L.pas == null) return null;
    var pa = L.pas + '/' + L.pad + ' mmHg', gest = X.tg.gestante;
    if (gest && (L.pas >= 160 || L.pad >= 110)) return { cod: 'u', t: 'PA de ' + pa + ' na gestação é hipertensão grave: repetir a medida em 15 minutos e encaminhar com urgência ao serviço obstétrico.' };
    if (L.pas < 180 && L.pad < 110) return null;
    var tx = [D.situacao[c.situacao].t, D.queixa[c.queixa].t, D.outros[c.outros].t].join(' ').replace(/(^|[.\n]\s*)(não apresenta|nega)[^.\n]*/gi, '$1');
    if (PA_ALARME.test(tx)) return { cod: 'u', t: 'PA de ' + pa + ' com sinal de alarme: suspeita de emergência hipertensiva, encaminhar com urgência.' };
    if (PA_SINTOMA.test(tx)) return { cod: 'e', t: 'PA de ' + pa + ' é elevação importante da pressão. Repetir a medida após repouso em ambiente calmo e, se confirmada, encaminhar para avaliação médica no mesmo dia, porque há sintoma que pode indicar lesão aguda de órgão-alvo.' };
    return { cod: 'e', t: 'PA de ' + pa + ' é elevação importante da pressão, sem sintoma de lesão aguda de órgão-alvo. Repetir a medida após repouso em ambiente calmo e, se confirmada, encaminhar para consulta médica em 1 a 7 dias, com orientação sobre os sinais de alarme.' };
  }

  /* Queixa: conduta esperada e cuidados na escolha do tratamento */
  function conduta(c) {
    var X = contexto(c), g = G.queixa[String(c.queixa)], cod = g[0], motivo = g[1], cuidado = g[2];
    if (c.queixa === 45 && (X.p.idade >= 60 || X.tg.gestante || X.s.cron.length)) { cod = 'e'; motivo += ' Este paciente tem fator de risco: encaminhar.'; }
    if (c.queixa === 49 && X.p.idade >= 50) { cod = 'e'; motivo += ' Com ' + X.p.idade + ' anos, o sangramento retal precisa de avaliação médica.'; }
    var pa = condutaPA(c, X);
    if (pa) {
      motivo = pa.t + ' ' + (cod === 'f' ? 'Para a queixa, manejo na farmácia: ' : 'Para a queixa: ') + motivo;
      if ('feu'.indexOf(pa.cod) > 'feu'.indexOf(cod)) cod = pa.cod;
    }
    return { cod: cod, pa: pa ? pa.cod : null, motivo: motivo, cuidado: cuidado };
  }
  var DOR = [20, 21, 23, 24, 25, 27, 30, 31, 34, 44, 45, 52], CONGEST = [9, 10, 44, 45, 46], ANTIH = [0, 2, 35, 39, 44, 46];
  function cuidados(c) {
    var X = contexto(c), L = [];
    function add(id, t) { L.push({ id: id, t: t }); }
    if (X.tg.gestante) add('gest', 'Gestação: priorizar medidas não farmacológicas e só indicar medicamento seguro na gestação.');
    if ((X.usa(/varfarina|aas/) && DOR.concat([26]).indexOf(X.q) >= 0) || X.q === 26) add('sangra', 'Evitar AAS e anti-inflamatórios (risco de sangramento).');
    var MF = window.GP_MOTOR ? GP_MOTOR.fatos(c) : null;
    var riscoAine = MF && (MF.cond.ic || MF.cond.drc || MF.fatos.drc_relato || MF.alergia.aine || (MF.tfg != null && MF.tfg < 60) || MF.meds.some(function (m) { return m.ativo && (m.p.anticoag || m.p.litio || (m.p.sraa && MF.meds.some(function (o) { return o.ativo && o.p.diuretico; }))); }));
    if (DOR.indexOf(X.q) >= 0 && (riscoAine || X.s.cron.indexOf('Insuficiência cardíaca') >= 0 || X.o === 24 || X.o === 36 || (X.usa(/enalapril|captopril|lisinopril|losartana|valsartana/) && X.usa(/hidroclorotiazida|clortalidona|espironolactona/)))) add('aine', 'Evitar anti-inflamatórios (insuficiência cardíaca, problema renal, alergia ou associação com IECA/BRA e diurético).');
    if (CONGEST.indexOf(X.q) >= 0 && X.has) add('desc', 'Evitar descongestionante oral (vasoconstritor) em quem tem hipertensão.');
    if (ANTIH.indexOf(X.q) >= 0 && X.idoso) add('anti', 'Evitar anti-histamínicos de primeira geração em pessoa idosa (sedação, confusão e quedas).');
    if ([2, 3, 44, 45].indexOf(X.q) >= 0 && X.dm) add('acucar', 'Preferir xarope ou pastilha sem açúcar (diabetes).');
    if (X.o === 37 && DOR.indexOf(X.q) >= 0) add('para', 'Não indicar paracetamol (alergia relatada).');
    if ((X.o === 8 || X.o === 9) && [3, 24].indexOf(X.q) >= 0) add('beta', 'Informar a alergia a penicilinas ou betalactâmicos ao médico.');
    if (X.s.cron.indexOf('Asma') >= 0 && DOR.indexOf(X.q) >= 0) add('asma', 'Cautela com anti-inflamatórios em quem tem asma.');
    if (X.q === 17 && X.usa(/metformina|hidroclorotiazida|clortalidona|enalapril|captopril|lisinopril|losartana|valsartana|dapagliflozina|empagliflozina/)) add('sick', 'Na desidratação, metformina, diuréticos, IECA, BRA e inibidores de SGLT2 costumam ser suspensos temporariamente.');
    return L;
  }
  var CUIDADOS_TODOS = [['gest', 'Gestação: priorizar medidas não farmacológicas.'], ['sangra', 'Evitar AAS e anti-inflamatórios (sangramento).'], ['aine', 'Evitar anti-inflamatórios (coração, rim, alergia, anticoagulante, lítio ou associação de risco).'],
    ['desc', 'Evitar descongestionante oral (hipertensão).'], ['anti', 'Evitar anti-histamínico de 1ª geração (pessoa idosa).'], ['acucar', 'Preferir apresentação sem açúcar (diabetes).'],
    ['para', 'Não indicar paracetamol (alergia).'], ['beta', 'Informar alergia a betalactâmicos.'], ['asma', 'Cautela com anti-inflamatórios (asma).'], ['sick', 'Suspender temporariamente medicamentos de risco na desidratação.']];

  /* Parâmetros: propedêutica */
  function parametros(c) {
    var X = contexto(c), ex = X.pt.exames + ' ' + X.pt.infos.join(' '), L = [], m;
    function num(s) { return parseFloat(String(s).replace(',', '.')); }
    function add(id, rot, val, meta, cls, exp) { L.push({ id: id, rot: rot, val: val, meta: meta, cls: cls, exp: exp }); }
    var F = window.GP_MOTOR ? GP_MOTOR.fatos(c) : null, fm = window.GP_MOTOR ? GP_MOTOR.fmt : String, LB = F ? F.labs : {};
    if (F && LB.pas != null) {
      var mpa = (F.fragil || F.idade >= 80) ? [140, 90] : [130, 80], s1 = LB.pas, d1 = LB.pad;
      var cl = (s1 < 100 || d1 < 60) ? 'abaixo' : ((s1 >= mpa[0] || d1 >= mpa[1]) ? 'acima' : 'meta');
      add('pa', 'Pressão arterial (consultório)', s1 + '/' + d1 + ' mmHg', 'Meta: ' + F.meta_pa, cl,
        cl === 'abaixo' ? 'Pressão baixa, com risco de tontura e queda.' : (cl === 'acima' ? 'A Diretriz Brasileira de Hipertensão 2025 adota meta abaixo de 130/80 mmHg para todos os hipertensos, individualizada em pessoas frágeis ou com 80 anos ou mais.' : 'Dentro da meta.'));
    }
    if ((m = /Glicemia (?:capilar )?(?:de )?jejum(?: capilar)?:\s*(\d+)/i.exec(ex))) {
      var g = +m[1], c1 = g < 70 ? 'abaixo' : (X.dm ? (g > 130 ? 'acima' : 'meta') : (g >= 100 ? 'acima' : 'meta'));
      add('gj', 'Glicemia de jejum', g + ' mg/dL', X.dm ? 'Meta no diabetes: 80 a 130 mg/dL' : 'Normal: abaixo de 100 mg/dL', c1, X.dm ? 'Meta da Sociedade Brasileira de Diabetes.' : 'Valores de 100 a 125 mg/dL sugerem pré-diabetes.');
    }
    if ((m = /p[óo]s-prandial:\s*(\d+)/i.exec(ex))) {
      var pp = +m[1], c2 = pp < 70 ? 'abaixo' : (pp >= (X.dm ? 180 : 140) ? 'acima' : 'meta');
      add('gpp', 'Glicemia pós-prandial', pp + ' mg/dL', X.dm ? 'Meta no diabetes: abaixo de 180 mg/dL' : 'Esperado: abaixo de 140 mg/dL', c2, c2 === 'acima' && !X.dm ? 'Sem diagnóstico de diabetes, merece investigação.' : '');
    }
    if ((m = /casual:\s*(\d+)/i.exec(ex))) {
      var gc = +m[1], c3 = gc < 70 ? 'abaixo' : (gc >= (X.dm ? 180 : 140) ? 'acima' : 'meta');
      add('gc', 'Glicemia casual', gc + ' mg/dL', X.dm ? 'Esperado no diabetes: até 180 mg/dL' : 'Esperado: abaixo de 140 mg/dL', c3, gc >= 300 ? 'Hiperglicemia importante.' : '');
    }
    if (F && LB.hba1c != null) { var h = LB.hba1c; add('hba1c', 'Hemoglobina glicada', fm(h) + '%', 'Meta: ' + F.meta_hba1c, h >= F.meta_hba1c_v ? 'acima' : (F.supertrat ? 'abaixo' : 'meta'), 'A meta é individual (SBD 2025): abaixo de 7% no adulto, 7,5% na pessoa idosa robusta e 8% na frágil.' + (F.supertrat ? ' Valor muito baixo para quem usa medicamento que causa hipoglicemia.' : '')); }
    if (F && LB.ldl != null) { var l = LB.ldl; add('ldl', 'LDL-colesterol', l + ' mg/dL', 'Meta: ' + F.meta_ldl + ' (risco ' + F.risco_cv + ')', l >= F.meta_ldl_v ? 'acima' : 'meta', 'Diretriz de Dislipidemias 2025: baixo < 115, intermediário < 100, alto < 70, muito alto < 50 e extremo < 40 mg/dL.'); }
    if ((m = /CT(?: \(teste rápido\))?:\s*(\d+)/.exec(ex))) { var ct = +m[1]; add('ct', 'Colesterol total', ct + ' mg/dL', 'Desejável: abaixo de 190 mg/dL', ct >= 190 ? 'acima' : 'meta', ''); }
    if ((m = /HDL:\s*(\d+)/.exec(ex))) { var hd = +m[1]; add('hdl', 'HDL-colesterol', hd + ' mg/dL', 'Desejável: acima de 40 mg/dL', hd <= 40 ? 'abaixo' : 'meta', ''); }
    if ((m = /TG:?\s*(\d+)/.exec(ex))) { var tg = +m[1]; add('tg', 'Triglicerídeos', tg + ' mg/dL', 'Desejável: abaixo de 150 mg/dL', tg >= 150 ? 'acima' : 'meta', ''); }
    if (F && LB.rni != null) { var rn = LB.rni, prot = F.fatos.protese, fx = prot ? [2.5, 3.5] : [2, 3]; add('rni', 'RNI', fm(rn), (prot ? 'Prótese valvar mecânica' : 'Fibrilação atrial e outras indicações') + ': ' + fm(fx[0]) + ' a ' + fm(fx[1]), rn < fx[0] ? 'abaixo' : (rn > fx[1] ? 'acima' : 'meta'), rn < fx[0] ? 'RNI baixo aumenta o risco de trombose.' : (rn > fx[1] ? 'RNI alto aumenta o risco de sangramento.' : '')); }
    if (F && LB.creat != null && F.tfg != null) {
      var tf = Math.round(F.tfg), G = tf >= 90 ? 'G1' : tf >= 60 ? 'G2' : tf >= 45 ? 'G3a' : tf >= 30 ? 'G3b' : tf >= 15 ? 'G4' : 'G5';
      add('tfg', 'Função renal (TFG estimada)', tf + ' mL/min/1,73 m² (' + G + ')', 'Normal: 60 ou mais', tf < 60 ? 'abaixo' : 'meta',
        'Creatinina de ' + fm(LB.creat) + ' mg/dL' + (F.origem['lab:creat'] === 'Outras informações' ? ' (exame trazido pelo paciente)' : '') + ', com idade e sexo do paciente, pela equação CKD-EPI 2021.' + (F.clcr ? ' Depuração de creatinina (Cockcroft-Gault, com o peso): ' + Math.round(F.clcr) + ' mL/min.' : '') + ' A TFG decide a dose de vários medicamentos.');
    } else if (F && LB.tfg != null) add('tfg', 'Função renal (TFG do laboratório)', fm(LB.tfg) + ' mL/min/1,73 m²', 'Normal: 60 ou mais', LB.tfg < 60 ? 'abaixo' : 'meta', 'A TFG decide a dose de vários medicamentos.');
    if (F && LB.k != null) add('k', 'Potássio', fm(LB.k) + ' mEq/L', 'Normal: 3,5 a 5,0 mEq/L', LB.k < 3.5 ? 'abaixo' : (LB.k > 5 ? 'acima' : 'meta'), LB.k > 5 ? 'Atenção a IECA, BRA, espironolactona e suplementos de potássio.' : (LB.k < 3.5 ? 'Atenção a diuréticos e à digoxina.' : ''));
    if (F && LB.na != null) add('na', 'Sódio', fm(LB.na) + ' mEq/L', 'Normal: 135 a 145 mEq/L', LB.na < 135 ? 'abaixo' : (LB.na > 145 ? 'acima' : 'meta'), LB.na < 135 ? 'Tiazídicos, ISRS e carbamazepina causam hiponatremia, sobretudo em pessoas idosas.' : '');
    if (F && LB.rac != null) add('rac', 'Albuminúria (RAC)', LB.rac + ' mg/g', 'Normal: abaixo de 30 mg/g', LB.rac >= 30 ? 'acima' : 'meta', 'Albuminúria indica lesão renal e risco cardiovascular: pede IECA ou BRA e, no diabetes, iSGLT2.');
    if (F && LB.tsh != null) add('tsh', 'TSH', fm(LB.tsh) + ' mUI/L', 'Referência: 0,4 a 4,5 mUI/L', LB.tsh < 0.4 ? 'abaixo' : (LB.tsh > 4.5 ? 'acima' : 'meta'), '');
    if (F && LB.litemia != null) add('lit', 'Litemia', fm(LB.litemia) + ' mEq/L', 'Manutenção: 0,6 a 1,2 mEq/L', LB.litemia < 0.6 ? 'abaixo' : (LB.litemia > 1.2 ? 'acima' : 'meta'), 'Acima de 1,2 aumenta o risco de intoxicação.');
    if (F && LB.acido_urico != null) add('au', 'Ácido úrico', fm(LB.acido_urico) + ' mg/dL', F.cond.gota ? 'Meta na gota: abaixo de 6 mg/dL' : 'Referência: até 7 mg/dL', LB.acido_urico >= (F.cond.gota ? 6 : 7) ? 'acima' : 'meta', '');
    if (F && LB.fe != null) add('fe', 'Fração de ejeção', LB.fe + '%', 'Normal: 50% ou mais', LB.fe < 50 ? 'abaixo' : 'meta', LB.fe <= 40 ? 'IC com fração de ejeção reduzida: indicação dos 4 pilares (betabloqueador, IECA/BRA/sacubitril-valsartana, espironolactona e iSGLT2).' : '');
    if (F && LB.fc != null) add('fc', 'Frequência cardíaca', LB.fc + ' bpm', 'Esperado em repouso: 55 a 100 bpm', LB.fc < 55 ? 'abaixo' : (LB.fc > 100 ? 'acima' : 'meta'), LB.fc < 55 ? 'Bradicardia: revisar betabloqueador, digoxina, amiodarona e donepezila.' : '');
    if (F && LB.act != null) add('act', 'Controle da asma (ACT)', String(LB.act), 'Controlada: 20 ou mais', LB.act < 20 ? 'abaixo' : 'meta', 'Abaixo de 20, a asma não está controlada.');
    if (F && LB.hb != null) add('hb', 'Hemoglobina', fm(LB.hb) + ' g/dL', 'Referência: 12 g/dL ou mais (mulher), 13 (homem)', LB.hb < (F.sexo === 'F' ? 12 : 13) ? 'abaixo' : 'meta', '');
    if ((m = /Digoxina:\s*([\d,]+)/.exec(ex))) { var dg = num(m[1]); add('dig', 'Digoxina sérica', m[1] + ' ng/mL', 'Insuficiência cardíaca: 0,5 a 0,9 ng/mL', dg > 0.9 ? 'acima' : (dg < 0.5 ? 'abaixo' : 'meta'), 'Níveis mais altos aumentam o risco de toxicidade sem benefício adicional.'); }
    if ((m = /PHQ-9:\s*(\d+)/.exec(ex))) { var ph = +m[1]; add('phq', 'PHQ-9 (depressão)', String(ph), 'Remissão: abaixo de 5', ph >= 5 ? 'acima' : 'meta', 'De 10 a 14: moderada; de 15 a 19: moderadamente grave; 20 ou mais: grave.'); }
    if ((m = /BAI:\s*(\d+)/.exec(ex))) { var ba = +m[1]; add('bai', 'BAI (ansiedade)', String(ba), 'Mínima: até 10', ba > 10 ? 'acima' : 'meta', 'De 11 a 19: leve; de 20 a 30: moderada; 31 ou mais: grave.'); }
    if ((m = /Escala de dor:\s*(\d+)/.exec(ex))) { var dr = +m[1]; add('dor', 'Escala de dor', dr + '/10', 'Objetivo: 3 ou menos', dr > 3 ? 'acima' : 'meta', ''); }
    if (/Carga viral: indetect/.test(ex)) add('cv', 'Carga viral do HIV', 'indetectável', 'Meta: indetectável', 'meta', 'Tratamento antirretroviral efetivo.');
    return L;
  }
  function imcDe(p) {
    if (!p.peso || !p.altura) return null;
    var v = p.peso / (p.altura * p.altura), idoso = p.idade >= 60, cl;
    if (idoso) cl = v < 22 ? 'Baixo peso' : (v <= 27 ? 'Eutrofia' : 'Sobrepeso');
    else cl = v < 18.5 ? 'Baixo peso' : (v < 25 ? 'Eutrofia' : (v < 30 ? 'Sobrepeso' : 'Obesidade'));
    return { v: v, cl: cl, idoso: idoso, opcoes: idoso ? ['Baixo peso', 'Eutrofia', 'Sobrepeso'] : ['Baixo peso', 'Eutrofia', 'Sobrepeso', 'Obesidade'],
      ref: idoso ? 'Pessoa idosa (Lipschitz, adotado pelo SISVAN): baixo peso abaixo de 22; eutrofia de 22 a 27; sobrepeso acima de 27 kg/m².' : 'Adulto (OMS): baixo peso abaixo de 18,5; eutrofia até 24,9; sobrepeso até 29,9; obesidade a partir de 30 kg/m².' };
  }

  /* ---------- Avatar do paciente ---------- */
  var humorT = null;
  function pers() { return document.querySelector('#csAvatar svg'); }
  function gesto(id, g, ms) { var v = document.querySelector('#' + id + ' svg'); if (!v || calmo) return; v.classList.remove(g); void v.getBoundingClientRect(); v.classList.add(g); setTimeout(function () { v.classList.remove(g); }, ms || 1500); }
  function humor(h, dur) {
    var v = pers(); if (!v) return; ARTE.expressao(v, h);
    var w = $('csAvatar'); w.classList.remove('pula', 'treme'); void w.offsetWidth; if (h === 'feliz') w.classList.add('pula'); if (h === 'triste') w.classList.add('treme');
    clearTimeout(humorT); if (dur) humorT = setTimeout(function () { ARTE.expressao(pers(), 'neutro'); }, dur);
  }
  function retrato(c, rosto) { var p = D.perfil[c.perfil], tg = {}; ['gestante', 'visao'].forEach(function (k) { tg[k] = (G.perfil[k] || []).indexOf(c.perfil) >= 0; }); return ARTE.personagem(ARTE.doPaciente(c.perfil, p, p.t, tg), rosto ? 'avatar' : '', rosto); }
  /* os olhos acompanham o ponteiro */
  if (window.matchMedia && matchMedia('(hover:hover)').matches && !calmo) document.addEventListener('pointermove', function (e) { ['csAvatar', 'csEu', 'inCena'].forEach(function (id) { var b = $(id); if (!b || !b.offsetParent) return; b.querySelectorAll('svg.pers').forEach(function (v) { var r = v.getBoundingClientRect(), x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height * 0.4, d = Math.hypot(x, y) || 1, k = Math.min(1, d / 160), i = v.querySelector('.iris'); if (i) i.style.transform = 'translate(' + (2.6 * k * x / d).toFixed(1) + 'px,' + (2.2 * k * y / d).toFixed(1) + 'px)'; }); }); }, { passive: true });

  /* sacola de medicamentos: prescrito e tomado lado a lado, sem apontar o erro */
  function sacola(c) {
    var X = partes(c), w = el('div', 'sacola'), cores = ['#1f8a6f', '#3b7bbd', '#e0634a', '#8b6bbf', '#d99a1e', '#d1668f'];
    X.meds.forEach(function (m, i) {
      var b = el('div', 'cx'); b.style.setProperty('--cx', cores[i % 6]); var pos = /\b(\d(?:-\d){2})\b/.exec(m), toma = /toma\s+(\d(?:-\d){2})/.exec(m), nome = m.split(/\s+\d(?:-\d){2,3}|,\s*(?:toma|usa|prescrit)/)[0].replace(/[\s,]+$/, '');
      b.appendChild(el('strong', null, nome));
      function linha(rot, p) { var l = el('div', 'cx-l'); l.appendChild(el('span', 'cx-r', rot)); p.split('-').forEach(function (n, j) { var h = el('span', 'cx-h' + (+n ? ' on' : '')); h.appendChild(ico(['sol', 'meiodia', 'lua'][j])); h.appendChild(document.createTextNode(n)); h.title = ['Manhã', 'Almoço', 'Noite'][j] + ': ' + n; l.appendChild(h); }); b.appendChild(l); }
      if (pos && toma) { linha('Prescrito', pos[1]); linha('Toma', toma[1]); } var resto = m.slice(nome.length).replace(/^[\s,]+/, ''); if (pos && toma) resto = resto.replace(pos[1], '').replace(/(?:o\s+)?(?:paciente\s+)?toma\s+\d(?:-\d){2}/, '').replace(/^[\s,.;]+|[\s,;]+$/g, '').replace(/,\s*,/g, ','); if (resto) b.appendChild(el('span', 'cx-t', resto)); w.appendChild(b);
    });
    return X.meds.length ? w : null;
  }

  /* ---------- Navegação entre telas ---------- */
  var VIEWS = ['inicio', 'consulta', 'treino', 'gerador', 'ficha'];
  function mostra(v) {
    VIEWS.forEach(function (x) { var s = $('v-' + x); if (s) s.hidden = x !== v; });
    document.body.classList.toggle('em-jogo', v === 'consulta' || v === 'treino'); if (v !== 'treino') paraTempo();
    document.querySelectorAll('.nav a[data-v]').forEach(function (a) { a.classList.toggle('on', a.dataset.v === v); if (a.dataset.v === v) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    window.scrollTo(0, 0);
  }
  function rota() {
    var h = location.hash.replace(/^#/, ''), m;
    if ((m = /^caso=(.+)$/.exec(h)) || (m = /^gerador\/caso=(.+)$/.exec(h))) { var c = lerCodigo(m[1]); mostra('gerador'); if (c) { GER.caso = c; desenhaGerador(); } return; }
    if ((m = /^consulta=(.+)$/.exec(h))) { var cc = lerCodigo(m[1]); mostra('consulta'); if (cc && (!CS || codigo(CS.caso) !== m[1])) iniciaConsulta(cc); else if (!CS) iniciaConsulta(null); return; }
    if (h === 'consulta') { mostra('consulta'); if (!CS) iniciaConsulta(null); return; }
    if (h === 'treino') { mostra('treino'); if (!TR.q) novaQuestao(); return; }
    if (h === 'gerador') { mostra('gerador'); if (!GER.caso) { GER.caso = novoCaso({}); desenhaGerador(); } return; }
    if (h === 'ficha') { mostra('ficha'); return; }
    mostra('inicio'); painel();
  }
  window.addEventListener('hashchange', rota);

  /* ---------- Painel de progresso (início) ---------- */
  function painel() {
    var b = $('painel'); if (!b) return; b.textContent = '';
    [['Experiência', E.xp + ' XP'], ['Nível', NIVEIS[nivel(E.xp)][1]], ['Consultas', String(E.consultas)], ['Acertos no treino', E.quiz.acertos + '/' + E.quiz.feitos]].forEach(function (x) { var d = el('div', 'stat'); d.appendChild(el('span', null, x[0])); d.appendChild(el('strong', null, x[1])); b.appendChild(d); });
    var nv = nivel(E.xp), prox = NIVEIS[nv + 1], nb = $('nivelBarra');
    if (!nb) { nb = el('div', 'nivel-barra'); nb.id = 'nivelBarra'; b.parentNode.insertBefore(nb, b.nextSibling); }
    nb.textContent = ''; var tx = el('p', 'nb-t'); tx.appendChild(ico('nivel'));
    tx.appendChild(document.createTextNode(prox ? 'Faltam ' + (prox[0] - E.xp) + ' XP para ' + prox[1] : 'Nível máximo alcançado'));
    nb.appendChild(tx); var br = el('div', 'nb-b'), fi = el('span'); fi.style.width = (prox ? 100 * (E.xp - NIVEIS[nv][0]) / (prox[0] - NIVEIS[nv][0]) : 100) + '%'; br.appendChild(fi); nb.appendChild(br);
    nb.appendChild(el('p', 'nb-c', E.conq.length + ' de ' + Object.keys(CONQ).length + ' conquistas'));
    var cq = $('conquistas'); cq.textContent = '';
    Object.keys(CONQ).forEach(function (id) { var c = CONQ[id], ok = E.conq.indexOf(id) >= 0, d = el('div', 'conq' + (ok ? ' tem' : '')); d.tabIndex = 0; var ci = el('span', 'conq-i'); ci.appendChild(ARTE.medalha(c[3] || 'bronze', ICO[ok ? c[0] : 'cadeado'], ok)); d.appendChild(ci); d.appendChild(el('strong', null, c[1])); d.appendChild(el('small', null, c[2])); cq.appendChild(d); });
    var mais = $('btMedalhas'); if (!mais) { mais = el('button', 'btn small'); mais.type = 'button'; mais.id = 'btMedalhas'; mais.addEventListener('click', function () { var t = cq.classList.toggle('todas'); mais.textContent = t ? 'Mostrar menos' : 'Ver todas as medalhas'; mais.setAttribute('aria-expanded', String(t)); }); cq.insertAdjacentElement('afterend', mais); mais.textContent = 'Ver todas as medalhas'; mais.setAttribute('aria-expanded', 'false'); }
    [].slice.call(cq.querySelectorAll('.tem')).reverse().forEach(function (x) { cq.insertBefore(x, cq.firstChild); });
    J.painel(); cenaInicio();
  }

  /* cena da página inicial: a farmácia-escola com quem está esperando */
  function cenaInicio() {
    var b = $('inCena'); if (!b) return; b.textContent = ''; b.insertAdjacentHTML('beforeend', ARTE.sala());
    var L = el('div', 'in-gente'), a = el('div', 'in-p eu'); a.appendChild(J.meu('acena')); L.appendChild(a);
    embaralha([0, 199, 201, 203, 206, 207, 202, 4, 14]).slice(0, 2).forEach(function (i, k) { var x = el('div', 'in-p p' + k); x.appendChild(retrato({ perfil: i })); L.appendChild(x); }); b.appendChild(L); b.insertAdjacentHTML('beforeend', ARTE.mesa());
    var bl = el('p', 'in-balao', E.consultas ? 'Que bom ver você de novo. Quem vamos atender hoje?' : 'Oi! Eu sou o seu personagem. Vamos atender o primeiro paciente?'); b.appendChild(bl);
  }

  /* ---------- Consulta guiada ---------- */
  var CS = null;
  var API = { E: function () { return E; }, el: el, ico: ico, SOM: SOM, salvar: salvar, ganhaXp: ganhaXp, conquista: conquista, toast: toast, NIVEIS: NIVEIS, nivel: nivel, NOME_PF: NOME_PF, codigo: codigo, gabarito: gabarito, contexto: contexto, confete: confete,
    novaConsulta: function () { iniciaConsulta(null); }, atualiza: function () { painel(); if (CS && $('csEu').firstChild) monta(); }, linkCaso: function () { var c = !$('v-gerador').hidden && GER.caso ? GER.caso : (CS ? CS.caso : novoCaso({})); return location.origin + location.pathname + '#consulta=' + codigo(c); } };
  var J = GP_JORNADA(API), TU = GP_TURMA(API);
  var PASSOS = [['anamnese', 'Anamnese'], ['parametros', 'Parâmetros'], ['queixa', 'Queixa'], ['problemas', 'Problemas'], ['plano', 'Plano'], ['fim', 'Resultado']];
  var PERG = [
    { id: 'q', t: 'O que traz você aqui hoje?', tipo: 'aberta', dica: 'Pergunta aberta: deixa o paciente contar a queixa principal com as próprias palavras.' },
    { id: 'p', t: 'Me conte um pouco sobre você: idade, trabalho, rotina, hábitos.', tipo: 'aberta', dica: 'Perfil e história social (álcool, tabaco, atividade física, alimentação).' },
    { id: 'h', t: 'Quais problemas de saúde você tem?', tipo: 'aberta', dica: 'História médica pregressa (HMP).' },
    { id: 'm', t: 'Quais medicamentos você usa e como toma cada um?', tipo: 'aberta', dica: 'Farmacoterapia atual: o que foi prescrito e como é realmente usado.' },
    { id: 'x', t: 'Você tem exames ou medidas recentes?', tipo: 'aberta', dica: 'Exames laboratoriais e aferições.' },
    { id: 'e', t: 'Como você se sente em relação aos seus medicamentos?', tipo: 'aberta', dica: 'Experiência com a medicação: crenças, medos, dificuldades.' },
    { id: 'o', t: 'Tem alergias? Doenças na família? Onde guarda os medicamentos?', tipo: 'aberta', dica: 'Alergias, história familiar e armazenamento.' },
    { id: 'i', t: 'Você toma tudo certinho, né?', tipo: 'indutora', dica: 'Pergunta indutora: sugere a resposta e esconde problemas de adesão. Prefira perguntas abertas.' }
  ];
  function iniciaConsulta(caso) {
    caso = caso || novoCaso(filtrosConsulta()) || novoCaso({});
    CS = { caso: caso, passo: 0, perg: [], pts: { anamnese: 0, parametros: 0, queixa: 0, problemas: 0, plano: 0 }, max: { anamnese: 20, parametros: 20, queixa: 15, problemas: 30, plano: 15 },
      gab: gabarito(caso), respostas: {}, marcados: {}, plano: {}, imc: null, achados: [], conf: 50, chamado: !!CS && CS.chamado && CS.caso === caso };
    ptsMostrado = 0; if ($('csPts')) $('csPts').textContent = '0'; confia(0);
    history.replaceState(null, '', '#consulta=' + codigo(caso));
    desenhaConsulta();
  }
  function filtrosConsulta() { return { sexo: $('cfSexo') ? $('cfSexo').value : '', idade: $('cfIdade') ? $('cfIdade').value : '', cron: $('cfCron') ? $('cfCron').value : '' }; }
  function cabecalhoPaciente() {
    var X = contexto(CS.caso), box = $('csPac'); box.textContent = '';
    var av = $('csAvatar');
    if (CS.avatarDe !== CS) { CS.avatarDe = CS; av.textContent = ''; av.appendChild(retrato(CS.caso)); monta(); av.classList.remove('entra', 'pula', 'treme'); void av.offsetWidth; av.classList.add('entra'); confia(0); }
    var d = el('div'); d.appendChild(el('p', 'pac-nome', X.p.nome)); d.appendChild(el('p', 'pac-sub', (X.p.idade ? X.p.idade + ' anos · ' : '') + (X.p.sexo === 'F' ? 'feminino' : (X.p.sexo === 'M' ? 'masculino' : ''))));
    var cod = el('p', 'pac-cod'); cod.appendChild(document.createTextNode('Caso ' + codigo(CS.caso) + ' · ')); var lk = el('button', 'link', 'copiar link para a turma'); lk.type = 'button';
    lk.addEventListener('click', function () { copiar(location.origin + location.pathname + '#consulta=' + codigo(CS.caso), 'Link copiado. Quem abrir atende o mesmo paciente.'); });
    cod.appendChild(lk); d.appendChild(cod); box.appendChild(d);
  }
  function monta() { var s = $('csSala'), e = $('csEu'); if (!s.firstChild) { s.innerHTML = ARTE.sala(); $('csMesa').innerHTML = ARTE.mesa(); } e.textContent = ''; e.appendChild(J.meu()); }
  function prontuario() {
    var b = $('csPront'); b.textContent = '';
    if (!CS.achados.length) { b.appendChild(el('p', 'muted', 'As informações que você coletar aparecem aqui.')); return; }
    CS.achados.forEach(function (a) { var s = el('div', 'pr-item'); s.appendChild(el('p', 'pr-t', a.t)); var x = el('div', 'pr-x'); a.linhas.forEach(function (l) { x.appendChild(el(l.lista ? 'li' : 'p', null, l.t)); }); s.appendChild(x); b.appendChild(s); });
  }
  function anota(t, linhas) { if (!CS.achados.some(function (a) { return a.t === t; })) CS.achados.push({ t: t, linhas: linhas }); prontuario(); }
  function stepper() {
    var b = $('csPassos'); b.textContent = '';
    var fimC = CS.chamado && CS.passo >= PASSOS.length - 1; b.classList.toggle('concluida', fimC); var pv = document.querySelector('#v-consulta .placar-vivo'); if (pv) pv.classList.toggle('final', fimC);
    PASSOS.forEach(function (p, i) { var ok = i < CS.passo || fimC; var li = el('li', ok ? 'feito' : (i === CS.passo ? 'atual' : '')); var nn = el('span', 'n', ok ? '' : String(i + 1)); if (ok) nn.appendChild(ico('check')); li.appendChild(nn); li.appendChild(el('span', 't', p[1])); if (i === CS.passo) li.setAttribute('aria-current', 'step'); b.appendChild(li); });
    var tot = Object.keys(CS.pts).reduce(function (n, k) { return n + CS.pts[k]; }, 0);
    contaAte(tot);
  }
  var SENHA = 1 + Math.floor(Math.random() * 40);
  function chamada(a) {
    var X = contexto(CS.caso), av = $('csAvatar'); monta(); cena(); av.textContent = ''; CS.avatarDe = null; $('csFala').textContent = ''; $('csPac').textContent = ''; if ($('csDica')) $('csDica').textContent = ''; $('csPac').appendChild(el('p', 'pac-vazio', 'Sala de espera: 1 paciente aguardando atendimento.'));
    var c = el('div', 'chamada');
    var fl = el('div', 'espera'), pq = el('div', 'esp-p um'); pq.appendChild(retrato(CS.caso)); fl.appendChild(pq); embaralha([1, 9, 21, 33, 55, 200, 204]).slice(0, 2).forEach(function (i) { var x = el('div', 'esp-p'); x.appendChild(retrato({ perfil: i })); fl.appendChild(x); }); c.appendChild(fl);
    var pn = el('div', 'painel-senha'); pn.appendChild(el('span', 'ps-rot', 'Senha')); pn.appendChild(el('strong', 'ps-num', 'F' + String(SENHA).padStart(3, '0'))); pn.appendChild(el('span', 'ps-rot', 'Consultório farmacêutico')); c.appendChild(pn);
    c.appendChild(el('h2', 'cs-h', 'Próximo paciente na sala de espera'));
    c.appendChild(el('p', 'cs-sub', X.p.nome + (X.p.idade ? ', ' + X.p.idade + ' anos' : '') + '. Você vai conduzir a consulta em 5 etapas: anamnese, parâmetros, queixa, problemas da farmacoterapia e plano de cuidado. A confiança do paciente sobe com escuta ativa e boas decisões.'));
    var b = el('button', 'btn prim grande', 'Chamar paciente'); b.type = 'button'; b.id = 'btChamar';
    b.addEventListener('click', function () { SENHA++; CS.chamado = true; SOM.campainha(); desenhaConsulta(); if (matchMedia('(max-width: 1099px)').matches) $('v-consulta').scrollIntoView({ block: 'start' }); });
    var w = el('div', 'acoes'); w.appendChild(b); c.appendChild(w); a.appendChild(c);
    setTimeout(function () { b.focus({ preventScroll: true }); }, 50);
  }
  function cena() { var c = document.querySelector('.cena'); c.dataset.passo = CS.chamado ? CS.passo : 'espera'; c.classList.toggle('conversa', CS.passo === 0 && CS.perg.length > 0); }
  function mostraFx(on) { ARTE.mostraSintoma(pers(), on ? ARTE.sintoma(D.queixa[CS.caso.queixa].t) : ''); }
  var FALA = {
    1: 'Trouxe meus exames e as medidas que fiz. Está tudo bem com eles?',
    3: 'Tem alguma coisa errada com os meus remédios?',
    4: 'E agora, o que eu faço?'
  };
  var DICA = ['Comece com perguntas abertas e deixe o paciente contar a história com as próprias palavras antes de investigar detalhes.',
    'Compare cada medida com a meta deste paciente, não só com o valor de referência: metas mudam com a idade e as comorbidades.',
    'Antes de indicar qualquer coisa, procure sinais de alarme que exigem encaminhamento.',
    'Percorra a ficha grupo por grupo e confira cada medicamento no prontuário ao lado.',
    'Cada problema essencial precisa de ao menos uma intervenção. Pense em quem deve agir: o paciente, o prescritor ou você.',
    'O registro SOAP é o que fica no prontuário. Revise antes de copiar.'];
  function dica() { var d = $('csDica'); if (!d) return; d.textContent = ''; if (!CS.chamado) return; d.appendChild(el('strong', null, 'Dica de semiologia')); d.appendChild(document.createTextNode(DICA[CS.passo])); }
  function saudacao() { var h = new Date().getHours(); return h < 12 ? 'Bom dia' : (h < 18 ? 'Boa tarde' : 'Boa noite'); }
  function falaEtapa() {
    cena(); mostraFx(CS.passo === 2 || (CS.passo === 0 && CS.perg.indexOf('q') >= 0)); if (CS.passo === 0 && !CS.perg.length) { gesto('csEu', 'acena', 2200); gesto('csAvatar', 'acena', 2200); }
    var X = contexto(CS.caso), t = FALA[CS.passo];
    if (CS.passo === 0 && !CS.perg.length) t = saudacao() + '! Pode me chamar de ' + X.p.primeiro + '.';
    if (CS.passo === 2) t = curto(D.queixa[CS.caso.queixa].t);
    if (CS.passo === 5) t = CS.conf >= 75 ? 'Muito obrigado! Agora entendi direitinho como cuidar dos meus remédios.' : (CS.conf >= 45 ? 'Obrigado. Vou tentar seguir o que combinamos.' : 'Hum... ainda fiquei com algumas dúvidas.');
    if (t) fala(t);
  }
  function curto(t) { t = String(t); return t.length > 190 ? t.slice(0, 185).replace(/\s+\S*$/, '') + '…' : t; }
  var falaT = null;
  function fala(t) {
    var b = $('csFala'); if (!b) return; clearInterval(falaT); b.textContent = '';
    b.appendChild(el('span', 'quem', contexto(CS.caso).p.primeiro)); var p = el('p'); b.appendChild(p);
    b.classList.remove('entra'); void b.offsetWidth; b.classList.add('entra');
    if (calmo || document.body.classList.contains('proj')) { p.textContent = t; return; }
    var fv = pers(); if (fv) fv.classList.add('falando');
    var i = 0; falaT = setInterval(function () { i += 2; p.textContent = t.slice(0, i); if (i % 8 === 0) SOM.tique(); if (i >= t.length) { p.textContent = t; clearInterval(falaT); if (fv) fv.classList.remove('falando'); } }, 22);
  }
  function confia(d) {
    if (!CS) return; CS.conf = Math.max(0, Math.min(100, (CS.conf == null ? 50 : CS.conf) + d));
    var v = $('csConf'); if (!v) return; v.style.width = CS.conf + '%'; v.className = CS.conf >= 70 ? 'alta' : (CS.conf >= 40 ? 'media' : 'baixa'); $('csConfV').textContent = CS.conf;
    if (d) { humor(d > 0 ? 'feliz' : 'triste', 1800); var f = el('span', 'conf-delta ' + (d > 0 ? 'mais' : 'menos'), (d > 0 ? '+' : '') + d); v.parentNode.parentNode.appendChild(f); setTimeout(function () { f.remove(); }, 1400); }
  }
  var REACAO = { ok: ['Que bom, agora ficou claro.', 'Nossa, ninguém tinha me explicado isso.', 'Entendi! Faz sentido.'], nao: ['Hum... será que é isso mesmo?', 'Não entendi muito bem.', 'Fiquei na dúvida agora.'] };
  function reage(ok) { gesto('csEu', 'assente'); if (ok) gesto('csAvatar', 'assente'); TU.premia($('csArea')); confia(ok ? 8 : -6); var L = REACAO[ok ? 'ok' : 'nao']; setTimeout(function () { fala(L[Math.floor(Math.random() * L.length)]); }, 250); }
  var ptsMostrado = 0, ptsT = null;
  function contaAte(n) {
    var o = $('csPts'); if (!o) return; var de = ptsMostrado; ptsMostrado = n; clearInterval(ptsT);
    if (n > de && !calmo) { var pp = el('span', 'pv-pop', '+' + (n - de)); o.parentNode.appendChild(pp); setTimeout(function () { pp.remove(); }, 1300); o.parentNode.classList.remove('brilha'); void o.offsetWidth; o.parentNode.classList.add('brilha'); SOM.moeda(); }
    if (calmo || n <= de) { o.textContent = n; return; }
    var x = de; ptsT = setInterval(function () { x++; o.textContent = x; if (x >= n) clearInterval(ptsT); }, 28);
  }
  function confete() {
    if (calmo) return; var box = el('div', 'confete'); box.setAttribute('aria-hidden', 'true'); var cores = ['#0f5c4c', '#c4452f', '#d99a1e', '#2f5d8a', '#1b2433'];
    for (var i = 0; i < 70; i++) { var c = el('i'); c.style.left = (Math.random() * 100) + '%'; c.style.background = cores[i % 5]; c.style.animationDelay = (Math.random() * 0.6) + 's'; c.style.animationDuration = (1.8 + Math.random() * 1.4) + 's'; c.style.transform = 'rotate(' + (Math.random() * 360) + 'deg)'; box.appendChild(c); }
    document.body.appendChild(box); setTimeout(function () { box.remove(); }, 3600);
  }
  function desenhaConsulta() {
    if (!CS.chamado) { stepper(); var a0 = $('csArea'); a0.textContent = ''; chamada(a0); return; }
    cabecalhoPaciente(); prontuario(); stepper();
    var pd = document.querySelector('.pront details'); if (pd && matchMedia('(max-width: 980px)').matches && CS.passo === 0 && !CS.perg.length) pd.open = false;
    var a = $('csArea'); a.textContent = '';
    a.classList.remove('entra'); void a.offsetWidth; a.classList.add('entra');
    [passoAnamnese, passoParametros, passoQueixa, passoProblemas, passoPlano, passoFim][CS.passo](a);
    falaEtapa(); dica();
    a.focus({ preventScroll: true });
  }
  function avancar() { SOM.clique(); CS.passo++; desenhaConsulta(); var h = document.querySelector('#v-consulta .jogo-hud'); if (h && h.getBoundingClientRect().top < 0) h.scrollIntoView({ behavior: calmo ? 'auto' : 'smooth', block: 'start' }); }
  function titulo(a, t, sub) { a.appendChild(el('h2', 'cs-h', t)); if (sub) a.appendChild(el('p', 'cs-sub', sub)); }
  function botaoAvancar(a, txt, fn) { var b = el('button', 'btn prim grande', txt || 'Próxima etapa →'); b.type = 'button'; b.addEventListener('click', fn || avancar); var w = el('div', 'acoes'); w.appendChild(b); a.appendChild(w); return b; }
  function revelar(a, fn) { if (!document.body.classList.contains('proj')) return; var b = el('button', 'btn ghost', 'Revelar resposta'); b.type = 'button'; b.addEventListener('click', function () { fn(); b.remove(); }); a.appendChild(b); }

  function falas(id) {
    var c = CS.caso, X = contexto(c), r = [];
    if (id === 'q') r.push({ t: D.queixa[c.queixa].t });
    if (id === 'p') r.push({ t: D.perfil[c.perfil].t });
    if (id === 'h') { r.push({ t: 'Problemas de saúde: ' + (X.pt.hmp || 'não relata') + '.' }); X.pt.infos.forEach(function (x) { r.push({ t: x }); }); }
    if (id === 'm') X.pt.grupos.forEach(function (g) { r.push({ t: g.titulo + ':' }); g.itens.forEach(function (x) { r.push({ t: x, lista: true }); }); });
    if (id === 'x') r.push({ t: X.pt.exames || 'Não tem exames recentes.' });
    if (id === 'e') { r.push({ t: D.experiencia[c.experiencia].t }); X.pt.perguntas.forEach(function (x) { r.push({ t: 'Pergunta: ' + x }); }); }
    if (id === 'o') r.push({ t: D.outros[c.outros].t });
    if (id === 'i') r.push({ t: '"Sim, tomo tudo certinho!"' });
    return r;
  }
  var ROT_ACHADO = { q: 'Queixa principal', p: 'Perfil e hábitos', h: 'História médica', m: 'Medicamentos', x: 'Exames', e: 'Experiência com a medicação', o: 'Alergias, família e armazenamento' };
  function passoAnamnese(a) {
    var X = contexto(CS.caso);
    titulo(a, 'Etapa 1 · Anamnese', 'Converse com ' + X.p.primeiro + '. Escolha as perguntas na ordem que faria em um atendimento real. Abrir com uma pergunta aberta sobre a queixa vale bônus.');
    var chat = el('div', 'chat'); chat.setAttribute('aria-live', 'polite'); a.appendChild(chat);
    var bv = el('div', 'msg paciente'); bv.appendChild(el('span', 'quem', X.p.primeiro)); bv.appendChild(el('p', null, saudacao() + '! Pode me chamar de ' + X.p.primeiro + '.')); chat.appendChild(bv);
    var g = el('div', 'perguntas'); a.appendChild(g);
    var fim;
    function pergunta(q, bt) {
      bt.disabled = true; bt.classList.add('usada'); CS.perg.push(q.id); SOM.clique();
      var me = el('div', 'msg far'); me.appendChild(el('span', 'quem', 'Farmacêutico(a)')); me.appendChild(el('p', null, q.t)); chat.appendChild(me);
      var re = el('div', 'msg paciente'), fs = falas(q.id), ul = null; re.appendChild(el('span', 'quem', X.p.primeiro));
      fs.forEach(function (f) { if (f.lista) { if (!ul) { ul = el('ul'); re.appendChild(ul); } ul.appendChild(el('li', null, f.t)); } else { ul = null; re.appendChild(el('p', null, f.t)); } });
      chat.appendChild(re); gesto('csEu', 'falando', 900); gesto('csAvatar', 'assente', 1400); if (q.id === 'm') { var sc = sacola(CS.caso); if (sc) { re.querySelectorAll('ul').forEach(function (u) { u.remove(); }); re.appendChild(sc); } } if (q.id === 'q') mostraFx(true); cena();
      if (q.tipo === 'indutora') { var n = el('div', 'nota alerta'); n.textContent = 'Atenção: ' + q.dica; chat.appendChild(n); SOM.erro(); confia(-12); fala('Ah... tomo sim, claro.'); }
      else { anota(ROT_ACHADO[q.id], fs); confia(q.id === 'q' && CS.perg.length === 1 ? 8 : 3); fala(q.id === 'm' && sacola(CS.caso) ? 'Trouxe tudo na sacola, olha só.' : curto(fs.map(function (f) { return f.t; }).join(' '))); }
      re.scrollIntoView({ behavior: calmo ? 'auto' : 'smooth', block: 'nearest' });
      if (PERG.filter(function (x) { return x.tipo === 'aberta'; }).every(function (x) { return CS.perg.indexOf(x.id) >= 0; })) fim.textContent = 'Encerrar a anamnese →';
    }
    embaralha(PERG).forEach(function (q) { var b = el('button', 'perg', q.t); b.type = 'button'; b.addEventListener('click', function () { pergunta(q, b); }); g.appendChild(b); });
    fim = botaoAvancar(a, 'Encerrar a anamnese (faltam perguntas) →', function () {
      var abertas = PERG.filter(function (x) { return x.tipo === 'aberta'; }), feitas = abertas.filter(function (x) { return CS.perg.indexOf(x.id) >= 0; });
      var pts = Math.round(16 * feitas.length / abertas.length) + (CS.perg[0] === 'q' ? 4 : 0) - (CS.perg.indexOf('i') >= 0 ? 3 : 0);
      CS.pts.anamnese = Math.max(0, Math.min(20, pts));
      var faltou = abertas.filter(function (x) { return CS.perg.indexOf(x.id) < 0; });
      faltou.forEach(function (q) { anota(ROT_ACHADO[q.id] + ' (não perguntado)', falas(q.id)); });
      if (feitas.length === abertas.length && CS.perg[0] === 'q') conquista('escuta');
      if (CS.perg[0] === 'q') J.evento('abertura');
      a.textContent = ''; titulo(a, 'Etapa 1 · Anamnese concluída', '');
      var r = el('div', 'veredito ' + (faltou.length ? 'meio' : 'ok'));
      r.appendChild(el('strong', null, CS.pts.anamnese + ' de 20 pontos'));
      r.appendChild(el('p', null, CS.perg[0] === 'q' ? 'Você abriu com a queixa principal, como recomenda a semiologia: o paciente fala primeiro.' : 'Dica: comece pela queixa principal com uma pergunta aberta.'));
      if (faltou.length) r.appendChild(el('p', null, 'Ficou de fora: ' + faltou.map(function (q) { return q.dica.split(':')[0].toLowerCase(); }).join('; ') + '. As respostas foram anexadas ao prontuário para você seguir, mas numa consulta real essa informação se perderia.'));
      if (CS.perg.indexOf('i') >= 0) r.appendChild(el('p', null, 'A pergunta "Você toma tudo certinho, né?" é indutora e custou 3 pontos.'));
      a.appendChild(r); (CS.pts.anamnese >= 16 ? SOM.ok : SOM.erro)(); reage(CS.pts.anamnese >= 16); stepper(); botaoAvancar(a);
    });
  }

  function opcoesGrupo(nomeGrupo, opcoes, onPick) {
    var g = el('div', 'opcoes'); g.setAttribute('role', 'radiogroup');
    opcoes.forEach(function (o) { var b = el('button', 'opc', o[1]); b.type = 'button'; b.dataset.v = o[0]; b.setAttribute('role', 'radio'); b.setAttribute('aria-checked', 'false');
      b.addEventListener('click', function () { if (g.dataset.fim) return; Array.prototype.forEach.call(g.children, function (x) { x.classList.remove('sel'); x.setAttribute('aria-checked', 'false'); }); b.classList.add('sel'); b.setAttribute('aria-checked', 'true'); onPick(o[0]); SOM.clique(); });
      g.appendChild(b); });
    g.setAttribute('aria-label', nomeGrupo);
    return g;
  }
  function marca(g, certa, escolhida) { g.dataset.fim = '1'; Array.prototype.forEach.call(g.children, function (x) { x.disabled = true; if (x.dataset.v === certa) x.classList.add('certa'); else if (x.dataset.v === escolhida) x.classList.add('errada'); }); }

  function passoParametros(a) {
    var X = contexto(CS.caso), L = parametros(CS.caso), im = imcDe(X.p), resp = {};
    titulo(a, 'Etapa 2 · Parâmetros clínicos', 'Propedêutica: interprete cada medida em relação à meta terapêutica de ' + X.p.primeiro + '.');
    var lista = el('div', 'params'); a.appendChild(lista);
    var itens = [];
    if (im) {
      var c = el('div', 'param com-med'); c.appendChild(ARTE.medidor('imc', String(X.p.peso).replace('.', ',') + ' kg')); c.appendChild(el('p', 'param-t', 'Índice de massa corporal'));
      c.appendChild(el('p', 'param-v', 'Peso ' + String(X.p.peso).replace('.', ',') + ' kg · altura ' + String(X.p.altura).replace('.', ',') + ' m'));
      var lab = el('label', 'calc'); lab.appendChild(el('span', null, 'Calcule o IMC (kg/m²): '));
      var inp = el('input'); inp.type = 'text'; inp.inputMode = 'decimal'; inp.placeholder = 'ex.: 24,5'; inp.setAttribute('aria-label', 'Valor do IMC'); lab.appendChild(inp); c.appendChild(lab);
      var g = opcoesGrupo('Classificação do IMC', im.opcoes.map(function (o) { return [o, o]; }), function (v) { resp.imc = v; }); c.appendChild(g); lista.appendChild(c);
      itens.push({ tipo: 'imc', c: c, g: g, inp: inp });
    }
    L.forEach(function (p) {
      var c = el('div', 'param com-med'); c.appendChild(ARTE.medidor(p.id, p.id === 'cv' ? '-' : p.val)); c.appendChild(el('p', 'param-t', p.rot)); c.appendChild(el('p', 'param-v', p.val));
      var g = opcoesGrupo(p.rot, [['abaixo', 'Abaixo do esperado'], ['meta', 'Na meta'], ['acima', 'Acima da meta']], function (v) { resp[p.id] = v; });
      c.appendChild(g); lista.appendChild(c); itens.push({ tipo: 'p', p: p, c: c, g: g });
    });
    if (!itens.length) { a.appendChild(el('p', 'nota', 'Este paciente não trouxe exames nem medidas. Anote no plano a necessidade de monitoramento.')); CS.pts.parametros = CS.max.parametros; botaoAvancar(a); return; }
    var b = botaoAvancar(a, 'Conferir →', function () {
      var ok = 0;
      itens.forEach(function (it) {
        var fb = el('p', 'fb');
        if (it.tipo === 'imc') {
          var v = parseFloat(String(it.inp.value).replace(',', '.')), contaOk = Math.abs(v - im.v) <= 0.3, clOk = resp.imc === im.cl;
          ok += (contaOk ? 0.5 : 0) + (clOk ? 0.5 : 0); it.inp.disabled = true; marca(it.g, im.cl, resp.imc);
          fb.textContent = 'IMC = ' + String(X.p.peso).replace('.', ',') + ' ÷ (' + String(X.p.altura).replace('.', ',') + ')² = ' + im.v.toFixed(1).replace('.', ',') + ' kg/m², ' + im.cl.toLowerCase() + '. ' + im.ref; fb.insertBefore(ico(contaOk ? 'check' : 'xis'), fb.firstChild); fb.classList.add(contaOk ? 'ok' : 'nao');
          if (contaOk && clOk) conquista('calculo');
        } else {
          var certo = resp[it.p.id] === it.p.cls; ok += certo ? 1 : 0; marca(it.g, it.p.cls, resp[it.p.id]);
          fb.textContent = it.p.meta + '. ' + (it.p.exp || ''); fb.insertBefore(ico(certo ? 'check' : 'xis'), fb.firstChild); fb.classList.add(certo ? 'ok' : 'nao');
        }
        if (it.tipo !== 'imc') { var rg = el('div', 'regua ' + it.p.cls); rg.setAttribute('aria-hidden', 'true'); ['Abaixo', 'Meta', 'Acima'].forEach(function (z) { rg.appendChild(el('span', null, z)); }); rg.appendChild(el('i')); it.c.appendChild(rg); }
        it.c.appendChild(fb);
      });
      CS.pts.parametros = Math.round(CS.max.parametros * ok / itens.length);
      anota('Parâmetros', L.map(function (p) { return { t: p.rot + ': ' + p.val + ' (' + { abaixo: 'abaixo do esperado', meta: 'na meta', acima: 'acima da meta' }[p.cls] + ')' }; }).concat(im ? [{ t: 'IMC: ' + im.v.toFixed(1).replace('.', ',') + ' kg/m² (' + im.cl.toLowerCase() + ')' }] : []));
      (ok / itens.length >= 0.7 ? SOM.ok : SOM.erro)(); reage(ok / itens.length >= 0.7); stepper();
      b.textContent = 'Próxima etapa →'; b.onclick = null; var nb = b.cloneNode(true); b.parentNode.replaceChild(nb, b); nb.addEventListener('click', avancar);
    });
    TU.umPorVez(lista, 'Medida');
    revelar(a, function () { itens.forEach(function (it) { if (it.tipo === 'imc') { marca(it.g, im.cl); it.inp.value = im.v.toFixed(1).replace('.', ','); } else marca(it.g, it.p.cls); }); });
  }

  function passoQueixa(a) {
    var X = contexto(CS.caso), cd = conduta(CS.caso), cu = cuidados(CS.caso), esc = null, marcados = {};
    titulo(a, 'Etapa 3 · Queixa principal', 'Decida a conduta para ' + X.p.primeiro + ', considerando a queixa e os parâmetros já avaliados, e marque os cuidados que o restante do caso exige.');
    var qx = el('blockquote', 'queixa'); qx.textContent = D.queixa[CS.caso.queixa].t; a.appendChild(qx);
    a.appendChild(el('h3', 'cs-h3', 'Conduta'));
    var g = opcoesGrupo('Conduta', [['f', 'Manejar na farmácia'], ['e', 'Encaminhar'], ['u', 'Encaminhar com urgência']], function (v) { esc = v; }); a.appendChild(g);
    a.appendChild(el('h3', 'cs-h3', 'Cuidados na escolha do tratamento'));
    var ck = el('div', 'checks'); a.appendChild(ck);
    var opc = CUIDADOS_TODOS.slice(); opc.push(['nenhum', 'Nenhum cuidado especial além do habitual.']);
    opc.forEach(function (o) { var l = el('label', 'chk'), i = el('input'); i.type = 'checkbox'; i.value = o[0]; i.addEventListener('change', function () { marcados[o[0]] = i.checked; }); l.appendChild(i); l.appendChild(el('span', null, o[1])); ck.appendChild(l); });
    var b = botaoAvancar(a, 'Conferir →', function () {
      if (!esc) { toast('alvo', 'Escolha uma conduta', ''); return; }
      marca(g, cd.cod, esc);
      var pc = esc === cd.cod ? 10 : ((esc !== 'f' && cd.cod !== 'f') ? 5 : 0);
      var esper = cu.map(function (x) { return x.id; }); if (!esper.length) esper = ['nenhum'];
      var hits = 0, fp = 0;
      Array.prototype.forEach.call(ck.querySelectorAll('input'), function (i) { i.disabled = true; var deve = esper.indexOf(i.value) >= 0; if (i.checked && deve) { hits++; i.parentNode.classList.add('certa'); } else if (i.checked) { fp++; i.parentNode.classList.add('errada'); } else if (deve) i.parentNode.classList.add('faltou'); });
      var pcu = Math.max(0, Math.round(5 * hits / esper.length) - fp);
      CS.pts.queixa = Math.min(15, pc + pcu);
      var r = el('div', 'veredito ' + (CS.pts.queixa >= 12 ? 'ok' : 'meio'));
      r.appendChild(el('strong', null, CS.pts.queixa + ' de 15 pontos'));
      r.appendChild(el('p', null, 'Conduta esperada: ' + { f: 'manejo na farmácia', e: 'encaminhar', u: 'encaminhar com urgência' }[cd.cod] + '. ' + cd.motivo));
      if (cd.cuidado) r.appendChild(el('p', null, cd.cuidado));
      if (cu.length) r.appendChild(el('p', null, 'Cuidados para este paciente: ' + cu.map(function (x) { return x.t; }).join(' ')));
      a.insertBefore(r, b.parentNode);
      if (cd.cod === 'u' && esc === 'u') conquista('alarme');
      anota('Conduta', [{ t: { f: 'Manejo na farmácia', e: 'Encaminhamento', u: 'Encaminhamento urgente' }[cd.cod] + '. ' + cd.motivo }]);
      (CS.pts.queixa >= 12 ? SOM.ok : SOM.erro)(); reage(CS.pts.queixa >= 12); stepper();
      var nb = el('button', 'btn prim grande', 'Próxima etapa →'); nb.type = 'button'; nb.addEventListener('click', avancar); b.parentNode.replaceChild(nb, b);
    });
    revelar(a, function () { marca(g, cd.cod); var esper = cu.map(function (x) { return x.id; }); Array.prototype.forEach.call(ck.querySelectorAll('input'), function (i) { if (esper.indexOf(i.value) >= 0) i.parentNode.classList.add('faltou'); }); });
  }

  function passoProblemas(a) {
    var X = contexto(CS.caso), esp = codigosEsperados(CS.gab);
    titulo(a, 'Etapa 4 · Problemas da farmacoterapia', 'Percorra a ficha e marque todos os problemas que encontrou no caso de ' + X.p.primeiro + '. Use o prontuário ao lado.');
    var sc = sacola(CS.caso); if (sc) { var sd = el('details', 'sac-d'); sd.open = !TU.ativo(); sd.appendChild(el('summary', null, 'Sacola de medicamentos')); sd.appendChild(sc); a.appendChild(sd); }
    var fichas = el('div', 'ficha'); a.appendChild(fichas);
    var abertos = 0;
    G.grupos.forEach(function (gr) {
      var d = el('details', 'grupo'); if (abertos++ < 2) d.open = true;
      var sm = el('summary'); sm.appendChild(el('span', null, gr[1])); var ct = el('span', 'cont', ''); sm.appendChild(ct); d.appendChild(sm);
      gr[2].forEach(function (it) {
        var l = el('label', 'chk'), i = el('input'); i.type = 'checkbox'; i.value = it[0];
        i.addEventListener('change', function () { CS.marcados[it[0]] = i.checked; var n = d.querySelectorAll('input:checked').length; ct.textContent = n ? n + ' marcado' + (n > 1 ? 's' : '') : ''; if (i.checked) SOM.clique(); });
        l.appendChild(i); l.appendChild(el('span', null, it[1])); d.appendChild(l);
      });
      fichas.appendChild(d);
    });
    var b = botaoAvancar(a, 'Conferir →', function () {
      var essT = 0, essA = 0, ext = 0, fp = 0, res = el('div', 'gab');
      Object.keys(esp).forEach(function (c) { if (esp[c].ess) { essT++; if (CS.marcados[c]) essA++; } else if (CS.marcados[c]) ext++; });
      Object.keys(CS.marcados).forEach(function (c) { if (CS.marcados[c] && !esp[c]) fp++; });
      Array.prototype.forEach.call(fichas.querySelectorAll('input'), function (i) { i.disabled = true; var c = i.value; if (esp[c] && i.checked) i.parentNode.classList.add('certa'); else if (esp[c] && esp[c].ess) i.parentNode.classList.add('faltou'); else if (esp[c]) i.parentNode.classList.add('extra'); else if (i.checked) i.parentNode.classList.add('errada'); });
      fichas.querySelectorAll('details').forEach(function (d) { d.open = !!d.querySelector('.certa,.faltou,.errada,.extra'); });
      CS.pts.problemas = Math.max(0, Math.min(30, Math.round(30 * (essT ? essA / essT : 1)) + 2 * ext - 2 * fp));
      var r = el('div', 'veredito ' + (essA === essT ? 'ok' : 'meio'));
      r.appendChild(el('strong', null, CS.pts.problemas + ' de 30 pontos'));
      r.appendChild(el('p', null, 'Você encontrou ' + essA + ' de ' + essT + ' problemas essenciais' + (ext ? ', mais ' + ext + ' aceito' + (ext > 1 ? 's' : '') + ' como extra' : '') + (fp ? ' e marcou ' + fp + ' não esperado' + (fp > 1 ? 's' : '') + ' neste caso' : '') + '.'));
      if (essT && essA === essT) { conquista('olho'); J.evento('essenciais'); }
      res.appendChild(el('h3', 'cs-h3', 'Gabarito proposto'));
      var leg = el('p', 'muted', 'Verde: você marcou. Laranja: essencial que faltou. Azul: aceito, não obrigatório. Vermelho: não esperado neste caso.'); res.appendChild(leg);
      CS.gab.forEach(function (g) {
        var d = el('div', 'gab-it ' + (CS.marcados[g.c] ? 'achou' : (g.ess ? 'faltou' : 'extra')));
        var h = el('p', 'gab-h'); h.appendChild(el('span', 'tag', g.ess ? 'essencial' : 'aceito')); h.appendChild(document.createTextNode(NOME_PF[g.c] + ' · ' + g.alvo)); d.appendChild(h);
        d.appendChild(el('p', null, g.e)); d.appendChild(el('p', 'origem', g.por && g.por.length ? 'Disparado por: ' + g.por.join(' + ') : 'Onde está no caso: ' + g.origem)); res.appendChild(d);
      });
      a.insertBefore(r, b.parentNode); a.insertBefore(res, b.parentNode);
      if (CS.gab.some(function (g) { return /^cm/.test(g.c) && CS.marcados[g.c]; })) conquista('concilia');
      if (CS.gab.some(function (g) { return /^re[3-8]/.test(g.c) && CS.marcados[g.c]; })) conquista('ram');
      if (CS.gab.some(function (g) { return g.c === 'ql3' && CS.marcados.ql3; })) conquista('armario');
      anota('Problemas da farmacoterapia', CS.gab.filter(function (g) { return g.ess || CS.marcados[g.c]; }).map(function (g) { return { t: NOME_PF[g.c] + ': ' + g.alvo, lista: true }; }));
      (essA === essT ? SOM.ok : SOM.erro)(); reage(essA === essT); stepper();
      var nb = el('button', 'btn prim grande', 'Próxima etapa: plano de cuidado →'); nb.type = 'button'; nb.addEventListener('click', avancar); b.parentNode.replaceChild(nb, b);
    });
    TU.umPorVez(fichas, 'Grupo');
    revelar(a, function () { b.click(); });
  }

  function passoPlano(a) {
    var X = contexto(CS.caso), lista = CS.gab.filter(function (g) { return g.ess; }), esc = {};
    titulo(a, 'Etapa 5 · Plano de cuidado', 'Para cada problema essencial, escolha a intervenção farmacêutica que você faria. Pode marcar mais de uma.');
    var box = el('div', 'plano'); a.appendChild(box);
    if (!lista.length) { box.appendChild(el('p', 'nota', 'Nenhum problema essencial neste caso. Registre as orientações gerais.')); CS.pts.plano = CS.max.plano; botaoAvancar(a); return; }
    lista.forEach(function (g, i) {
      var c = el('div', 'pl-it'); c.appendChild(el('p', 'pl-h', (i + 1) + '. ' + NOME_PF[g.c] + ' · ' + g.alvo)); c.appendChild(el('p', 'muted', g.e));
      var ops = el('div', 'checks compacto'); esc[i] = {};
      G.interv.forEach(function (iv) { var l = el('label', 'chk'), inp = el('input'); inp.type = 'checkbox'; inp.value = iv[0]; inp.addEventListener('change', function () { esc[i][iv[0]] = inp.checked; }); l.appendChild(inp); l.appendChild(el('span', null, iv[1])); ops.appendChild(l); });
      c.appendChild(ops); box.appendChild(c); g._ops = ops;
    });
    var b = botaoAvancar(a, 'Conferir →', function () {
      var ok = 0;
      lista.forEach(function (g, i) {
        var acc = G.aceitas[g.c] || ['i1'], tem = Object.keys(esc[i]).some(function (k) { return esc[i][k] && acc.indexOf(k) >= 0; });
        if (tem) ok++;
        Array.prototype.forEach.call(g._ops.querySelectorAll('input'), function (inp) { inp.disabled = true; if (acc.indexOf(inp.value) >= 0) inp.parentNode.classList.add(inp.checked ? 'certa' : 'faltou'); else if (inp.checked) inp.parentNode.classList.add('neutra'); });
        var fbp = el('p', 'fb ' + (tem ? 'ok' : 'nao'), 'Intervenção esperada: ' + acc.map(function (k) { return NOME_IV[k].split(' (')[0].toLowerCase(); }).join(' ou ') + '.'); fbp.insertBefore(ico(tem ? 'check' : 'xis'), fbp.firstChild); g._ops.parentNode.appendChild(fbp);
        CS.plano[i] = Object.keys(esc[i]).filter(function (k) { return esc[i][k]; });
      });
      CS.pts.plano = Math.round(CS.max.plano * ok / lista.length);
      anota('Plano de cuidado', lista.map(function (g, i) { var e = CS.plano[i]; return { t: g.alvo + ': ' + (e.length ? e.map(function (k) { return NOME_IV[k].split(' (')[0]; }).join('; ') : 'sem intervenção registrada'), lista: true }; }));
      (ok / lista.length >= 0.7 ? SOM.ok : SOM.erro)(); reage(ok / lista.length >= 0.7); stepper();
      var nb = el('button', 'btn prim grande', 'Ver o resultado da consulta →'); nb.type = 'button'; nb.addEventListener('click', avancar); b.parentNode.replaceChild(nb, b);
    });
    TU.umPorVez(box, 'Problema');
    revelar(a, function () { lista.forEach(function (g) { var acc = G.aceitas[g.c] || ['i1']; Array.prototype.forEach.call(g._ops.querySelectorAll('input'), function (inp) { if (acc.indexOf(inp.value) >= 0) inp.parentNode.classList.add('faltou'); }); }); });
  }

  function textoSoap() {
    var X = contexto(CS.caso), L = [];
    L.push('REGISTRO DA CONSULTA FARMACÊUTICA (caso fictício ' + codigo(CS.caso) + ')', '');
    L.push('Paciente: ' + X.p.nome + (X.p.idade ? ', ' + X.p.idade + ' anos' : ''), '');
    L.push('S (subjetivo)', '- Queixa: ' + D.queixa[CS.caso.queixa].t, '- Experiência com a medicação: ' + D.experiencia[CS.caso.experiencia].t, '');
    L.push('O (objetivo)', '- Problemas de saúde: ' + X.pt.hmp, '- Medicamentos: ' + X.pt.meds.join('; '), '- Exames: ' + (X.pt.exames || 'sem exames'), '');
    L.push('A (avaliação: problemas da farmacoterapia)'); CS.gab.filter(function (g) { return g.ess || CS.marcados[g.c]; }).forEach(function (g) { L.push('- ' + NOME_PF[g.c] + ' (' + g.alvo + '): ' + g.e); });
    L.push('', 'P (plano)'); var cd = conduta(CS.caso); L.push('- Conduta: ' + { f: 'manejo na farmácia', e: 'encaminhar', u: 'encaminhar com urgência' }[cd.cod] + '. ' + cd.motivo);
    CS.gab.filter(function (g) { return g.ess; }).forEach(function (g, i) { var e = CS.plano[i] || []; L.push('- ' + g.alvo + ': ' + (e.length ? e.map(function (k) { return NOME_IV[k]; }).join('; ') : 'a definir')); });
    L.push('', 'Gerado no Gerador de Pacientes (Lab Coral · UFPE): ' + location.origin + location.pathname + '#consulta=' + codigo(CS.caso));
    return L.join('\n');
  }
  function passoFim(a) {
    var tot = Object.keys(CS.pts).reduce(function (n, k) { return n + CS.pts[k]; }, 0), est = tot >= 85 ? 3 : (tot >= 65 ? 2 : (tot >= 40 ? 1 : 0));
    if (!CS.fechado) {
      CS.fechado = true; CS.reg = J.registra(CS, contexto(CS.caso), tot);
      if (!document.body.classList.contains('proj')) { E.consultas++; if (est === 3) E.tres++; salvar(); ganhaXp(tot); }
      if (window.lcEvento) lcEvento('gerador-consulta-concluida', 'Gerador: consulta concluída'); SOM.fim(); conquista('primeira'); if (est === 3) { conquista('estrelas'); confete(); } if (CS.conf >= 90) conquista('vinculo'); humor(est >= 2 ? 'feliz' : 'neutro'); if (E.consultas >= 10) conquista('plantao');
    }
    titulo(a, 'Consulta concluída', '');
    var r = el('div', 'resultado');
    var st = el('p', 'estrelas'); st.setAttribute('aria-label', est + ' de 3 estrelas'); for (var i = 0; i < 3; i++) { var sp = el('span', i < est ? 'on' : ''); sp.style.animationDelay = (0.25 + i * 0.3) + 's'; sp.appendChild(ico('estrela')); st.appendChild(sp); } r.appendChild(st);
    r.appendChild(el('p', 'total', tot + ' de 100 pontos'));
    r.appendChild(el('p', 'conf-fim', 'Confiança de ' + contexto(CS.caso).p.primeiro + ' ao final: ' + CS.conf + ' de 100'));
    var tb = el('div', 'barras');
    [['anamnese', 'Anamnese (semiologia)'], ['parametros', 'Parâmetros (propedêutica)'], ['queixa', 'Conduta da queixa'], ['problemas', 'Problemas da farmacoterapia'], ['plano', 'Plano de cuidado']].forEach(function (x) {
      var d = el('div', 'barra-l'); d.appendChild(el('span', null, x[1])); var bb = el('span', 'barra'), f = el('span'); f.style.width = (100 * CS.pts[x[0]] / CS.max[x[0]]) + '%'; bb.appendChild(f); d.appendChild(bb); d.appendChild(el('span', 'v', CS.pts[x[0]] + '/' + CS.max[x[0]])); tb.appendChild(d);
    });
    r.appendChild(tb);
    var gn = el('div', 'ganhos'); if (!document.body.classList.contains('proj')) { [['estrela', '+' + tot + ' XP']].concat((CS.reg.novos || []).map(function (x) { return ['globo', 'Carimbo novo: ' + x]; }), (CS.reg.sobe || []).map(function (x) { return ['nivel', x]; })).forEach(function (x) { var g = el('span'); g.appendChild(ico(x[0])); g.appendChild(document.createTextNode(x[1])); gn.appendChild(g); }); r.appendChild(gn); }
    a.appendChild(r); a.appendChild(J.retorno(CS, contexto(CS.caso), tot));
    var ac = el('div', 'acoes lado');
    [['Copiar o registro SOAP', function () { copiar(textoSoap(), 'Registro copiado.'); }], ['Imprimir', function () { window.print(); }], ['Refazer este caso', function () { iniciaConsulta(CS.caso); }], ['Próximo paciente', function () { iniciaConsulta(null); }]]
      .forEach(function (x, i) { var b = el('button', i === 3 ? 'btn prim grande' : 'btn', x[0]); b.type = 'button'; b.addEventListener('click', x[1]); ac.appendChild(b); });
    a.appendChild(ac);
    var pre = el('details', 'soap'); pre.appendChild(el('summary', null, 'Ver o registro SOAP')); pre.appendChild(el('pre', null, textoSoap())); a.appendChild(pre);
  }

  /* ---------- Treino dos problemas (mostrar que sabe) ---------- */
  var TR = { q: null };
  var BANCO = (function () {
    var b = [];
    [['situacao', 'Situação clínica'], ['experiencia', 'Experiência com a medicação'], ['outros', 'Outras informações']].forEach(function (k) {
      Object.keys(G[k[0]]).forEach(function (i) {
        var todos = G[k[0]][i];
        todos.forEach(function (a) {
          if (!a[3]) return;
          var validos = todos.filter(function (o) { return k[0] !== 'situacao' || norm(o[1]) === norm(a[1]); }).map(function (o) { return o[0]; });
          b.push({ c: a[0], alvo: a[1], e: a[2], trecho: k[0] === 'situacao' ? null : D[k[0]][+i].t, sit: k[0] === 'situacao' ? +i : null, validos: validos });
        });
      });
    });
    return b;
  })();
  var PL = null, TEMPO = 30, tmr = null;
  function novoPlantao() { PL = { ajuda: { corta: 1, dica: 1 }, fila: embaralha(D.perfil.map(function (x, i) { return i; })).slice(0, 14), n: 0, vidas: 3, pts: 0, certos: 0, erros: 0, fim: false }; novaQuestao(); }
  function cronOn() { return E.cron !== false && !document.body.classList.contains('proj'); }
  function paraTempo() { clearInterval(tmr); tmr = null; }
  function correTempo(onFim) {
    paraTempo(); var bar = $('trTempo'), w = bar.parentNode; w.classList.toggle('off', !cronOn()); if (!cronOn()) return;
    var resta = TEMPO * 10; bar.style.width = '100%'; bar.className = '';
    tmr = setInterval(function () {
      if ($('v-treino').hidden || document.hidden) return;
      resta--; bar.style.width = (100 * resta / (TEMPO * 10)) + '%';
      if (resta === 100) bar.className = 'alerta'; if (resta <= 100 && resta % 10 === 0 && resta > 0) SOM.tique();
      if (resta <= 0) { paraTempo(); onFim(); }
    }, 100);
    TR.resta = function () { return resta / 10; };
  }
  function novaQuestao() {
    if (!PL || PL.fim) { novoPlantao(); return; }
    if (PL.n >= 10 || PL.vidas <= 0) { fimPlantao(); return; }
    PL.n++;
    var it = sorteia(BANCO), certo = it.c, area = $('trArea'); area.textContent = '';
    var mesmos = G.grupos.filter(function (g) { return g[2].some(function (x) { return x[0] === certo; }); })[0][2].map(function (x) { return x[0]; });
    var GEN = ['sp18', 'ad14', 'ql6', 'dm8', 'cm8', 'mo4', 're8'], vale = it.validos;
    mesmos = mesmos.filter(function (c) { return GEN.indexOf(c) < 0 && vale.indexOf(c) < 0; });
    var outros = embaralha(Object.keys(NOME_PF).filter(function (c) { return c !== certo && GEN.indexOf(c) < 0 && vale.indexOf(c) < 0; }));
    var dist = embaralha(mesmos.filter(function (c) { return c !== certo; })).slice(0, 2).concat(outros.filter(function (c) { return mesmos.indexOf(c) < 0; }).slice(0, 1));
    var ops = embaralha([certo].concat(dist));
    TR.q = it;
    var esq = el('div', 'tr-card tr-caso-col'); balcao(esq);
    var kk = el('p', 'kicker'); kk.appendChild(el('span', 'tr-num', 'Caso ' + PL.n + ' de 10')); kk.appendChild(document.createTextNode(' · Que problema da farmacoterapia aparece aqui?')); esq.appendChild(kk);
    if (it.sit != null) {
      var X = partes({ situacao: it.sit }), q = el('div', 'tr-caso');
      q.appendChild(el('p', null, 'Problemas de saúde: ' + X.hmp)); var ul = el('ul'); X.meds.forEach(function (m) { ul.appendChild(el('li', null, m)); }); q.appendChild(ul);
      if (X.exames) q.appendChild(el('p', null, 'Exames: ' + X.exames)); X.infos.forEach(function (x) { q.appendChild(el('p', null, x)); });
      esq.appendChild(q); var fo = el('p', 'tr-foco'); fo.appendChild(ico('alvo')); fo.appendChild(document.createTextNode('Foco: ' + it.alvo)); esq.appendChild(fo);
    } else { var bq = el('blockquote', 'queixa'); bq.textContent = it.trecho; esq.appendChild(bq); }
    var dir = el('div', 'tr-resp-col');
    var g = el('div', 'opcoes col');
    function responde(c) {
      if (g.dataset.fim) return; paraTempo(); var ok = c === certo, naTurma = TU.ativo(); marca(g, certo, c); var fv = area.querySelector('.balcao svg.pers'); if (fv && !naTurma) { ARTE.expressao(fv, ok ? 'feliz' : 'triste'); fv.classList.add(ok ? 'acena' : 'x'); } aj.remove();
      var bonus = 0;
      if (!naTurma) E.quiz.feitos++;
      if (ok && !naTurma) { J.evento('acerto'); if (E.quiz.seq === 2) J.evento('seq3'); E.quiz.acertos++; E.quiz.seq++; E.quiz.melhor = Math.max(E.quiz.melhor, E.quiz.seq); PL.certos++; bonus = cronOn() && TR.resta ? Math.round(TR.resta() / 3) : 0; var ganho = 10 + Math.min(E.quiz.seq, 5) * 2 + bonus; PL.pts += ganho; SOM.ok(); ganhaXp(5 + Math.min(E.quiz.seq, 5)); flutua(g, '+' + ganho); }
      else if (naTurma) { SOM.ok(); PL.certos++; }
      else { E.quiz.seq = 0; PL.vidas--; PL.erros++; SOM.erro(); $('trPlacar').classList.remove('treme'); void $('trPlacar').offsetWidth; $('trPlacar').classList.add('treme'); }
      salvar(); placarTreino();
      if (E.quiz.acertos >= 20) conquista('ficha'); if (E.quiz.seq >= 10) conquista('seq10');
      var fb = el('div', 'veredito ' + (ok ? 'ok' : 'meio'));
      var h = el('strong'); h.appendChild(ico(ok ? 'check' : 'xis')); h.appendChild(document.createTextNode(ok ? (E.quiz.seq >= 3 ? 'Certo! ' + E.quiz.seq + ' seguidas' : 'Certo!') + (bonus ? ' Bônus de tempo +' + bonus : '') : (c || naTurma ? 'Resposta: ' : 'Tempo esgotado. Resposta: ') + NOME_PF[certo])); fb.appendChild(h);
      fb.appendChild(el('p', null, it.alvo + ': ' + it.e));
      var ult = PL.n >= 10 || PL.vidas <= 0, nx = el('button', 'btn prim', ult ? 'Ver o resultado do plantão' : 'Próximo caso'); nx.type = 'button'; nx.appendChild(ico('seta')); nx.addEventListener('click', novaQuestao); fb.appendChild(nx);
      dir.appendChild(fb); TU.premia(dir); nx.focus({ preventScroll: true });
    }
    ops.forEach(function (c, j) {
      var bt = el('button', 'opc'); bt.type = 'button'; bt.dataset.v = c; bt.appendChild(el('span', 'tecla', String(j + 1))); bt.appendChild(el('span', null, NOME_PF[c])); bt.appendChild(el('small', null, GRUPO_PF[c]));
      bt.style.animationDelay = (j * 0.06) + 's';
      bt.addEventListener('click', function () { responde(c); });
      g.appendChild(bt);
    });
    dir.appendChild(g);
    var aj = el('div', 'ajudas');
    if (TU.ativo()) { var rv = el('button', 'btn prim', 'Revelar resposta'); rv.type = 'button'; rv.addEventListener('click', function () { responde(null); }); aj.appendChild(rv); }
    else [['corta', 'lupa', 'Eliminar duas'], ['dica', 'pessoa', 'Perguntar à preceptora']].forEach(function (h) { var b = el('button', 'ajuda'); b.type = 'button'; b.appendChild(ico(h[1])); b.appendChild(document.createTextNode(h[2])); b.disabled = !PL.ajuda[h[0]]; b.addEventListener('click', function () { if (g.dataset.fim) return; PL.ajuda[h[0]] = 0; b.disabled = true; SOM.clique(); if (h[0] === 'corta') { embaralha([].slice.call(g.children).filter(function (x) { return x.dataset.v !== certo; })).slice(0, 2).forEach(function (x) { x.disabled = true; x.classList.add('fora'); }); } else { var n = el('div', 'nota prec'); n.appendChild(ARTE.personagem(ARTE.doFarmaceutico({ pele: 3, cabelo: 'coque', cor: 7, roupa: 3, oculos: 1, acess: 'esteto' }, 5), 'mini falando', true)); n.appendChild(el('p', null, 'Olhe para o grupo "' + GRUPO_PF[certo] + '" da ficha. O que está fora do lugar em ' + it.alvo + '?')); aj.insertAdjacentElement('afterend', n); } }); aj.appendChild(b); });
    dir.appendChild(aj); area.appendChild(esq); area.appendChild(dir); placarTreino();
    correTempo(function () { responde(null); });
  }
  function balcao(onde) {
    var b = el('div', 'balcao'); b.setAttribute('aria-hidden', 'true'); for (var i = 0; i < 4 && PL.n + i <= 10; i++) { var w = el('div', 'bl-p' + (i ? '' : ' um')); w.style.setProperty('--i', i); w.appendChild(retrato({ perfil: PL.fila[PL.n - 1 + i] })); b.appendChild(w); } b.appendChild(el('span', 'bl-m')); onde.appendChild(b);
  }
  function flutua(ref, t) { if (calmo) return; var f = el('span', 'flutua', t); ref.parentNode.style.position = 'relative'; ref.parentNode.appendChild(f); setTimeout(function () { f.remove(); }, 1300); }
  function fimPlantao() {
    paraTempo(); PL.fim = true; if (PL.n >= 10) J.evento('plantao'); if (window.lcEvento) lcEvento('gerador-plantao-concluido', 'Gerador: plantão de treino concluído');  var area = $('trArea'); area.textContent = '';
    var perf = PL.erros === 0 && PL.n >= 10;
    E.quiz.recorde = Math.max(E.quiz.recorde || 0, PL.pts); var rec = E.quiz.recorde === PL.pts && PL.pts > 0; salvar();
    if (perf) { conquista('plantaoPerfeito'); confete(); } SOM.fim();
    var c = el('div', 'tr-card tr-fim');
    var tr = el('div', 'tr-trofeu'); tr.appendChild(ico(perf ? 'trofeu' : (PL.vidas > 0 ? 'estrela' : 'coracao'))); c.appendChild(tr);
    c.appendChild(el('h2', 'cs-h', PL.vidas > 0 ? 'Plantão concluído' : 'Fim do plantão: as vidas acabaram'));
    c.appendChild(el('p', 'total', PL.pts + ' pontos'));
    c.appendChild(el('p', null, PL.certos + ' acertos em ' + PL.n + ' casos' + (rec ? ' · novo recorde!' : ' · recorde: ' + E.quiz.recorde + ' pontos')));
    c.appendChild(el('p', 'muted', perf ? 'Plantão perfeito: nenhum erro.' : 'Revise na ficha os problemas que você errou e tente de novo.'));
    var w = el('div', 'acoes lado'), b1 = el('button', 'btn prim grande', 'Novo plantão'); b1.type = 'button'; b1.addEventListener('click', novoPlantao);
    var b2 = el('a', 'btn', 'Revisar a ficha de problemas'); b2.href = '#ficha'; w.appendChild(b1); w.appendChild(b2); c.appendChild(w);
    area.appendChild(c); placarTreino(); b1.focus({ preventScroll: true });
  }
  function placarTreino() {
    var b = $('trPlacar'); b.textContent = ''; if (!PL) return;
    var v = el('div', 'pl-vidas'); v.setAttribute('role', 'img'); v.setAttribute('aria-label', PL.vidas + ' de 3 vidas'); for (var i = 0; i < 3; i++) v.appendChild(ico('coracao', i < PL.vidas ? 'cheio' : 'vazio')); b.appendChild(v);
    [['Caso', Math.min(PL.n, 10) + '/10'], ['Pontos', String(PL.pts)], ['Sequência', String(E.quiz.seq)], ['Recorde', String(E.quiz.recorde || 0)]].forEach(function (x) { var d = el('div', 'pl-st' + (x[0] === 'Sequência' && E.quiz.seq >= 3 ? ' quente' : '')); d.appendChild(el('span', null, x[0])); var st = el('strong'); if (x[0] === 'Sequência') st.appendChild(ico('chama')); st.appendChild(document.createTextNode(x[1])); d.appendChild(st); b.appendChild(d); });
    var t = el('button', 'btn small pl-cron', cronOn() ? 'Cronômetro: ligado' : 'Cronômetro: desligado'); t.type = 'button'; t.setAttribute('aria-pressed', String(E.cron !== false));
    if (document.body.classList.contains('proj')) t.disabled = true;
    t.addEventListener('click', function () { E.cron = E.cron === false; salvar(); placarTreino(); if (!cronOn()) { paraTempo(); $('trTempo').parentNode.classList.add('off'); } });
    b.appendChild(t);
  }
  document.addEventListener('keydown', function (e) {
    var tg = ((e.target || {}).tagName || '');
    if ($('v-treino').hidden || e.ctrlKey || e.metaKey || e.altKey || /^(INPUT|TEXTAREA|SELECT)$/.test(tg)) return;
    if (e.key === 'Enter' && /^(BUTTON|A)$/.test(tg)) return;
    var n = parseInt(e.key, 10), g = document.querySelector('#trArea .opcoes');
    if (g && n >= 1 && n <= 4 && g.children[n - 1] && !g.dataset.fim) { g.children[n - 1].click(); e.preventDefault(); return; }
    if (e.key === 'Enter') { var nx = document.querySelector('#trArea .veredito .btn, #trArea .tr-fim .btn.prim'); if (nx && (!g || g.dataset.fim)) { nx.click(); e.preventDefault(); } }
  });

  /* ---------- Gerador livre (professor) ---------- */
  var GER = { caso: null };
  function filtrosGer() { return { sexo: $('fSexo').value, idade: $('fIdade').value, cron: $('fCron').value, queixa: $('fQueixa').value }; }
  function renderTexto(t) {
    var box = el('div', 'txt');
    t.split(/\n\s*\n/).forEach(function (par) { var ul = null, p = null; par.split('\n').forEach(function (l) {
      if (/^-\s+/.test(l)) { if (!ul) { ul = el('ul'); box.appendChild(ul); } ul.appendChild(el('li', null, l.replace(/^-\s+/, ''))); p = null; return; }
      ul = null; if (!p) { p = el('p'); box.appendChild(p); } else p.appendChild(document.createElement('br'));
      var m = /^([A-ZÀ-Ú][^:\n]{1,48}):\s*(.*)$/.exec(l); if (m) { p.appendChild(el('strong', null, m[1] + ': ')); p.appendChild(document.createTextNode(m[2])); } else p.appendChild(document.createTextNode(l)); }); });
    return box;
  }
  function desenhaGerador() {
    var c = GER.caso, box = $('blocos'); if (!c) { $('status').textContent = 'Nenhum trecho combina com esses filtros.'; return; }
    box.textContent = '';
    var topo = el('div', 'ger-pac'); topo.appendChild(retrato(c, true)); var X = contexto(c); var tt = el('div'); tt.appendChild(el('p', 'pac-nome', X.p.nome)); tt.appendChild(el('p', 'pac-sub', 'Caso ' + codigo(c) + ' · paciente fictício')); topo.appendChild(tt); box.appendChild(topo);
    BLOCOS.forEach(function (b) {
      var x = D[b.k][c[b.k]], sec = el('section', 'bloco b-' + b.k), hd = el('div', 'bloco-hd');
      hd.appendChild(el('h3', null, b.nome));
      var bt = el('button', 'btn small', 'Trocar'); bt.type = 'button'; bt.setAttribute('aria-label', 'Trocar ' + b.nome.toLowerCase());
      bt.addEventListener('click', function () { var j = sortear(b.k, filtrosGer(), c[b.k], c); if (j < 0 || j === c[b.k]) { $('status').textContent = 'Não há outro trecho de ' + b.nome.toLowerCase() + ' que combine com este caso e com esses filtros.'; return; } c[b.k] = j; $('status').textContent = ''; desenhaGerador(); });
      hd.appendChild(bt); sec.appendChild(hd); sec.appendChild(renderTexto(x.t)); box.appendChild(sec);
    });
    var gb = $('gerGab'); gb.textContent = '';
    if (window.lcEvento) lcEvento('gerador-caso-gerado', 'Gerador: caso gerado'); 
    var gab = gabarito(c), cd = conduta(c), cu = cuidados(c);
    gb.appendChild(el('p', 'muted', 'Proposta didática para discussão em aula. Casos reais podem ter outras respostas corretas.'));
    var ul = el('ul'); gab.forEach(function (g) { var li = el('li'); li.appendChild(el('strong', null, (g.ess ? '' : '(aceito) ') + NOME_PF[g.c] + ' · ' + g.alvo + ': ')); li.appendChild(document.createTextNode(g.e)); if (g.por && g.por.length) li.appendChild(el('span', 'por', ' Disparado por: ' + g.por.join(' + ') + '.')); ul.appendChild(li); }); gb.appendChild(ul);
    gb.appendChild(el('p', null, 'Conduta: ' + { f: 'manejo na farmácia', e: 'encaminhar', u: 'encaminhar com urgência' }[cd.cod] + '. ' + cd.motivo + (cu.length ? ' Cuidados: ' + cu.map(function (x) { return x.t; }).join(' ') : '')));
    $('gerCaso').hidden = false;
    history.replaceState(null, '', '#gerador/caso=' + codigo(c));
  }
  function textoCaso() { var c = GER.caso; return 'CASO CLÍNICO (código ' + codigo(c) + ')\nPaciente fictício, gerado para fins de ensino.\n\n' + BLOCOS.map(function (b) { return b.nome.toUpperCase() + '\n' + D[b.k][c[b.k]].t; }).join('\n\n') + '\n\nGerado pelo Gerador de Pacientes (Lab Coral · UFPE): ' + location.origin + location.pathname + '#caso=' + codigo(c); }

  function copiar(txt, msg) {
    var ok = function () { toast('check', msg || 'Copiado', ''); };
    var fb = function () { var ta = el('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); ok(); } catch (e) { } ta.remove(); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(ok, fb); else fb();
  }

  /* ---------- Inicialização ---------- */
  function preencher(sel, vals) { vals.forEach(function (v) { var o = el('option', null, v); o.value = v; sel.appendChild(o); }); }
  var crons = {}; D.situacao.forEach(function (s) { s.cron.forEach(function (c) { crons[c] = (crons[c] || 0) + 1; }); });
  var cl = Object.keys(crons).sort(function (a, b) { return crons[b] - crons[a] || a.localeCompare(b); });
  ['fCron', 'cfCron'].forEach(function (id) { if ($(id)) preencher($(id), cl); });
  var tipos = {}; D.queixa.forEach(function (q) { tipos[q.tipo] = 1; }); preencher($('fQueixa'), Object.keys(tipos).sort(function (a, b) { return a.localeCompare(b, 'pt-BR'); }));
  var total = window.GP_MOTOR ? GP_MOTOR.total(D) : BLOCOS.reduce(function (n, b) { return n * D[b.k].length; }, 1);
  document.querySelectorAll('.nComb').forEach(function (x) { x.textContent = total.toLocaleString('pt-BR'); });
  document.querySelectorAll('.nProb').forEach(function (x) { x.textContent = String(Object.keys(NOME_PF).length); });

  // Ficha de referência
  (function () {
    var f = $('fichaLista'); G.grupos.forEach(function (g) { var d = el('details', 'grupo'); d.open = true; d.appendChild(el('summary', null, g[1])); var ol = el('ul'); g[2].forEach(function (x) { ol.appendChild(el('li', null, x[1])); }); d.appendChild(ol); f.appendChild(d); });
    var iv = $('fichaInterv'); G.interv.forEach(function (x) { iv.appendChild(el('li', null, x[1])); });
    $('fichaFonte').textContent = G.fonte;
  })();

  $('btNovaConsulta').addEventListener('click', function () { document.querySelector('.cs-filtros').open = false; iniciaConsulta(null); });
  document.addEventListener('click', function (e) { var d = document.querySelector('.cs-filtros'); if (d && d.open && !d.contains(e.target)) d.open = false; });
  document.addEventListener('keydown', function (e) { var d = document.querySelector('.cs-filtros'); if (e.key === 'Escape' && d && d.open) { d.open = false; d.querySelector('summary').focus(); } });
  $('btGerar').addEventListener('click', function () { var c = novoCaso(filtrosGer()); if (!c) { $('status').textContent = 'Nenhum trecho combina com esses filtros. Tente outra combinação.'; return; } $('status').textContent = ''; GER.caso = c; desenhaGerador(); });
  $('btCopiar').addEventListener('click', function () { copiar(textoCaso(), 'Caso copiado.'); });
  $('btLink').addEventListener('click', function () { copiar(location.origin + location.pathname + '#caso=' + codigo(GER.caso), 'Link copiado. Quem abrir verá este mesmo paciente.'); });
  $('btImprimir').addEventListener('click', function () { window.print(); });
  window.addEventListener('beforeprint', function () {
    if (window.lcEvento) lcEvento('gerador-impressao', 'Gerador: caso impresso ou salvo em PDF'); 
    var c = (location.hash.match(/caso=([\w-]+)/) || location.hash.match(/consulta=([\w-]+)/) || [])[1] || (CS && CS.caso ? codigo(CS.caso) : (GER.caso ? codigo(GER.caso) : ''));
    $('impCod').textContent = c || '-';
    $('impData').textContent = new Date().toLocaleDateString('pt-BR');
    try { $('impVer').textContent = JSON.parse(document.querySelector('script[type="application/ld+json"]').textContent)['@graph'][0].softwareVersion; } catch (e) { }
    $('impUrl').textContent = 'wallacebottacin.github.io/gerador-de-pacientes/' + (c ? '#consulta=' + c : '');
  });
  $('btAtender').addEventListener('click', function () { var c = {}; for (var k in GER.caso) c[k] = GER.caso[k]; location.hash = 'consulta=' + codigo(c); });
  $('btGab').addEventListener('click', function () { var g = $('gerGab'); g.hidden = !g.hidden; this.setAttribute('aria-expanded', String(!g.hidden)); this.textContent = g.hidden ? 'Mostrar gabarito proposto' : 'Esconder gabarito'; });
  $('btCitar').addEventListener('click', function () { var M = ['jan.', 'fev.', 'mar.', 'abr.', 'maio', 'jun.', 'jul.', 'ago.', 'set.', 'out.', 'nov.', 'dez.'], d = new Date(); copiar($('citacao').textContent.trim() + ' Acesso em: ' + d.getDate() + ' ' + M[d.getMonth()] + ' ' + d.getFullYear() + '.', 'Referência copiada.'); });
  $('btProj').addEventListener('click', function () { var on = document.body.classList.toggle('proj'); this.setAttribute('aria-pressed', String(on)); try { sessionStorage.setItem('gp_proj', on ? '1' : ''); } catch (e) { } toast('estrela', on ? 'Modo turma ligado' : 'Modo turma desligado', on ? 'O progresso individual não é salvo neste modo.' : ''); TU.liga(); if (CS && !$('v-consulta').hidden) desenhaConsulta(); if (!$('v-treino').hidden) novoPlantao(); });
  try { if (sessionStorage.getItem('gp_proj')) { document.body.classList.add('proj'); $('btProj').setAttribute('aria-pressed', 'true'); } } catch (e) { }
  $('btSom').addEventListener('click', function () { E.som = !E.som; salvar(); this.textContent = E.som ? 'Som: ligado' : 'Som: desligado'; this.setAttribute('aria-pressed', String(E.som)); });
  $('btSom').textContent = E.som ? 'Som: ligado' : 'Som: desligado';
  $('btZerar').addEventListener('click', function () { if (this.dataset.c) { E = { xp: 0, consultas: 0, tres: 0, conq: [], quiz: { feitos: 0, acertos: 0, seq: 0, melhor: 0 }, som: E.som, eu: E.eu }; salvar(); hud(); painel(); this.textContent = 'Zerar meu progresso'; delete this.dataset.c; } else { this.dataset.c = '1'; this.textContent = 'Toque de novo para confirmar'; } });
  $('btEu').addEventListener('click', function () { J.personaliza(); });
  hud(); TU.barra(); rota();
  window.GP_APP = { gabarito: gabarito, parametros: parametros, conduta: conduta, cuidados: cuidados, imc: imcDe, perfil: perfilDe, codigo: codigo, lerCodigo: lerCodigo, novoCaso: novoCaso, estado: function () { return E; }, consulta: function () { return CS; } };

  if ('serviceWorker' in navigator && location.protocol === 'https:') window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () { }); });
})();
