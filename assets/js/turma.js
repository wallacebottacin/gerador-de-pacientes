/* Gerador de Pacientes · modo turma para datashow: equipes, cronômetro, sorteio, QR do caso, um item por vez e pódio.
   Os pontos das equipes ficam só nesta aba do navegador. */
window.GP_TURMA = function (api) {
  'use strict';
  var el = api.el, ico = api.ico, A = window.GP_ARTE;
  var PLANTAS = [['Andiroba', '#1f8a6f'], ['Boldo', '#3b7bbd'], ['Camomila', '#d99a1e'], ['Guaraná', '#d0452f'], ['Ipê', '#8b6bbf'], ['Jaborandi', '#c2507d']];
  var S = { on: false, eq: [], t: 60 }, bar = null, tm = null, resta = 0;
  try { var sv = JSON.parse(sessionStorage.getItem('gp_turma') || 'null'); if (sv) S = sv; } catch (e) { }
  function salva() { try { sessionStorage.setItem('gp_turma', JSON.stringify(S)); } catch (e) { } }
  function ativo() { return document.body.classList.contains('proj'); }
  function folha(c) { return A.svg('0 0 24 24', 'folha', '<path d="M4 20C3 9 9 3 21 3c0 12-6 18-15 17z" fill="' + c + '"/><path d="M4 21C8 14 12 11 17 7" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round"/>'); }
  function botao(t, ic, fn, cls) { var b = el('button', 'tb ' + (cls || '')); b.type = 'button'; if (ic) b.appendChild(ico(ic)); b.appendChild(el('span', null, t)); b.addEventListener('click', fn); return b; }
  function dialogo(cls, titulo) { var d = el('dialog', 'dlg ' + cls), h = el('h2', null, titulo); d.appendChild(h); document.body.appendChild(d); d.addEventListener('close', function () { d.remove(); }); return d; }
  function fechar(d, t) { var b = el('button', 'btn', t || 'Fechar'); b.type = 'button'; b.addEventListener('click', function () { d.close(); }); return b; }

  function configura() {
    var d = dialogo('dlg-eq', 'Equipes da turma'); d.appendChild(el('p', 'muted', 'De 2 a 6 equipes. Os nomes vêm de plantas medicinais, mas você pode trocar.'));
    var n = S.eq.length || 3, box = el('div', 'eq-l'), nomes = S.eq.map(function (x) { return x.n; });
    var q = el('div', 'eq-n'); q.setAttribute('role', 'group'); q.setAttribute('aria-label', 'Número de equipes'); [2, 3, 4, 5, 6].forEach(function (k) { var b = el('button', 'btn small', k + ' equipes'); b.type = 'button'; b.setAttribute('aria-pressed', String(k === n)); b.addEventListener('click', function () { guarda(); n = k; q.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); campos(); }); q.appendChild(b); }); d.appendChild(q); d.appendChild(box);
    function guarda() { box.querySelectorAll('input').forEach(function (i, k) { nomes[k] = i.value.trim(); }); }
    function campos() { box.textContent = ''; for (var i = 0; i < n; i++) { var l = el('label'), p = el('input'); l.appendChild(folha(PLANTAS[i][1])); p.type = 'text'; p.maxLength = 18; p.value = nomes[i] || PLANTAS[i][0]; p.setAttribute('aria-label', 'Nome da equipe ' + (i + 1)); l.appendChild(p); box.appendChild(l); } }
    campos();
    var w = el('div', 'dlg-ac'), ok = el('button', 'btn prim', 'Começar'); ok.type = 'button'; ok.addEventListener('click', function () { guarda(); S.eq = []; for (var i = 0; i < n; i++) S.eq.push({ n: nomes[i] || PLANTAS[i][0], c: PLANTAS[i][1], p: 0 }); S.on = true; salva(); d.close(); barra(); }); w.appendChild(ok);
    var sem = el('button', 'btn', 'Projetar sem equipes'); sem.type = 'button'; sem.addEventListener('click', function () { S.on = false; S.eq = []; salva(); d.close(); barra(); }); w.appendChild(sem); d.appendChild(w); d.showModal();
  }
  function soma(i, v) { S.eq[i].p = Math.max(0, S.eq[i].p + v); salva(); if (v > 0) api.SOM.moeda(); barra(); var x = bar.querySelectorAll('.eq')[i]; if (x) { x.classList.add('pulou'); setTimeout(function () { x.classList.remove('pulou'); }, 600); } }
  function cron(s) {
    var o = bar && bar.querySelector('.tc-n'); clearInterval(tm); tm = null; if (s == null) { resta = 0; mostraT(); return; } resta = s; S.t = s; mostraT();
    tm = setInterval(function () { resta--; if (resta <= 5 && resta > 0) api.SOM.tique(); if (resta <= 0) { clearInterval(tm); tm = null; resta = 0; api.SOM.campainha(); } mostraT(); }, 1000);
  }
  function mostraT() { var c = bar && bar.querySelector('.tc'); if (!c) return; c.querySelector('.tc-n').textContent = resta; c.style.setProperty('--p', (S.t ? resta / S.t : 0)); c.classList.toggle('fim', resta <= 10 && resta > 0); c.classList.toggle('parado', !resta); }
  function sorteia() {
    if (!S.eq.length) return; var i = 0, tot = 14 + Math.floor(Math.random() * S.eq.length), k = 0, L = bar.querySelectorAll('.eq');
    (function passo() { L.forEach(function (x) { x.classList.remove('vez'); }); L[i % L.length].classList.add('vez'); api.SOM.tique(); k++; if (k < tot) { i++; setTimeout(passo, 50 + k * k * 1.4); } else { api.SOM.campainha(); api.toast('estrela', 'Vez da equipe ' + S.eq[i % L.length].n, ''); } })();
  }
  function podio() {
    var d = dialogo('dlg-pod', 'Placar final'), o = S.eq.slice().sort(function (a, b) { return b.p - a.p; }), mx = Math.max(1, o[0].p), g = el('div', 'podio');
    o.forEach(function (x) { var pos = 1 + o.filter(function (y) { return y.p > x.p; }).length, c = el('div', 'pd p' + pos); c.appendChild(folha(x.c)); c.appendChild(el('strong', null, x.n)); var b = el('div', 'pd-b'); b.style.background = x.c; b.style.setProperty('--h', (28 + 72 * x.p / mx) + '%'); b.appendChild(el('span', 'pd-p', String(x.p))); b.appendChild(el('span', 'pd-o', pos + 'º')); c.appendChild(b); g.appendChild(c); }); d.appendChild(g);
    var w = el('div', 'dlg-ac'); w.appendChild(fechar(d)); var z = el('button', 'btn', 'Zerar o placar'); z.type = 'button'; z.addEventListener('click', function () { S.eq.forEach(function (x) { x.p = 0; }); salva(); d.close(); barra(); }); w.appendChild(z); d.appendChild(w); d.showModal(); api.SOM.fim(); api.confete();
  }
  function qr() {
    var url = api.linkCaso(), d = dialogo('dlg-qr', 'Abra este paciente no celular'), box = el('div', 'qr'); d.appendChild(box); d.appendChild(el('p', 'qr-u', url.replace(/^https?:\/\//, ''))); var w = el('div', 'dlg-ac'); w.appendChild(fechar(d)); d.appendChild(w); d.showModal();
    function faz() { var q = window.qrcode(0, 'M'); q.addData(url); q.make(); var n = q.getModuleCount(), p = ''; for (var y = 0; y < n; y++) for (var x = 0; x < n; x++) if (q.isDark(y, x)) p += 'M' + x + ' ' + y + 'h1v1h-1z'; var s = A.svg('-3 -3 ' + (n + 6) + ' ' + (n + 6), 'qr-s', '<rect x="-3" y="-3" width="' + (n + 6) + '" height="' + (n + 6) + '" fill="#fff"/><path d="' + p + '" fill="#1b2433" shape-rendering="crispEdges"/>'); s.removeAttribute('aria-hidden'); s.setAttribute('role', 'img'); s.setAttribute('aria-label', 'Código QR com o link do caso'); box.appendChild(s); }
    if (window.qrcode) faz(); else { var s = document.createElement('script'); s.src = 'assets/js/vendor/qrcode.js'; s.onload = faz; s.onerror = function () { box.textContent = 'Não foi possível gerar o código. Use o endereço abaixo.'; }; document.head.appendChild(s); }
  }
  function barra() {
    if (bar) { bar.remove(); bar = null; } document.documentElement.classList.toggle('proj', ativo()); if (!ativo()) { cron(null); return; }
    bar = el('div', 'turma'); bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Controles da turma');
    var L = el('div', 'eqs'); S.eq.forEach(function (x, i) { var c = el('div', 'eq'); c.style.setProperty('--ec', x.c); c.appendChild(folha(x.c)); c.appendChild(el('span', 'eq-nm', x.n)); c.appendChild(el('strong', null, String(x.p))); var a = el('button', null, '+10'), m = el('button', 'men', '-5'); a.type = m.type = 'button'; a.setAttribute('aria-label', 'Somar 10 pontos para ' + x.n); m.setAttribute('aria-label', 'Tirar 5 pontos de ' + x.n); a.addEventListener('click', function () { soma(i, 10); }); m.addEventListener('click', function () { soma(i, -5); }); c.appendChild(a); c.appendChild(m); L.appendChild(c); }); bar.appendChild(L);
    var f = el('div', 'tfs'), t = el('button', 'tc parado'); t.type = 'button'; t.title = 'Parar o cronômetro'; t.addEventListener('click', function () { cron(null); }); t.appendChild(el('span', 'tc-n', String(resta))); t.setAttribute('aria-label', 'Cronômetro em segundos. Clique para parar'); f.appendChild(t);
    [30, 60, 120].forEach(function (s) { f.appendChild(botao(s < 120 ? s + ' s' : '2 min', '', function () { cron(s); }, 'tt')); });
    if (S.eq.length) { f.appendChild(botao('Sortear', 'alvo', sorteia)); f.appendChild(botao('Pódio', 'trofeu', podio)); }
    f.appendChild(botao('Equipes', 'nivel', configura)); f.appendChild(botao('QR do caso', 'celular', qr));
    if (document.documentElement.requestFullscreen) f.appendChild(botao('Tela cheia', 'cheia', function () { if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen().catch(function () { }); }));
    bar.appendChild(f); document.body.appendChild(bar); if (tm) mostraT(); mede();
  }
  function mede() { if (bar) document.documentElement.style.setProperty('--turma-h', bar.offsetHeight + 'px'); }
  window.addEventListener('resize', mede);

  /* depois de cada correção: quem acertou? */
  function premia(alvo) {
    if (!ativo() || !S.eq.length || !alvo) return; var j = alvo.querySelector('.premia'); if (j) j.remove(); cron(null);
    var p = el('div', 'premia'); p.appendChild(el('strong', null, 'Quem acertou?')); S.eq.forEach(function (x, i) { var b = el('button', null); b.type = 'button'; b.style.setProperty('--ec', x.c); b.appendChild(folha('#fff')); b.appendChild(document.createTextNode(x.n)); b.addEventListener('click', function () { if (b.dataset.ok) return; b.dataset.ok = '1'; b.disabled = true; soma(i, 10); }); p.appendChild(b); });
    var ref = alvo.querySelector('.veredito'); if (ref && ref.parentNode === alvo) ref.insertAdjacentElement('afterend', p); else alvo.insertBefore(p, alvo.children[Math.min(2, alvo.children.length)] || null);
  }
  /* um item por vez, para caber na tela do datashow sem rolar */
  function umPorVez(lista, rotulo) {
    if (!ativo() || innerWidth < 900 || !lista || lista.children.length < 2) return; var it = Array.prototype.slice.call(lista.children), i = 0; lista.classList.add('uv');
    var n = el('div', 'uv-n'), a = el('button', 'uv-b', '←'), z = el('button', 'uv-b', '→'), t = el('span', 'uv-t'); a.type = z.type = 'button'; a.setAttribute('aria-label', 'Anterior'); z.setAttribute('aria-label', 'Seguinte'); n.appendChild(a); n.appendChild(t); n.appendChild(z); lista.parentNode.insertBefore(n, lista);
    function vai(k) { i = Math.max(0, Math.min(it.length - 1, k)); it.forEach(function (x, j) { x.classList.toggle('uv-on', j === i); if (j === i && x.tagName === 'DETAILS') x.open = true; }); t.textContent = rotulo + ' ' + (i + 1) + ' de ' + it.length; a.disabled = i === 0; z.disabled = i === it.length - 1; }
    a.addEventListener('click', function () { vai(i - 1); }); z.addEventListener('click', function () { vai(i + 1); }); vai(0);
  }
  return { liga: function () { barra(); if (ativo() && !S.eq.length) configura(); }, barra: barra, premia: premia, umPorVez: umPorVez, ativo: ativo };
};
