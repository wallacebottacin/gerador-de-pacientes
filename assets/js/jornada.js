/* Gerador de Pacientes · jornada do estudante: carreira, missões, competências, passaporte, medalhas e identidade.
   Tudo fica no aparelho (localStorage). Sem punição por ausência e sem comparação pública. */
window.GP_JORNADA = function (api) {
  'use strict';
  var A = window.GP_ARTE, el = api.el, ico = api.ico, D = window.GP_DADOS;
  function E() { return api.E(); }
  function proj() { return document.body.classList.contains('proj'); }
  var hojeS = function (d) { d = d || new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); };
  function semente(t) { var h = 2166136261; for (var i = 0; i < t.length; i++) { h ^= t.charCodeAt(i); h = Math.imul(h, 16777619); } return function () { h ^= h << 13; h ^= h >>> 17; h ^= h << 5; return (h >>> 0) / 4294967296; }; }

  /* ---------- Competências ---------- */
  var DOM = [['anamnese', 'Semiologia', 'Anamnese com perguntas abertas'], ['parametros', 'Propedêutica', 'Interpretação de parâmetros'], ['queixa', 'Conduta', 'Manejo e encaminhamento'], ['problemas', 'Farmacoterapia', 'Problemas da farmacoterapia'], ['plano', 'Plano de cuidado', 'Intervenções farmacêuticas']];
  function comp(d) { var v = (E().comp || {})[d] || []; return { n: v.length, m: v.length ? Math.round(v.reduce(function (a, b) { return a + b; }, 0) / v.length) : 0 }; }
  function selo(d) { var c = comp(d); return c.n >= 5 && c.m >= 85 ? 'ouro' : (c.n >= 3 && c.m >= 70 ? 'prata' : (c.n >= 1 && c.m >= 50 ? 'bronze' : '')); }
  function radar() {
    var cx = 150, cy = 122, R = 82, s = '', P = function (i, r) { var a = -Math.PI / 2 + i * 2 * Math.PI / 5; return (cx + r * Math.cos(a)).toFixed(1) + ' ' + (cy + r * Math.sin(a)).toFixed(1); };
    [25, 50, 75, 100].forEach(function (k) { s += '<path d="M' + [0, 1, 2, 3, 4].map(function (i) { return P(i, R * k / 100); }).join('L') + 'z" fill="' + (k === 100 ? '#fff' : 'none') + '" stroke="#ddd7c9" stroke-width="1.5"/>'; });
    s = s.split('/>').filter(Boolean).reverse().join('/>') + '/>';
    DOM.forEach(function (d, i) { s += '<path d="M' + cx + ' ' + cy + 'L' + P(i, R) + '" stroke="#ddd7c9" stroke-width="1.5"/>'; });
    s += '<path class="rd-area" d="M' + DOM.map(function (d, i) { return P(i, Math.max(4, R * comp(d[0]).m / 100)); }).join('L') + 'z" fill="#1f8a6f" fill-opacity=".3" stroke="#1f8a6f" stroke-width="3" stroke-linejoin="round"/>';
    DOM.forEach(function (d, i) { var p = P(i, Math.max(4, R * comp(d[0]).m / 100)).split(' '), t = P(i, R + 16).split(' '); s += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="5" fill="#1f8a6f"/><text x="' + t[0] + '" y="' + (+t[1] + 4) + '" text-anchor="' + (i === 0 ? 'middle' : (i < 3 ? 'start' : 'end')) + '" font-size="12.5" font-weight="600" fill="#1b2433">' + ['Semiologia', 'Propedêutica', 'Conduta', 'Farmacoterapia', 'Plano'][i] + '</text>'; });
    var g = A.svg('-24 14 350 210', 'radar', s); g.removeAttribute('aria-hidden'); g.setAttribute('role', 'img'); g.setAttribute('aria-label', DOM.map(function (d) { return d[1] + ': ' + comp(d[0]).m + '%'; }).join('; ')); return g;
  }

  /* ---------- Missões do dia: três, iguais para todos na mesma data ---------- */
  var MISS = [
    { id: 'atende', t: 'Atenda um paciente até o fim', n: 1, ev: 'consulta' },
    { id: 'boa', t: 'Faça uma consulta com 65 pontos ou mais', n: 1, ev: 'consulta', se: function (x) { return x.tot >= 65; } },
    { id: 'abre', t: 'Abra uma anamnese pela queixa principal', n: 1, ev: 'abertura' },
    { id: 'todos', t: 'Encontre todos os problemas essenciais de um caso', n: 1, ev: 'essenciais' },
    { id: 'idoso', t: 'Cuide de uma pessoa idosa', n: 1, ev: 'consulta', se: function (x) { return x.idade >= 60; } },
    { id: 'dm', t: 'Cuide de alguém com diabetes', n: 1, ev: 'consulta', se: function (x) { return x.cron.indexOf('Diabetes') >= 0; }, f: 'Diabetes' },
    { id: 'has', t: 'Cuide de alguém com hipertensão', n: 1, ev: 'consulta', se: function (x) { return x.cron.indexOf('Hipertensão') >= 0; }, f: 'Hipertensão' },
    { id: 'conf', t: 'Termine uma consulta com confiança de 75 ou mais', n: 1, ev: 'consulta', se: function (x) { return x.conf >= 75; } },
    { id: 'cinco', t: 'Acerte 5 questões no plantão', n: 5, ev: 'acerto', treino: 1 },
    { id: 'seq3', t: 'Acerte 3 questões seguidas no plantão', n: 1, ev: 'seq3', treino: 1 },
    { id: 'plantao', t: 'Conclua um plantão de 10 casos', n: 1, ev: 'plantao', treino: 1 }
  ];
  function missoes() {
    var e = E(), h = hojeS(); if (!e.miss || e.miss.dia !== h) e.miss = { dia: h, p: {}, ok: [] };
    var r = semente('missao' + h), a = MISS.filter(function (m) { return !m.treino; }), b = MISS.filter(function (m) { return m.treino; }), out = [];
    while (out.length < 2) out.push(a.splice(Math.floor(r() * a.length), 1)[0]);
    out.push(b[Math.floor(r() * b.length)]); return out;
  }
  function evento(ev, x) {
    if (proj()) return; var e = E(), feitas = 0;
    missoes().forEach(function (m) {
      if (e.miss.ok.indexOf(m.id) >= 0) { feitas++; return; }
      if (m.ev !== ev || (m.se && !m.se(x))) return;
      e.miss.p[m.id] = (e.miss.p[m.id] || 0) + 1;
      if (e.miss.p[m.id] >= m.n) { e.miss.ok.push(m.id); feitas++; api.toast('alvo', 'Missão cumprida: +30 XP', m.t); api.ganhaXp(30); }
    });
    if (feitas === 3) api.conquista('missao');
    e.dias = e.dias || []; var h = hojeS(); if (e.dias.indexOf(h) < 0) e.dias.push(h);
    if (e.dias.length >= 3) api.conquista('dias3'); if (e.dias.length >= 10) api.conquista('dias10');
    api.salvar();
  }

  /* ---------- Desafio da semana: o mesmo caso complexo para todo mundo ---------- */
  function semana() { var d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() + 4 - (d.getDay() || 7)); var i = new Date(d.getFullYear(), 0, 1, 12); return d.getFullYear() + '-S' + Math.ceil((((d - i) / 864e5) + 1) / 7); }
  var csem = null;
  function casoSemana() {
    if (csem) return csem; var r = semente('desafio' + semana()), melhor = null, mN = 0;
    for (var t = 0; t < 400; t++) {
      var c = {}; ['perfil', 'situacao', 'queixa', 'experiencia', 'outros'].forEach(function (b) { c[b] = Math.floor(r() * D[b].length); });
      if (window.GP_MOTOR && !GP_MOTOR.compativel(c, D)) continue;
      var n = api.gabarito(c).filter(function (g) { return g.ess; }).length; if (n > mN && n <= 8) { melhor = c; mN = n; } if (n >= 6 && n <= 8) { melhor = c; mN = n; break; }
    }
    csem = { c: melhor, n: mN, id: semana() }; return csem;
  }

  /* ---------- Passaporte clínico: um carimbo por condição, com 65 pontos ou mais ---------- */
  var CRON = (function () { var m = {}; D.situacao.forEach(function (s) { s.cron.forEach(function (c) { m[c] = (m[c] || 0) + 1; }); }); return Object.keys(m).sort(function (a, b) { return m[b] - m[a] || a.localeCompare(b, 'pt-BR'); }); })();
  var TINTA = ['#1f8a6f', '#c04d36', '#2f659c', '#7155a3', '#a8650f', '#b34f77'];

  function registra(CS, X, tot) {
    if (proj()) return { novos: [], sobe: [] };
    var e = E(), novos = [], sobe = []; e.comp = e.comp || {}; e.carimbos = e.carimbos || {};
    DOM.forEach(function (d) { var antes = selo(d[0]), v = e.comp[d[0]] = (e.comp[d[0]] || []); v.push(Math.round(100 * CS.pts[d[0]] / CS.max[d[0]])); if (v.length > 6) v.shift(); var dep = selo(d[0]); if (dep && dep !== antes && ['', 'bronze', 'prata', 'ouro'].indexOf(dep) > ['', 'bronze', 'prata', 'ouro'].indexOf(antes)) sobe.push(d[1] + ': selo ' + dep); });
    if (tot >= 65) X.s.cron.forEach(function (c) { if (!e.carimbos[c]) { novos.push(c); e.carimbos[c] = { d: hojeS(), t: tot }; } else e.carimbos[c].t = Math.max(e.carimbos[c].t, tot); });
    var s = casoSemana(); if (s.c && api.codigo(s.c) === api.codigo(CS.caso)) { e.sem = e.sem || {}; e.sem[s.id] = Math.max(e.sem[s.id] || 0, tot); if (tot >= 65) api.conquista('semana'); }
    var nc = Object.keys(e.carimbos).length; if (nc >= 5) api.conquista('passa5'); if (nc >= 15) api.conquista('passa15'); if (nc >= CRON.length) api.conquista('passaTudo');
    if (DOM.some(function (d) { return selo(d[0]) === 'ouro'; })) api.conquista('ouro'); if (DOM.every(function (d) { return /prata|ouro/.test(selo(d[0])); })) api.conquista('equilibrio');
    if (X.tg.gestante) api.conquista('gestante'); if (X.p.idade >= 80) api.conquista('longevo');
    api.salvar(); evento('consulta', { tot: tot, idade: X.p.idade, cron: X.s.cron, conf: CS.conf });
    return { novos: novos, sobe: sobe };
  }

  /* ---------- Identidade do(a) farmacêutico(a) ---------- */
  function eu() { return E().eu || A.EU0; }
  function meu(cls, rosto) { return A.personagem(A.doFarmaceutico(eu(), api.nivel(E().xp)), cls, rosto); }
  var ACESS = [['', 'Nenhum', 0], ['esteto', 'Estetoscópio', 1], ['gravata', 'Gravata-borboleta', 2], ['broche', 'Broche de estrela', 3]];
  var NOMEC = { chanel: 'chanel', longo: 'longo', coque: 'coque', cacheado: 'cacheado', rabo: 'rabo de cavalo', black: 'black power', curto: 'curto', topete: 'topete', crespo: 'crespo curto', lado: 'de lado', calvo: 'sem cabelo em cima' };
  function personaliza() {
    var d = document.getElementById('dlgEu'); if (d) d.remove(); d = el('dialog', 'dlg'); d.id = 'dlgEu'; d.setAttribute('aria-labelledby', 'dlgEuT');
    var v = {}; for (var k in A.EU0) v[k] = eu()[k] != null ? eu()[k] : A.EU0[k];
    var h = el('h2', null, 'Seu personagem'); h.id = 'dlgEuT'; d.appendChild(h);
    var g = el('div', 'eu-grid'), pv = el('div', 'eu-prev'); g.appendChild(pv); var ops = el('div', 'eu-ops'); g.appendChild(ops); d.appendChild(g);
    function ver() { pv.textContent = ''; pv.appendChild(A.personagem(A.doFarmaceutico(v, api.nivel(E().xp)), 'acena')); }
    function linha(rot, itens, chave) {
      var f = el('fieldset'); f.appendChild(el('legend', null, rot)); var w = el('div', 'eu-l');
      itens.forEach(function (it) { var b = el('button', 'eu-o' + (it.cor ? ' cor' : ''), it.cor ? null : it.t); b.type = 'button'; if (it.cor) { b.style.background = it.cor; b.setAttribute('aria-label', rot + ' ' + it.t); } b.setAttribute('aria-pressed', String(v[chave] === it.v)); if (it.trava) { b.disabled = true; b.title = 'Libera no nível ' + it.trava; b.appendChild(ico('cadeado')); }
        b.addEventListener('click', function () { v[chave] = it.v; w.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); }); b.setAttribute('aria-pressed', 'true'); api.SOM.clique(); ver(); }); w.appendChild(b); });
      f.appendChild(w); ops.appendChild(f);
    }
    linha('Pele', A.PELE.map(function (p, i) { return { v: i, cor: p[0], t: i + 1 }; }), 'pele');
    linha('Cabelo', A.EST_EU.map(function (c) { return { v: c, t: NOMEC[c] }; }), 'cabelo');
    linha('Cor do cabelo', A.CABELO.map(function (c, i) { return { v: i, cor: c, t: i + 1 }; }), 'cor');
    linha('Roupa', A.ROUPA.map(function (c, i) { return { v: i, cor: c[0], t: i + 1 }; }), 'roupa');
    linha('Óculos', [{ v: 0, t: 'sem' }, { v: 1, t: 'redondos' }, { v: 2, t: 'retos' }], 'oculos');
    linha('Acessório', ACESS.map(function (a) { return { v: a[0], t: a[1], trava: api.nivel(E().xp) < a[2] ? api.NIVEIS[a[2]][1] : '' }; }), 'acess');
    var w = el('div', 'dlg-ac'), ok = el('button', 'btn prim', 'Salvar'), ca = el('button', 'btn', 'Cancelar'); ok.type = ca.type = 'button';
    ok.addEventListener('click', function () { E().eu = v; api.salvar(); d.close(); d.remove(); if (!proj()) api.conquista('identidade'); api.atualiza(); }); ca.addEventListener('click', function () { d.close(); d.remove(); }); w.appendChild(ok); w.appendChild(ca); d.appendChild(w);
    document.body.appendChild(d); ver(); d.showModal();
  }

  /* ---------- Painel na página inicial ---------- */
  function cartao(cls, t, ic) { var c = el('section', 'jc ' + cls), h = el('h3'); h.appendChild(ico(ic)); h.appendChild(document.createTextNode(t)); c.appendChild(h); return c; }
  function painel() {
    var b = document.getElementById('jornada'); if (!b) return; b.textContent = ''; var e = E(), nv = api.nivel(e.xp), N = api.NIVEIS, prox = N[nv + 1];
    /* carreira */
    var tr = el('div', 'trilha'); tr.setAttribute('role', 'img'); tr.setAttribute('aria-label', 'Nível atual: ' + N[nv][1] + (prox ? '. Próximo: ' + prox[1] : ''));
    N.forEach(function (n, i) { var x = el('div', 'tn' + (i < nv ? ' foi' : (i === nv ? ' aqui' : ''))); if (i === nv) { var a = el('div', 'tn-eu'); a.appendChild(meu('acena')); x.appendChild(a); } var p = el('span', 'tn-p'); p.appendChild(ico(i < nv ? 'check' : (i === nv ? 'estrela' : 'cadeado'))); x.appendChild(p); x.appendChild(el('strong', null, n[1])); x.appendChild(el('span', 'tn-x', n[0] + ' XP')); tr.appendChild(x); });
    b.appendChild(tr);
    var g = el('div', 'jgrid'); b.appendChild(g);
    /* missões */
    var m = cartao('miss', 'Missões de hoje', 'alvo'), ul = el('ul'); missoes().forEach(function (x) { var ok = e.miss.ok.indexOf(x.id) >= 0, li = el('li', ok ? 'ok' : ''), q = Math.min(x.n, e.miss.p[x.id] || 0); var c = el('span', 'mc'); c.appendChild(ico(ok ? 'check' : 'alvo')); li.appendChild(c); var a = el('a', null, x.t); a.href = x.treino ? '#treino' : '#consulta'; if (x.f) a.addEventListener('click', function () { var s = document.getElementById('cfCron'); if (s) s.value = x.f; api.novaConsulta(); }); li.appendChild(a); li.appendChild(el('span', 'mx', ok ? 'feita' : (x.n > 1 ? q + '/' + x.n : '+30 XP'))); ul.appendChild(li); }); m.appendChild(ul);
    m.appendChild(el('p', 'muted', (e.dias || []).length ? 'Dias de estudo até aqui: ' + e.dias.length + '. Não precisam ser seguidos.' : 'As missões mudam a cada dia.')); g.appendChild(m);
    /* desafio */
    var s = casoSemana(), ds = cartao('desaf', 'Desafio da semana', 'trofeu');
    if (s.c) { var px = D.perfil[s.c.perfil], X = api.contexto(s.c), dv = el('div', 'ds'); dv.appendChild(A.personagem(A.doPaciente(s.c.perfil, px, px.t, X.tg), 'mini', true)); var dt = el('div'); dt.appendChild(el('p', 'ds-n', X.p.nome + ', ' + X.p.idade + ' anos')); dt.appendChild(el('p', null, 'Caso complexo, com ' + s.n + ' problemas essenciais. É o mesmo para todos nesta semana.')); var bs = (e.sem || {})[s.id]; if (bs) dt.appendChild(el('p', 'ds-r', 'Seu melhor resultado: ' + bs + ' pontos')); dv.appendChild(dt); ds.appendChild(dv); var ba = el('a', 'btn prim', bs ? 'Tentar de novo' : 'Aceitar o desafio'); ba.href = '#consulta=' + api.codigo(s.c); ds.appendChild(ba); } g.appendChild(ds);
    /* competências */
    var c = cartao('comp', 'Mapa de competências', 'nivel'); c.appendChild(radar()); var sel = el('ul', 'selos'); DOM.forEach(function (d) { var li = el('li'), k = selo(d[0]); li.appendChild(el('span', 'selo ' + (k || 'sem'), k || 'sem selo')); li.appendChild(document.createTextNode(d[1])); li.appendChild(el('strong', null, comp(d[0]).n ? comp(d[0]).m + '%' : '-')); sel.appendChild(li); }); c.appendChild(sel);
    var com = DOM.filter(function (d) { return comp(d[0]).n; }).sort(function (x, y) { return comp(x[0]).m - comp(y[0]).m; })[0]; c.appendChild(el('p', 'muted', com ? 'Média das últimas 6 consultas. Próximo foco sugerido: ' + com[2].toLowerCase() + '.' : 'Conclua uma consulta para ver o seu mapa.')); g.appendChild(c);
    /* passaporte */
    var ps = cartao('passa', 'Passaporte clínico', 'prancheta'), q = Object.keys(e.carimbos || {}).length; ps.appendChild(el('p', 'muted', q + ' de ' + CRON.length + ' carimbos. Ganhe um por condição de saúde ao fazer 65 pontos ou mais.')); var cg = el('ul', 'carimbos');
    CRON.forEach(function (x, i) { var t = (e.carimbos || {})[x], li = el('li', t ? 'tem' : ''); li.style.setProperty('--ct', TINTA[i % 6]); li.style.setProperty('--gr', ((i * 37) % 13 - 6) + 'deg'); li.appendChild(el('span', null, x)); if (t) li.appendChild(el('small', null, t.d.split('-').reverse().slice(0, 2).join('/') + ' · ' + t.t + ' pts')); cg.appendChild(li); }); ps.appendChild(cg); g.appendChild(ps);
  }

  /* ---------- 30 dias depois: consequência das decisões ---------- */
  function retorno(CS, X, tot) {
    var ess = CS.gab.filter(function (g) { return g.ess; }), bons = [], pend = [];
    ess.forEach(function (g, i) { var ac = window.GP_GAB.aceitas[g.c] || ['i1'], pl = (CS.plano[i] || []).some(function (k) { return ac.indexOf(k) >= 0; }); (CS.marcados[g.c] && pl ? bons : pend).push(g); });
    var r = el('section', 'retorno'); var h = el('h3', 'cs-h3', 'Um mês depois'); r.appendChild(h);
    var f = el('div', 'rt'), px = D.perfil[CS.caso.perfil], o = A.doPaciente(CS.caso.perfil, px, px.t, X.tg), av = A.personagem(o, 'rt-av'), hum = !pend.length ? 'feliz' : (bons.length >= pend.length ? 'neutro' : 'duvida'); A.expressao(av, hum); if (hum === 'feliz') av.classList.add('acena'); f.appendChild(av);
    var t = el('div', 'rt-t');
    t.appendChild(el('p', 'rt-f', !ess.length ? X.p.primeiro + ' voltou só para contar que está bem.' : (!pend.length ? '"Voltei para agradecer. Agora sei para que serve cada remédio e o que mudou no meu tratamento."' : (bons.length ? '"Melhorei em algumas coisas, mas ainda tem o que resolver."' : '"Continuo com as mesmas dúvidas daquele dia."'))));
    function lista(tt, L, cl, ic) { if (!L.length) return; var p = el('p', 'rt-h ' + cl); p.appendChild(ico(ic)); p.appendChild(document.createTextNode(tt)); t.appendChild(p); var u = el('ul'); L.forEach(function (g) { u.appendChild(el('li', null, g.alvo + ': ' + api.NOME_PF[g.c].toLowerCase())); }); t.appendChild(u); }
    lista('Identificado e com intervenção', bons, 'ok', 'check'); lista('Ficou sem solução na sua consulta', pend, 'nao', 'relogio');
    f.appendChild(t); r.appendChild(f); r.appendChild(el('p', 'muted', 'Desfecho simulado a partir das suas escolhas, para discussão. Na vida real, o resultado depende também do prescritor, do acesso e da pessoa.'));
    if (ess.length && !pend.length && !proj()) api.conquista('retorno'); return r;
  }
  return { painel: painel, evento: evento, registra: registra, retorno: retorno, meu: meu, personaliza: personaliza, casoSemana: casoSemana };
};
