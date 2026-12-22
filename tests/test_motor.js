/* Testes do motor de regras (node tests/test_motor.js). */
global.window = {}; const fs = require('fs'), path = require('path');
for (const f of ['dados', 'gabarito', 'conhecimento', 'motor']) eval(fs.readFileSync(path.join(__dirname, '../assets/js/' + f + '.js'), 'utf8'));
const K = window.GP_CON, M = window.GP_MOTOR, D = window.GP_DADOS;
let ok = 0, falhas = [];
function caso(p, s, o, q, x) { return { perfil: p, situacao: s, queixa: q == null ? 20 : q, experiencia: x == null ? 3 : x, outros: o == null ? 28 : o }; }
function tem(c, cod, alvo, ess) { return M.problemas(c).some(a => a.c === cod && (!alvo || a.alvo.indexOf(alvo) >= 0) && (ess == null || a.ess === ess)); }
function check(nome, cond) { if (cond) ok++; else falhas.push(nome); }
const jovemM = D.perfil.findIndex(p => p.idade < 40 && p.sexo === 'M' && !p.novo);
const idosaF = D.perfil.findIndex(p => p.idade >= 80 && p.sexo === 'F' && !p.novo);
const nO = D.outros.length - 24, nP = D.perfil.length - 9;
// Metformina: o mesmo bloco de situação muda de conduta conforme o perfil
check('metformina sem alerta renal em homem jovem com creatinina 1,9', !tem(caso(jovemM, 24), 'sp9', 'Metformina'));
check('metformina contraindicada em idosa com a mesma creatinina', tem(caso(idosaF, 24), 'sp9', 'Metformina', true));
check('glibenclamida evitada com TFG < 60', tem(caso(jovemM, 24), 'sp9', 'Glibenclamida', true));
// Exame trazido em "outras informações" ativa o contrato renal da situação
check('creatinina de outras informações + idade reduz dose de metformina', tem(caso(nP + 1, 2, nO + 0), 'sp5', 'Metformina', true));
check('sem o exame, nenhum alerta renal', !tem(caso(nP + 1, 2, 28), 'sp5', 'Metformina'));
check('relato de problema renal pede creatinina antes de decidir a dose', tem(caso(idosaF, 21, nO + 1), 'mo1', 'Metformina', true));
check('hemodiálise relatada contraindica metformina', tem(caso(jovemM, 2, nO + 16), 'sp9', 'Metformina', true));
// Teratogenicidade depende de sexo e idade do perfil
check('valproato em mulher em idade fértil', tem(caso(nP + 2, 29), 'sp9', 'Ácido valproico', true));
check('valproato em homem: sem alerta de teratogenicidade', !tem(caso(jovemM, 29), 'sp9', 'Ácido valproico'));
check('IECA em gestante', tem(caso(nP + 7, 12), 'sp9', 'Enalapril', true));
// Dose de RHZE pelo peso do perfil
check('RHZE subdose com 112 kg', tem(caso(nP + 4, 37), 'sp4', 'RHZE', true));
check('RHZE adequado com 47 kg', !tem(caso(nP + 5, 37), 'sp4', 'RHZE') && !tem(caso(nP + 5, 37), 'sp5', 'RHZE'));
// Interações entre blocos diferentes
check('varfarina (situação) + ginkgo (outras informações)', tem(caso(jovemM, 10, nO + 6), 'sp13', 'Varfarina + Ginkgo', true));
check('sinvastatina (situação) + claritromicina (outras informações)', tem(caso(jovemM, 14, nO + 17), 'sp13', 'Claritromicina', true));
check('tripla ameaça renal', tem(caso(jovemM, 31), 'sp13', 'Diclofenaco', true));
check('espironolactona + sal light', tem(caso(jovemM, 11, nO + 7), 'sp14', 'Espironolactona', true));
check('carbamazepina + contraceptivo', tem(caso(nP + 2, 41), 'sp13', 'Carbamazepina', true));
check('losartana + sal light', tem(caso(nP + 8, 24, nO + 7), 'sp14', 'Sal light', true));
check('quem planeja engravidar sem ácido fólico', tem(caso(nP + 2, 29, nO + 3), 'sp3', 'Planejamento', true));
check('corticoide só quando falta ar não pede prevenção de osteoporose', !tem(caso(nP + 1, 26), 'sp3', 'Prednisona'));
check('dose menor que 1 mg sem arredondar', M.problemas(caso(nP + 0, 25)).some(a => /0,25 mg/.test(a.e)));
// Metas individualizadas
check('PA 139/85 fora da meta em adulto (HAS 2025)', tem(caso(jovemM, 14), 're2', 'Hipertensão', true));
check('PA 139/85 aceitável em pessoa frágil de 84 anos', !tem(caso(nP + 0, 14), 're2', 'Hipertensão'));
check('Beers: benzodiazepínico em idoso, não em jovem', tem(caso(idosaF, 14), 'sp9', 'Clonazepam', true) && !tem(caso(jovemM, 14), 'sp9', 'Clonazepam'));
check('carga anticolinérgica em idoso', tem(caso(idosaF, 30), 'sp16', 'Carga anticolinérgica', true));
check('RAM: tosse da queixa com IECA da situação', tem(caso(jovemM, 12, 28, 2), 're3', 'Enalapril', true));
check('quedas (outras informações) + benzodiazepínico', tem(caso(jovemM, 14, nO + 2), 'sp9', 'Clonazepam', true));
// Compatibilidade do sorteio
check('situação exclusiva de mulher não combina com homem', !M.compativel(caso(jovemM, 41), D));
check('"tentando engravidar" não combina com gestante', !M.compativel(caso(nP + 7, 0, nO + 3), D));
{
  const imc = i => { const p = K.blocos.perfil[i]; return p.peso && p.altura ? p.peso / (p.altura * p.altura) : null; };
  const ob = K.blocos.situacao.map((s, i) => (s.cond || []).includes('obesidade') ? i : -1).filter(i => i >= 0);
  check('há situações com obesidade', ob.length >= 2);
  check('situação que cita obesidade no texto declara a condição', D.situacao.every((s, i) => !/obesidade/i.test(s.t) || ob.includes(i)));
  check('obesidade só combina com IMC de 30 ou mais', ob.every(s => D.perfil.every((p, i) => M.compativel({ perfil: i, situacao: s, queixa: 0, experiencia: 0, outros: 0 }, D) === (imc(i) >= 30))));
  let n = 0; D.perfil.forEach((p, i) => D.situacao.forEach((s, j) => D.outros.forEach((o, k) => { if (M.compativel({ perfil: i, situacao: j, outros: k }, D)) n++; })));
  check('total de combinações confere com a contagem uma a uma', M.total(D) === n * D.queixa.length * D.experiencia.length);
}
// Varredura: nenhum texto com marcador sem valor
let ruins = 0, contra = 0;
for (let i = 0; i < 6000; i++) {
  const c = { perfil: i % D.perfil.length, situacao: (i * 7) % D.situacao.length, queixa: (i * 13) % D.queixa.length, experiencia: (i * 17) % D.experiencia.length, outros: (i * 19) % D.outros.length };
  const L = M.problemas(c); if (L.some(a => a.c === 'sp9' && a.ess && L.some(b => b.alvo === a.alvo && (b.c === 'sp4' || b.c === 'sp5')))) contra++;
  L.forEach(a => { if (/\{|undefined|NaN|null/.test(a.e) || !a.alvo) ruins++; });
}
check('6.000 casos sem marcador vazio no texto', ruins === 0);
check('nenhum medicamento contraindicado com dose a ajustar ao mesmo tempo', contra === 0);
console.log(ok + '/' + (ok + falhas.length) + ' testes do motor passaram');
if (falhas.length) { console.log('Falhas:\n- ' + falhas.join('\n- ')); process.exit(1); }
