/* Gerador de Pacientes · arte do jogo: personagens, cena, instrumentos e medalhas em SVG original.
   Só desenha: não conhece regras, pontos nem gabarito. */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg', T = '#1b2433';
  var PELE = [['#f8d8bd', '#eebb97'], ['#edc19a', '#dba274'], ['#d49a6a', '#bd8050'], ['#b0764a', '#965f37'], ['#875535', '#6d4128'], ['#633f29', '#4c2f1e']];
  var CABELO = ['#2b1d14', '#4a2f1f', '#6f4727', '#191919', '#95602c', '#7a3420'], GRIS = ['#d6d8dc', '#b8bcc4', '#eceef0'];
  var ROUPA = [['#1f8a6f', '#17705a'], ['#3b7bbd', '#2f659c'], ['#e0634a', '#c04d36'], ['#8b6bbf', '#7155a3'], ['#e0a128', '#bf851a'], ['#2f4668', '#223552'], ['#d1668f', '#b34f77']];
  function escuro(h) { var n = parseInt(h.slice(1), 16); return '#' + [n >> 16, n >> 8 & 255, n & 255].map(function (v) { return ('0' + Math.round(v * 0.8).toString(16)).slice(-2); }).join(''); }
  function svg(vb, cls, dentro) { var s = document.createElementNS(NS, 'svg'); s.setAttribute('viewBox', vb); s.setAttribute('class', cls); s.setAttribute('aria-hidden', 'true'); s.setAttribute('focusable', 'false'); s.innerHTML = dentro; return s; }

  /* expressões: boca, sobrancelhas e abertura dos olhos */
  var EXP = {
    neutro: ['M88 114q12 7 24 0', 'M74 74q9-5 18 0M108 74q9-5 18 0'],
    feliz: ['M84 110q16 20 32 0q-16 6-32 0z', 'M74 71q9-8 18-1M108 70q9-7 18 1'],
    triste: ['M88 119q12-9 24 0', 'M74 76q10-7 18-8M108 68q8 1 18 8'],
    duvida: ['M90 116q8-4 20 1', 'M74 75q9-3 18 0M108 68q9-7 18-1'],
    dor: ['M86 116l5-5 5 5 5-5 5 5 5-5 4 5', 'M75 71l17 6M125 71l-17 6'],
    surpreso: ['M93 114a7 8 0 1 0 14 0a7 8 0 1 0-14 0z', 'M74 67q9-7 18-1M108 66q9-6 18 1']
  };
  function expressao(s, h) {
    if (!s) return; var e = EXP[h] || EXP.neutro, b = s.querySelector('.boca'), o = s.querySelector('.sobr'); if (!b) return;
    b.setAttribute('d', e[0]); b.setAttribute('fill', h === 'feliz' || h === 'surpreso' ? '#8c2f2a' : 'none'); o.setAttribute('d', e[1]); s.setAttribute('data-h', h);
  }

  /* cabelo: [atrás, frente] */
  function cabelo(est, c) {
    var d = escuro(c), H = {
      chanel: ['<path d="M52 88c-4-44 18-62 48-62s52 18 48 62c-1 18-3 32-8 42H60c-5-10-7-24-8-42z" fill="' + c + '"/>', '<path d="M58 84c0-30 18-44 42-44s42 14 42 44c-8-12-20-20-34-24-12 10-32 12-50 24z" fill="' + c + '"/>'],
      longo: ['<path d="M50 92c-4-48 18-68 50-68s54 20 50 68c0 26 6 52 10 70H40c4-18 10-44 10-70z" fill="' + c + '"/><path d="M52 120c-2 16-4 28-6 40M148 120c2 16 4 28 6 40" stroke="' + d + '" stroke-width="3" fill="none"/>', '<path d="M58 88c-2-32 16-48 42-48s44 16 42 48c-4-18-18-30-42-38-20 6-36 18-42 38z" fill="' + c + '"/>'],
      coque: ['<circle cx="100" cy="24" r="18" fill="' + c + '"/><path d="M86 20q14-10 28 0" stroke="' + d + '" stroke-width="2.5" fill="none"/><path d="M56 88c-4-38 16-56 44-56s48 18 44 56z" fill="' + c + '"/>', '<path d="M58 82c0-28 18-42 42-42s42 14 42 42c-10-18-24-24-42-24s-32 6-42 24z" fill="' + c + '"/>'],
      cacheado: ['<g fill="' + c + '"><circle cx="62" cy="58" r="20"/><circle cx="80" cy="40" r="20"/><circle cx="104" cy="34" r="20"/><circle cx="126" cy="44" r="20"/><circle cx="140" cy="62" r="19"/><circle cx="54" cy="82" r="18"/><circle cx="146" cy="84" r="18"/><circle cx="54" cy="106" r="16"/><circle cx="146" cy="108" r="16"/></g>', '<g fill="' + c + '"><circle cx="72" cy="56" r="13"/><circle cx="90" cy="48" r="13"/><circle cx="110" cy="48" r="13"/><circle cx="128" cy="56" r="13"/></g>'],
      rabo: ['<path d="M136 48c30-6 34 30 24 66-6-4-12-6-14-12 2-20 0-36-14-44z" fill="' + c + '"/><path d="M56 88c-4-38 16-56 44-56s48 18 44 56z" fill="' + c + '"/>', '<path d="M58 82c-2-28 16-42 42-42s44 14 42 42c-12-16-28-26-50-26-14 4-26 12-34 26z" fill="' + c + '"/><circle cx="140" cy="52" r="5" fill="#e0634a"/>'],
      black: ['<circle cx="100" cy="66" r="54" fill="' + c + '"/><g fill="' + d + '" opacity=".5"><circle cx="66" cy="42" r="3"/><circle cx="90" cy="24" r="3"/><circle cx="120" cy="26" r="3"/><circle cx="140" cy="52" r="3"/><circle cx="56" cy="72" r="3"/></g>', '<path d="M60 74c4-22 20-32 40-32s36 10 40 32c-12-12-26-16-40-16s-28 4-40 16z" fill="' + c + '"/>'],
      curto: ['', '<path d="M56 82c-4-34 14-50 44-50s48 16 44 50c-4-14-8-20-16-24-18 4-44 0-54-4-10 6-16 14-18 28z" fill="' + c + '"/>'],
      topete: ['', '<path d="M56 82c-2-28 8-40 22-44 8-14 44-16 56 2 10 8 12 24 10 42-4-12-8-18-14-22-20 2-36-2-50-8-14 6-20 14-24 30z" fill="' + c + '"/><path d="M80 40q18-10 40-2" stroke="' + d + '" stroke-width="2.5" fill="none"/>'],
      calvo: ['', '<path d="M56 92c-4-12-4-22 0-32 4 4 6 8 6 14zM144 92c4-12 4-22 0-32-4 4-6 8-6 14z" fill="' + c + '"/><path d="M80 48q20-8 40 0" stroke="#fff" stroke-width="3" opacity=".35" fill="none" stroke-linecap="round"/>'],
      crespo: ['', '<g fill="' + c + '"><circle cx="66" cy="58" r="12"/><circle cx="78" cy="46" r="13"/><circle cx="96" cy="40" r="14"/><circle cx="114" cy="42" r="13"/><circle cx="128" cy="50" r="12"/><circle cx="136" cy="62" r="10"/><circle cx="60" cy="72" r="8"/><circle cx="140" cy="74" r="8"/></g>'],
      lado: ['', '<path d="M56 84c-4-34 14-52 44-52s48 18 44 52c-3-12-6-18-12-24-26 2-44-2-52-12-4 14-14 20-24 36z" fill="' + c + '"/>']
    };
    return H[est] || H.curto;
  }

  /* personagem de meio corpo, 200 x 230 */
  function corpo(o) {
    var p = PELE[o.pele], r = o.roupa, cab = cabelo(o.cabelo, o.corCabelo), velho = o.idade >= 65, s = '';
    s += '<g class="todo"><g class="cab-atras">' + cab[0] + '</g>';
    s += '<g class="corpo"><path d="M20 232c0-52 26-72 80-72s80 20 80 72z" fill="' + r[0] + '"/>';
    if (o.gestante) s += '<ellipse cx="100" cy="212" rx="44" ry="20" fill="' + r[1] + '" opacity=".55"/>';
    if (o.jaleco) {
      s += '<path d="M20 232c0-52 26-72 80-72s80 20 80 72z" fill="#fff"/><path d="M76 162l24 34 24-34-10-6h-28z" fill="' + r[0] + '"/><path d="M76 162l24 40v30M124 162l-24 40" stroke="#c9d3dc" stroke-width="3" fill="none"/><path d="M76 160l-14 18 24 16M124 160l14 18-24 16" fill="#f2f6f9" stroke="#c9d3dc" stroke-width="2.5"/><rect x="128" y="200" width="28" height="22" rx="3" fill="none" stroke="#c9d3dc" stroke-width="2.5"/><path d="M134 192v14M140 194v12" stroke="' + r[0] + '" stroke-width="3" stroke-linecap="round"/>';
      s += '<rect x="42" y="196" width="26" height="18" rx="3" fill="' + (o.cracha || '#1f8a6f') + '"/><path d="M47 202h16M47 207h10" stroke="#fff" stroke-width="2"/>';
      if (o.acess === 'esteto') s += '<path d="M72 164c-6 26 4 40 18 42M128 164c6 22-2 34-10 40" stroke="#2f4668" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="116" cy="210" r="8" fill="#8fa0b5" stroke="#2f4668" stroke-width="3"/>';
      if (o.acess === 'gravata') s += '<path d="M92 176l8-6 8 6-8 8zM88 168l12 4-12 10zM112 168l-12 4 12 10z" fill="#e0634a"/>';
      if (o.acess === 'broche') s += '<path d="M56 180l3 6 7 1-5 5 1 7-6-3-6 3 1-7-5-5 7-1z" fill="#f2b632" stroke="#bf851a" stroke-width="1.5"/>';
    } else if (o.gola === 0) s += '<path d="M78 162q22 22 44 0" stroke="' + r[1] + '" stroke-width="7" fill="none"/>';
    else if (o.gola === 1) s += '<path d="M78 160l22 26 22-26-8 34-14-6-14 6z" fill="' + r[1] + '"/><g fill="#fff" opacity=".85"><circle cx="100" cy="202" r="2.6"/><circle cx="100" cy="216" r="2.6"/></g>';
    else s += '<path d="M78 162q22 18 44 0" stroke="#fff" stroke-width="5" fill="none"/><path d="M26 206h148M22 222h156" stroke="' + r[1] + '" stroke-width="6" opacity=".7"/>';
    s += '</g><g class="cabeca"><path d="M86 130h28v26q-14 14-28 0z" fill="' + p[1] + '"/>';
    s += '<ellipse cx="57" cy="92" rx="9" ry="12" fill="' + p[1] + '"/><ellipse cx="143" cy="92" rx="9" ry="12" fill="' + p[1] + '"/>';
    if (o.brinco) s += '<circle cx="56" cy="107" r="3.4" fill="#f2b632"/><circle cx="144" cy="107" r="3.4" fill="#f2b632"/>';
    s += '<path d="M58 84c0-32 18-46 42-46s42 14 42 46c0 36-18 58-42 58s-42-22-42-58z" fill="' + p[0] + '"/>';
    s += '<g class="bochecha" fill="#e8745e" opacity=".22"><ellipse cx="72" cy="106" rx="9" ry="6"/><ellipse cx="128" cy="106" rx="9" ry="6"/></g>';
    if (velho) s += '<path d="M80 58q20-5 40 0M84 65q16-3 32 0M70 100q-4 5-3 10M130 100q4 5 3 10M78 116q-3 6 0 12M122 116q3 6 0 12" stroke="' + p[1] + '" stroke-width="2.4" fill="none" stroke-linecap="round"/>';
    if (o.barba) s += '<path d="M62 104c4 30 20 42 38 42s34-12 38-42c-6 6-14 4-22 2q-16-6-32 0c-8 2-16 4-22-2z" fill="' + o.corCabelo + '" opacity="' + (o.barba === 1 ? 1 : 0.35) + '"/>';
    if (o.bigode) s += '<path d="M80 108q10-8 20-1 10-7 20 1-10 4-20 1-10 3-20-1z" fill="' + o.corCabelo + '"/>';
    s += '<g class="olhos"><ellipse cx="83" cy="89" rx="8" ry="' + (velho ? 7 : 8.4) + '" fill="#fff"/><ellipse cx="117" cy="89" rx="8" ry="' + (velho ? 7 : 8.4) + '" fill="#fff"/><g class="iris"><circle cx="84" cy="90" r="4.8" fill="' + o.olho + '"/><circle cx="116" cy="90" r="4.8" fill="' + o.olho + '"/><circle cx="85.6" cy="88" r="1.7" fill="#fff"/><circle cx="117.6" cy="88" r="1.7" fill="#fff"/></g></g>';
    s += '<g class="palpebras" fill="' + p[1] + '"><ellipse cx="83" cy="89" rx="9" ry="9"/><ellipse cx="117" cy="89" rx="9" ry="9"/></g>';
    if (o.sexo === 'F' && !velho) s += '<path d="M74 85l-5-3M126 85l5-3" stroke="' + T + '" stroke-width="2.4" stroke-linecap="round"/>';
    if (o.olheira) s += '<path d="M76 100q7 4 14 0M110 100q7 4 14 0" stroke="#7a5a78" stroke-width="3" opacity=".5" fill="none" stroke-linecap="round"/>';
    s += '<path class="sobr" stroke="' + (velho ? '#8d929b' : escuro(o.corCabelo)) + '" stroke-width="4" fill="none" stroke-linecap="round" d="' + EXP.neutro[1] + '"/>';
    s += '<path d="M99 92q-6 10 2 12" stroke="' + p[1] + '" stroke-width="3" fill="none" stroke-linecap="round"/>';
    s += '<path class="boca" stroke="#7a2f28" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round" d="' + EXP.neutro[0] + '"/>';
    s += '<g class="cab-frente">' + cab[1] + '</g>';
    if (o.oculos) s += '<g fill="#dff1f8" fill-opacity=".35" stroke="' + (o.corOculos || T) + '" stroke-width="3.2"><rect x="69" y="78" width="27" height="23" rx="' + (o.oculos === 2 ? 5 : 11) + '"/><rect x="104" y="78" width="27" height="23" rx="' + (o.oculos === 2 ? 5 : 11) + '"/><path d="M96 88h8M69 87l-11-3M131 87l11-3" fill="none"/></g>';
    if (o.chapeu === 'palha') s += '<path d="M34 56q66-22 132 0-16 12-66 12T34 56z" fill="#e3bd6a" stroke="#b98f3c" stroke-width="2.5"/><path d="M66 52c0-26 12-34 34-34s34 8 34 34q-34 8-68 0z" fill="#ecca80" stroke="#b98f3c" stroke-width="2.5"/><path d="M66 48q34 9 68 0v6q-34 9-68 0z" fill="#c0563f"/>';
    if (o.chapeu === 'bone') s += '<path d="M58 60c0-26 16-36 42-36s42 10 42 36q-42-10-84 0z" fill="' + r[1] + '"/><path d="M58 60q42-14 88-2 14 4 18 10-26-6-52-6-30 0-54-2z" fill="' + escuro(r[1]) + '"/>';
    s += '</g><g class="mao" fill="' + p[0] + '" stroke="' + p[1] + '" stroke-width="2.5"><path d="M150 236c2-26 8-40 18-44 10-2 16 8 12 20l-8 26z" fill="' + (o.jaleco ? '#fff' : r[0]) + '" stroke="' + (o.jaleco ? '#c9d3dc' : r[1]) + '"/><path d="M160 192c-4-12-2-22 2-24s6 4 6 10c2-8 8-8 8-1 4-4 8 0 6 6 3 0 4 4 1 9-4 8-14 12-23 0z"/></g></g>';
    if (o.andador) s += '<g class="andador" stroke="#8fa0b5" stroke-width="6" fill="none" stroke-linecap="round"><path d="M18 236v-44q0-10 10-10h30M42 236v-54"/><path d="M20 182h24" stroke="#2f4668" stroke-width="9"/></g>';
    return s + '<g class="fx"></g>';
  }
  function escolhe(L, n) { return L[((n % L.length) + L.length) % L.length]; }
  /* características saem do próprio texto do perfil; o resto é sorteado de forma fixa pelo número do perfil */
  function doPaciente(i, p, tx, tags) {
    var t = (tx || '').toLowerCase(), F = p.sexo === 'F', v = p.idade >= 62, n = i * 7 + 3;
    return { sexo: p.sexo, idade: p.idade || 40, pele: (i * 5 + 1) % 6, corCabelo: v ? escolhe(GRIS, i) : (p.idade > 50 && i % 3 === 0 ? '#9b8f88' : escolhe(CABELO, n)),
      cabelo: F ? escolhe(v ? ['coque', 'chanel', 'cacheado', 'curto'] : ['longo', 'cacheado', 'rabo', 'chanel', 'black', 'coque'], i) : escolhe(v ? ['calvo', 'lado', 'curto', 'crespo'] : ['curto', 'topete', 'crespo', 'lado', 'black'], i),
      roupa: escolhe(ROUPA, i * 3 + 1), gola: i % 3, olho: escolhe(['#3a2618', '#5b3a1e', '#2d4a3a', '#33475f'], i), brinco: F && i % 2 === 0,
      oculos: (tags && tags.visao) || p.idade >= 70 ? 1 + i % 2 : (i % 6 === 0 ? 2 : 0), barba: !F && i % 5 === 1 ? 1 : (!F && i % 5 === 3 ? 2 : 0), bigode: !F && v && i % 4 === 2,
      chapeu: /agricultor|lavrador|pescador/.test(t) ? 'palha' : (!F && /pedreiro|motorista|entregador|\bgari\b|mec[âa]nico/.test(t) ? 'bone' : ''),
      gestante: !!(tags && tags.gestante), andador: /andador/.test(t), olheira: /insônia|madrugada|não dorme/.test(t) };
  }
  var EU0 = { pele: 2, cabelo: 'chanel', cor: 1, roupa: 0, oculos: 0, acess: '' };
  var EST_EU = ['chanel', 'longo', 'coque', 'cacheado', 'rabo', 'black', 'curto', 'topete', 'crespo', 'lado', 'calvo'];
  function doFarmaceutico(e, nivel) { e = e || EU0; return { jaleco: true, sexo: '', idade: 28, pele: e.pele, corCabelo: CABELO.concat(GRIS)[e.cor] || CABELO[1], cabelo: e.cabelo, roupa: ROUPA[e.roupa] || ROUPA[0], olho: '#3a2618', oculos: e.oculos, acess: e.acess, cracha: ['#8fa0b5', '#1f8a6f', '#3b7bbd', '#8b6bbf', '#e0634a', '#d99a1e'][nivel || 0] }; }
  function personagem(o, cls, rosto) { return svg(rosto ? '32 4 136 136' : '0 0 200 232', 'pers ' + (cls || ''), corpo(o)); }

  /* sintomas da queixa, em tom respeitoso: o sinal aparece, a pessoa não vira piada */
  var SINT = [['zzz', /dormir|ins[ôo]nia/], ['tosse', /tosse|resfriad/], ['nariz', /espirro|nariz|congest[ãa]o nasal|coriza/], ['febre', /febre|garganta/], ['cabeca', /cabe[çc]a/], ['enjoo', /enjoo|gases|est[ôo]mago|gorduros|c[óo]lica|diarr|comer bastante/], ['coca', /co[çc]|prurid|mancha|micose|picad|piolho|dermatite|caspa/], ['dor', /dor\b|dores|dolorid|torcicolo|queimadura|corte/]];
  function sintoma(tx) { tx = (tx || '').toLowerCase(); for (var i = 0; i < SINT.length; i++) if (SINT[i][1].test(tx)) return SINT[i][0]; return ''; }
  var FX = {
    zzz: '<g class="fx-z" fill="#3b7bbd" font-family="Inter,sans-serif" font-weight="700"><text x="146" y="50" font-size="20">z</text><text x="160" y="34" font-size="26">z</text><text x="178" y="16" font-size="32">z</text></g>',
    tosse: '<g class="fx-t" fill="none" stroke="#8fa0b5" stroke-width="4" stroke-linecap="round"><path d="M132 118q12-4 22 2"/><path d="M134 128q14 2 24 10"/><path d="M128 136q8 6 14 16"/></g>',
    nariz: '<g class="fx-t" fill="#8cc8ea"><path d="M108 104q6 8 0 12-6-4 0-12z"/><circle cx="150" cy="108" r="4"/><circle cx="160" cy="118" r="3"/><circle cx="148" cy="124" r="3"/></g>',
    febre: '<g><ellipse cx="72" cy="106" rx="13" ry="9" fill="#e0482f" opacity=".45"/><ellipse cx="128" cy="106" rx="13" ry="9" fill="#e0482f" opacity=".45"/><path class="fx-g" d="M134 58q9 13 0 18-9-5 0-18z" fill="#8cc8ea"/><g class="fx-o" stroke="#e0634a" stroke-width="4" fill="none" stroke-linecap="round"><path d="M46 40q-8-8 0-16t0-16"/><path d="M154 40q8-8 0-16t0-16"/></g></g>',
    cabeca: '<g class="fx-o" fill="#f2b632" stroke="#bf851a" stroke-width="2"><path d="M40 40l14 8-6 4 12 10-18-7 5-4z"/><path d="M160 40l-14 8 6 4-12 10 18-7-5-4z"/></g>',
    enjoo: '<g><path d="M58 84c0-32 18-46 42-46s42 14 42 46c0 36-18 58-42 58s-42-22-42-58z" fill="#9dc26a" opacity=".28"/><path class="fx-o" d="M150 40c-10 0-10 14 2 14 16 0 16-24-2-26-22-2-24 34 2 38" stroke="#7da04e" stroke-width="4" fill="none" stroke-linecap="round"/></g>',
    coca: '<g class="fx-o" stroke="#e0634a" stroke-width="4" stroke-linecap="round"><path d="M164 164l12-8M168 176l14-2M160 154l6-12"/></g>',
    dor: '<g class="fx-o" fill="none" stroke="#e0634a" stroke-width="4" stroke-linecap="round"><path d="M34 168l-14-10M30 182l-16-2M44 156l-6-16"/><circle cx="50" cy="184" r="12" fill="#e0634a" fill-opacity=".25"/></g>'
  };
  function mostraSintoma(s, id) { if (!s) return; var g = s.querySelector('.fx'); g.innerHTML = FX[id] || ''; s.setAttribute('data-fx', id || ''); }

  /* consultório: janela com o céu da hora real, relógio certo, estante e mesa */
  function sala() {
    var d = new Date(), h = d.getHours(), m = d.getMinutes(), noite = h >= 18 || h < 5, tarde = h >= 16 && h < 18;
    var ceu = noite ? '#24365c' : (tarde ? '#f7c08a' : '#bfe3f3'), cor = ['#1f8a6f', '#e0634a', '#3b7bbd', '#e0a128', '#8b6bbf', '#d1668f'];
    var s = '<rect width="480" height="300" fill="#f6efdf"/><path d="M0 0h480v26H0z" fill="#eadfc6"/><path d="M0 214h480v86H0z" fill="#d9c7a3"/><path d="M0 214h480" stroke="#c4b087" stroke-width="4"/>';
    for (var i = 0; i < 12; i++) s += '<path d="M' + (i * 40) + ' 26v188" stroke="#efe5cf" stroke-width="2"/>';
    s += '<g><rect x="26" y="48" width="112" height="92" rx="5" fill="' + ceu + '"/><clipPath id="jan"><rect x="26" y="48" width="112" height="92" rx="5"/></clipPath><g clip-path="url(#jan)">';
    s += noite ? '<circle cx="110" cy="72" r="12" fill="#f8f2cf"/><g class="estrelinhas" fill="#fff"><circle cx="46" cy="64" r="1.8"/><circle cx="66" cy="84" r="1.6"/><circle cx="84" cy="60" r="1.8"/><circle cx="56" cy="104" r="1.4"/></g>' : '<circle cx="110" cy="74" r="14" fill="#f9d451"/><g class="nuvem" fill="#fff"><ellipse cx="56" cy="78" rx="18" ry="8"/><ellipse cx="66" cy="72" rx="12" ry="9"/></g><g class="nuvem n2" fill="#fff" opacity=".8"><ellipse cx="20" cy="100" rx="16" ry="7"/><ellipse cx="28" cy="95" rx="10" ry="7"/></g>';
    s += '<path d="M26 140V122q18-14 34 0 20-20 42-2 18-12 36 2v18z" fill="' + (noite ? '#1c3d3a' : '#7cbf8e') + '"/><path d="M96 140v-32q0-16 0 0" stroke="#7a5a35" stroke-width="4"/><path d="M96 106q-16-12-20 2M96 106q-6-18-20-12M96 106q14-14 22 0M96 106q4-18 18-14" stroke="' + (noite ? '#2b6a55' : '#2f8f5b') + '" stroke-width="4" fill="none" stroke-linecap="round"/></g><rect x="26" y="48" width="112" height="92" rx="5" fill="none" stroke="#fff" stroke-width="7"/><path d="M82 48v92M26 94h112" stroke="#fff" stroke-width="5"/><path d="M18 144h128" stroke="#e2d4b4" stroke-width="8" stroke-linecap="round"/></g>';
    s += '<g transform="translate(240 66)"><circle r="25" fill="#fff" stroke="#2f4668" stroke-width="5"/><path d="M0-19v4M0 15v4M-19 0h4M15 0h4" stroke="#2f4668" stroke-width="2.5"/><path d="M0 0v-10" stroke="#2f4668" stroke-width="4" stroke-linecap="round" transform="rotate(' + ((h % 12) * 30 + m / 2) + ')"/><path d="M0 0v-15" stroke="#2f4668" stroke-width="3" stroke-linecap="round" transform="rotate(' + (m * 6) + ')"/><g class="seg"><path d="M0 4v-20" stroke="#e0634a" stroke-width="1.6"/></g><circle r="2.6" fill="#e0634a"/></g>';
    s += '<g><rect x="322" y="40" width="136" height="158" rx="5" fill="#b98a55"/><rect x="329" y="47" width="122" height="144" fill="#8f6538"/><path d="M329 92h122M329 140h122" stroke="#b98a55" stroke-width="7"/>';
    [88, 136, 191].forEach(function (y, l) { var x = 334; for (var k = 0; x < 436; k++) { var w = 12 + ((k * 7 + l * 5) % 3) * 5, a = 20 + ((k * 5 + l * 3) % 3) * 5, c = cor[(k + l * 2) % 6]; s += (k + l) % 3 === 2 ? '<rect x="' + x + '" y="' + (y - a + 6) + '" width="' + w + '" height="' + (a - 6) + '" rx="3" fill="#fff"/><rect x="' + (x + 2) + '" y="' + (y - a) + '" width="' + (w - 4) + '" height="7" rx="2" fill="' + c + '"/>' : '<rect x="' + x + '" y="' + (y - a) + '" width="' + w + '" height="' + a + '" rx="1.5" fill="' + c + '"/><rect x="' + (x + 2) + '" y="' + (y - a / 2) + '" width="' + (w - 4) + '" height="5" fill="#fff" opacity=".8"/>'; x += w + 3; } });
    s += '</g><g transform="translate(176 118)"><rect width="110" height="62" rx="4" fill="#fff" stroke="#d9c7a3" stroke-width="3"/><path d="M12 16h54M12 28h70M12 40h44" stroke="#c9d3dc" stroke-width="4" stroke-linecap="round"/><path d="M84 38h16M92 30v16" stroke="#1f8a6f" stroke-width="6" stroke-linecap="round"/></g>';
    s += '<g class="planta"><path d="M20 236c-6-26-2-40 6-58M28 236c0-24 8-38 22-48M24 236c-10-16-18-22-26-26" stroke="#2f8f5b" stroke-width="8" stroke-linecap="round" fill="none"/></g><path d="M4 232h44l-6 34H10z" fill="#e0634a"/>';
    return svg('0 0 480 300', 'sala-svg', s).outerHTML;
  }
  function mesa() { return svg('0 0 480 70', 'mesa-svg', '<path d="M0 14h480v56H0z" fill="#a87543"/><path d="M0 14h480" stroke="#8f6135" stroke-width="3"/><rect y="4" width="480" height="13" rx="3" fill="#c08d57"/><g transform="translate(196 -14)"><rect width="66" height="26" rx="2" fill="#fff" stroke="#c9d3dc" stroke-width="2" transform="rotate(-5 33 13)"/><path d="M12 6l34-3M13 13l40-4" stroke="#c9d3dc" stroke-width="2.5"/><path class="caneta" d="M58 14l18-22" stroke="#e0634a" stroke-width="5" stroke-linecap="round"/></g><g transform="translate(290 -20)"><rect width="22" height="28" rx="4" fill="#f28c3a"/><rect x="-2" y="-7" width="26" height="9" rx="2" fill="#fff"/><rect x="3" y="8" width="16" height="12" fill="#fff"/></g>').outerHTML; }

  /* instrumentos: mostram o valor medido, sem revelar se está na meta */
  function medidor(id, val) {
    var n = parseFloat(String(val).replace(',', '.')) || 0, vt = String(val).split(' ')[0];
    function visor(x, y, w, tx, c) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="26" rx="4" fill="' + (c || '#cfe5cf') + '"/><text x="' + (x + w / 2) + '" y="' + (y + 19) + '" text-anchor="middle" font-family="JetBrains Mono,monospace" font-size="17" fill="#1b2433">' + tx + '</text>'; }
    if (id === 'pa') { var a = -135 + Math.min(240, n) * 270 / 240, tk = ''; for (var i = 0; i <= 12; i++) tk += '<path d="M0-31v' + (i % 3 ? 4 : 8) + '" stroke="#1b2433" stroke-width="2" transform="rotate(' + (-135 + i * 22.5) + ')"/>'; return svg('0 0 110 96', 'med', '<path d="M72 70c18 6 22 18 34 18" stroke="#2f4668" stroke-width="6" fill="none"/><ellipse cx="98" cy="86" rx="10" ry="8" fill="#2f4668"/><g transform="translate(46 48)"><circle r="42" fill="#fff" stroke="#2f4668" stroke-width="7"/>' + tk + '<g class="agulha" style="--a:' + a + 'deg"><path d="M0 6L0-28" stroke="#e0634a" stroke-width="4" stroke-linecap="round"/></g><circle r="5" fill="#2f4668"/><text y="24" text-anchor="middle" font-size="9" font-family="Inter,sans-serif" fill="#6b7280">mmHg</text></g>'); }
    if (/^(gj|gpp|gc|hba1c)$/.test(id)) return svg('0 0 110 96', 'med', '<rect x="22" y="4" width="66" height="78" rx="14" fill="#3b7bbd"/><rect x="28" y="12" width="54" height="36" rx="5" fill="#2f659c"/>' + visor(31, 17, 48, vt) + '<circle cx="55" cy="64" r="8" fill="#fff"/><rect x="49" y="80" width="12" height="14" rx="2" fill="#fff" stroke="#c9d3dc" stroke-width="2"/><path class="gota" d="M55 82q6 7 0 11-6-4 0-11z" fill="#d23b2a"/>');
    if (id === 'fc') return svg('0 0 110 96', 'med', '<g class="bate" style="--t:' + (60 / Math.max(35, n)).toFixed(2) + 's"><path d="M55 78S20 56 20 32a18 18 0 0 1 35-8 18 18 0 0 1 35 8c0 24-35 46-35 46z" fill="#e0482f"/></g><path class="ecg" d="M4 46h28l6-14 9 32 8-24 5 6h46" stroke="#fff" stroke-width="4" fill="none" stroke-linejoin="round"/>');
    if (id === 'imc') return svg('0 0 110 96', 'med', '<rect x="8" y="52" width="94" height="34" rx="8" fill="#8fa0b5"/><rect x="8" y="48" width="94" height="30" rx="8" fill="#dfe6ec"/><g fill="#8fa0b5"><ellipse cx="34" cy="62" rx="10" ry="6"/><ellipse cx="76" cy="62" rx="10" ry="6"/></g><rect x="34" y="10" width="42" height="30" rx="5" fill="#2f4668"/>' + visor(37, 12, 36, vt));
    if (id === 'tfg' || id === 'rac') return svg('0 0 110 96', 'med', '<g class="flutuaz"><path d="M44 14c-22-6-34 14-30 36s20 36 32 26c8-8-2-16 0-26s10-32-2-36z" fill="#c65a4a"/><path d="M66 14c22-6 34 14 30 36S76 86 64 76c-8-8 2-16 0-26s-10-32 2-36z" fill="#c65a4a"/><path d="M42 40q10 4 10 20v34M68 40q-10 4-10 20v34" stroke="#f2b632" stroke-width="5" fill="none" stroke-linecap="round"/></g>');
    if (id === 'act' || id === 'phq' || id === 'bai' || id === 'dor') return svg('0 0 110 96', 'med', '<rect x="26" y="12" width="58" height="78" rx="6" fill="#c08d57"/><rect x="32" y="20" width="46" height="64" fill="#fff"/><rect x="42" y="6" width="26" height="14" rx="4" fill="#8fa0b5"/>' + visor(37, 26, 36, vt, '#e7eef6') + '<path d="M38 62h34M38 70h34M38 78h20" stroke="#c9d3dc" stroke-width="4" stroke-linecap="round"/>');
    var cor = { ldl: '#e0a128', ct: '#e0a128', hdl: '#e0a128', tg: '#e0a128', k: '#8b6bbf', na: '#3b7bbd', rni: '#3b7bbd', hb: '#d23b2a' }[id] || '#1f8a6f';
    return svg('0 0 110 96', 'med', '<rect x="44" y="6" width="22" height="80" rx="11" fill="#fff" stroke="#8fa0b5" stroke-width="3"/><clipPath id="tb' + id + '"><rect x="46" y="8" width="18" height="76" rx="9"/></clipPath><g clip-path="url(#tb' + id + ')"><rect class="nivelt" x="44" y="38" width="22" height="50" fill="#c4362a"/><circle class="bolha" cx="52" cy="78" r="2.6" fill="#fff" opacity=".6"/><circle class="bolha b2" cx="59" cy="82" r="2" fill="#fff" opacity=".6"/></g><rect x="40" y="2" width="30" height="14" rx="4" fill="' + cor + '"/><rect x="48" y="50" width="14" height="20" fill="#fff" opacity=".9"/>');
  }
  /* medalha de conquista: forma e cor pela raridade */
  function medalha(raridade, icone, tem) {
    var c = tem ? { bronze: ['#d08a4e', '#a9662f', '#f3d3b3'], prata: ['#aab6c4', '#7f8d9e', '#eef2f6'], ouro: ['#f2b632', '#bf851a', '#fdeebd'] }[raridade] : ['#ddd7c9', '#c9c1ae', '#f3f0e8'], pt = '';
    for (var i = 0; i < 24; i++) { var r = i % 2 ? 30 : 34, a = i * Math.PI / 12; pt += (i ? 'L' : 'M') + (40 + r * Math.sin(a)).toFixed(1) + ' ' + (38 - r * Math.cos(a)).toFixed(1); }
    return svg('0 0 80 92', 'medalha', '<path d="M24 60l-8 28 14-6 8 10 6-26zM56 60l8 28-14-6-8 10-6-26z" fill="' + (tem ? '#1f8a6f' : '#c9c1ae') + '"/><path d="' + pt + 'z" fill="' + c[0] + '" stroke="' + c[1] + '" stroke-width="2"/><circle cx="40" cy="38" r="24" fill="' + c[2] + '" stroke="' + c[1] + '" stroke-width="2"/><svg x="25" y="23" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="' + (tem ? '#5a3a10' : '#8a8474') + '" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + icone + '</svg>' + (tem ? '<path class="reflexo" d="M22 26q8-12 22-10" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>' : ''));
  }
  window.GP_ARTE = { svg: svg, personagem: personagem, doPaciente: doPaciente, doFarmaceutico: doFarmaceutico, EU0: EU0, EST_EU: EST_EU, PELE: PELE, CABELO: CABELO.concat(GRIS), ROUPA: ROUPA, expressao: expressao, sintoma: sintoma, mostraSintoma: mostraSintoma, sala: sala, mesa: mesa, medidor: medidor, medalha: medalha };
})();
