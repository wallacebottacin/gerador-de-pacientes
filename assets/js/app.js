/* Gerador de Pacientes · versão web
 * Copyright (C) 2020-2026 Wallace Entringer Bottacin e Wadham Entringer Bottacin. GPL-3.0-or-later.
 * Tudo roda no navegador; nada é enviado a servidores.
 */
(function () {
  'use strict';
  var D = window.GP_DADOS;
  var BLOCOS = [
    { k: 'perfil', nome: 'Perfil do paciente' },
    { k: 'situacao', nome: 'Situação clínica' },
    { k: 'queixa', nome: 'Queixa' },
    { k: 'experiencia', nome: 'Experiência com a medicação' },
    { k: 'outros', nome: 'Outras informações' }
  ];
  var $ = function (id) { return document.getElementById(id); };
  var atual = null; // índices escolhidos, por bloco

  var total = BLOCOS.reduce(function (n, b) { return n * D[b.k].length; }, 1);
  $('nComb').textContent = total.toLocaleString('pt-BR');

  /* Opções dos filtros a partir dos dados */
  function preencher(sel, valores) {
    valores.forEach(function (v) { var o = document.createElement('option'); o.value = v; o.textContent = v; sel.appendChild(o); });
  }
  var crons = {}; D.situacao.forEach(function (s) { s.cron.forEach(function (c) { crons[c] = (crons[c] || 0) + 1; }); });
  preencher($('fCron'), Object.keys(crons).sort(function (a, b) { return crons[b] - crons[a] || a.localeCompare(b); }));
  var tipos = {}; D.queixa.forEach(function (q) { tipos[q.tipo] = 1; });
  preencher($('fQueixa'), Object.keys(tipos).sort(function (a, b) { return a.localeCompare(b, 'pt-BR'); }));

  function candidatos(k) {
    var f = { sexo: $('fSexo').value, idade: $('fIdade').value, cron: $('fCron').value, queixa: $('fQueixa').value };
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
  function sortear(k, evitar) {
    var c = candidatos(k);
    if (c.length > 1 && evitar != null) c = c.filter(function (i) { return i !== evitar; });
    return c.length ? c[Math.floor(Math.random() * c.length)] : -1;
  }

  function gerar() {
    var novo = {};
    for (var i = 0; i < BLOCOS.length; i++) {
      var k = BLOCOS[i].k, j = sortear(k, atual ? atual[k] : null);
      if (j < 0) { $('status').textContent = 'Nenhum trecho combina com esses filtros. Tente outra combinação.'; return; }
      novo[k] = j;
    }
    atual = novo; $('status').textContent = ''; desenhar(true);
  }

  /* Texto -> elementos (sem innerHTML) */
  function renderTexto(t) {
    var box = document.createElement('div'); box.className = 'txt';
    t.split(/\n\s*\n/).forEach(function (par) {
      var linhas = par.split('\n'), ul = null, p = null;
      linhas.forEach(function (l) {
        if (/^-\s+/.test(l)) {
          if (!ul) { ul = document.createElement('ul'); box.appendChild(ul); }
          var li = document.createElement('li'); li.textContent = l.replace(/^-\s+/, ''); ul.appendChild(li); p = null; return;
        }
        ul = null;
        if (!p) { p = document.createElement('p'); box.appendChild(p); } else { p.appendChild(document.createElement('br')); }
        var m = /^([A-ZÀ-Ú][^:\n]{1,48}):\s*(.*)$/.exec(l);
        if (m) { var s = document.createElement('strong'); s.textContent = m[1] + ': '; p.appendChild(s); p.appendChild(document.createTextNode(m[2])); }
        else p.appendChild(document.createTextNode(l));
      });
    });
    return box;
  }
  function etiquetas(k, x) {
    var t = [];
    if (k === 'perfil') { if (x.sexo) t.push(x.sexo === 'F' ? 'Feminino' : 'Masculino'); if (x.idade) t.push(x.idade >= 60 ? 'Pessoa idosa' : 'Adulto'); }
    if (k === 'situacao') t = x.cron.slice();
    if (k === 'queixa') t.push(x.tipo);
    return t;
  }
  function codigo() { return BLOCOS.map(function (b) { return atual[b.k].toString(36); }).join('-'); }

  function desenhar(rolar) {
    var box = $('blocos'); box.textContent = '';
    BLOCOS.forEach(function (b) {
      var x = D[b.k][atual[b.k]];
      var sec = document.createElement('section'); sec.className = 'bloco';
      var hd = document.createElement('div'); hd.className = 'bloco-hd';
      var h = document.createElement('h3'); h.textContent = b.nome; hd.appendChild(h);
      var bt = document.createElement('button'); bt.type = 'button'; bt.className = 'btn small'; bt.textContent = '↻ Trocar';
      bt.setAttribute('aria-label', 'Trocar ' + b.nome.toLowerCase());
      bt.addEventListener('click', function () {
        var j = sortear(b.k, atual[b.k]);
        if (j < 0 || j === atual[b.k]) { $('status').textContent = 'Não há outro trecho de ' + b.nome.toLowerCase() + ' com esses filtros.'; return; }
        atual[b.k] = j; $('status').textContent = ''; desenhar(false);
      });
      hd.appendChild(bt); sec.appendChild(hd);
      sec.appendChild(renderTexto(x.t));
      var tg = etiquetas(b.k, x);
      if (tg.length) { var tags = document.createElement('div'); tags.className = 'tags'; tg.forEach(function (s) { var sp = document.createElement('span'); sp.className = 'tag'; sp.textContent = s; tags.appendChild(sp); }); sec.appendChild(tags); }
      box.appendChild(sec);
    });
    $('casoCod').textContent = 'código ' + codigo();
    $('caso').hidden = false;
    ['btCopiar', 'btLink', 'btImprimir'].forEach(function (id) { $(id).disabled = false; });
    history.replaceState(null, '', '#caso=' + codigo());
    if (rolar) $('caso').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  }

  function textoCaso() {
    return 'CASO CLÍNICO (código ' + codigo() + ')\nPaciente fictício, gerado para fins de ensino.\n\n' +
      BLOCOS.map(function (b) { return b.nome.toUpperCase() + '\n' + D[b.k][atual[b.k]].t; }).join('\n\n') +
      '\n\nGerado pelo Gerador de Pacientes (Lab Coral · UFPE): ' + location.href;
  }
  function copiar(txt, alvo, msg) {
    var ok = function () { $(alvo).textContent = msg; setTimeout(function () { $(alvo).textContent = ''; }, 2500); };
    var fb = function () { var ta = document.createElement('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); ok(); } catch (e) { } ta.remove(); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(ok, fb); else fb();
  }

  $('btGerar').addEventListener('click', gerar);
  $('btCopiar').addEventListener('click', function () { copiar(textoCaso(), 'status', 'Caso copiado ✓'); });
  $('btLink').addEventListener('click', function () { copiar(location.href, 'status', 'Link copiado ✓ Quem abrir verá este mesmo paciente.'); });
  $('btImprimir').addEventListener('click', function () { window.print(); });
  $('btCitar').addEventListener('click', function () {
    var M = ['jan.', 'fev.', 'mar.', 'abr.', 'maio', 'jun.', 'jul.', 'ago.', 'set.', 'out.', 'nov.', 'dez.'], d = new Date();
    copiar($('citacao').textContent.trim() + ' Acesso em: ' + d.getDate() + ' ' + M[d.getMonth()] + ' ' + d.getFullYear() + '.', 'citado', 'Copiado ✓');
  });

  /* Abrir um caso compartilhado (#caso=a-b-c-d-e) */
  var m = /#caso=([0-9a-z]+(?:-[0-9a-z]+){4})$/.exec(location.hash);
  if (m) {
    var p = m[1].split('-').map(function (s) { return parseInt(s, 36); }), ok = true, c = {};
    BLOCOS.forEach(function (b, i) { if (!(p[i] >= 0 && p[i] < D[b.k].length)) ok = false; c[b.k] = p[i]; });
    if (ok) { atual = c; desenhar(false); } else { $('status').textContent = 'O link do caso não é válido. Gere um novo paciente.'; }
  }

  if ('serviceWorker' in navigator && location.protocol === 'https:') {
    window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () { }); });
  }
})();
