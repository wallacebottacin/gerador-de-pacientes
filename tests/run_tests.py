"""Testes automatizados do Gerador de Pacientes (navegador real, via Playwright).

Uso:  python tests/run_tests.py            (usa o Chromium do Playwright)
      CHROME=/caminho/chrome python tests/run_tests.py
Sai com código 1 se algum teste falhar.
"""
import pathlib, functools, http.server, json, os, re, socketserver, subprocess, sys, threading
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comum

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = int(os.environ.get('PORT', '8797'))
results = []


def serve():
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.TCPServer(('127.0.0.1', PORT), functools.partial(Q, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def check(name, cond, info=''):
    results.append((name, bool(cond)))
    print(('  OK  ' if cond else 'FALHOU') + f'  {name}' + (f'  [{info}]' if info and not cond else ''))


# Páginas de leitura: existem, estão no sitemap, são legíveis sem JavaScript e seguem os dados do aplicativo
def _paginas_de_leitura():
    import pathlib, re as _re
    raiz = pathlib.Path(__file__).resolve().parent.parent; mapa = (raiz / 'sitemap.xml').read_text(encoding='utf-8')
    fluxo = next((raiz / '.github/workflows').glob('*.yml')).read_text(encoding='utf-8')
    for slug in ['problemas-da-farmacoterapia', 'casos-clinicos/diabetes-hipertensao-doenca-renal', 'casos-clinicos/fibrilacao-atrial-varfarina-idosa', 'casos-clinicos/hipotireoidismo-gestante', 'casos-clinicos/epilepsia-valproato-planeja-gravidez', 'casos-clinicos/asma-sem-controle', 'casos-clinicos/pos-infarto-diabetes-obesidade', 'casos-clinicos/dpoc-betabloqueador', 'casos-clinicos']:
        h = (raiz / slug / 'index.html').read_text(encoding='utf-8')
        texto = _re.sub(r'<[^>]+>', ' ', h[h.index('<main'):h.index('</main>')])
        check('página ' + slug + ': no sitemap, publicada e com texto no HTML', f'/{slug}/</loc>' in mapa and slug.split('/')[0] in fluxo and len(texto.split()) > 300 and h.count('<h1') == 1)
    ini = (raiz / 'index.html').read_text(encoding='utf-8')
    check('resumo do produto na página inicial', 'id="em-resumo"' in ini and 'Quanto custa' in ini)

_paginas_de_leitura()

def ler(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def dados():
    s = ler('assets/js/dados.js')
    return json.loads(s[s.index('{'):s.rindex('}') + 1])


def main():
    srv = serve()
    errors = []
    antes, antes_g = ler('assets/js/dados.js'), ler('assets/js/gabarito.js')
    subprocess.run([sys.executable, os.path.join(ROOT, 'tools/gen_dados.py')], check=True, capture_output=True)
    subprocess.run([sys.executable, os.path.join(ROOT, 'tools/gen_gabarito.py')], check=True, capture_output=True)
    antes_k = ler('assets/js/conhecimento.js')
    subprocess.run([sys.executable, os.path.join(ROOT, 'tools/gen_conhecimento.py')], check=True, capture_output=True)
    check('dados.js, gabarito.js e conhecimento.js em dia com tools/', ler('assets/js/dados.js') == antes and ler('assets/js/gabarito.js') == antes_g and ler('assets/js/conhecimento.js') == antes_k)
    mt = subprocess.run(['node', os.path.join(ROOT, 'tests/test_motor.js')], capture_output=True, text=True)
    check('motor de regras: ' + (mt.stdout.strip().splitlines() or ['sem saída'])[-1 if mt.returncode == 0 else 0], mt.returncode == 0)
    if mt.returncode: print(mt.stdout, mt.stderr)
    D = dados()
    check('todos os blocos têm conteúdo', all(len(D[k]) > 10 for k in ['perfil', 'situacao', 'queixa', 'experiencia', 'outros']))
    check('todo perfil tem sexo e idade', all(p['sexo'] in ('F', 'M') and p['idade'] for p in D['perfil']))
    check('toda situação clínica tem condição crônica', all(s['cron'] for s in D['situacao']))
    check('nenhum trecho com HTML', not any('<' in x['t'] for k in D for x in D[k]))
    todos = '\n'.join(x['t'] for k in D for x in D[k])
    for erro in ['Arcabose', '400 mg/jato', 'inti-inflamat', 'garganda', 'Se. Alex', '1437/82']:
        check(f'erro corrigido: "{erro}"', erro not in todos)
    textos = todos + ler('index.html') + ler('assets/js/consultorio.js') + ler('assets/js/gabarito.js') + ler('assets/js/conhecimento.js') + ler('assets/js/motor.js') + ler('docs/matriz-de-cruzamentos.md') + ler('privacidade/index.html') + ler('termos/index.html') + ler('README.md') + ler('NOTICE.md')
    check('nenhum travessão (em dash)', '\u2014' not in textos)
    html = ler('index.html')
    json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S).group(1))
    check('JSON-LD válido', True)
    check('meta description entre 70 e 170 caracteres', 70 <= len(re.search(r'name="description" content="([^"]+)"', html).group(1)) <= 170)


    with sync_playwright() as p:
        kw = {'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}
        b = p.chromium.launch(**kw)
        ctx = b.new_context(viewport={'width': 1280, 'height': 900})
        ctx.route(re.compile(r'gc\.zgo\.at|goatcounter\.com'), lambda r: r.fulfill(status=200, content_type='text/javascript', body=''))
        ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=f'http://127.0.0.1:{PORT}')
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errors.append(str(e)))
        pg.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
        base = f'http://127.0.0.1:{PORT}/'
        pg.goto(base); pg.wait_for_timeout(200)
        check('início com número de combinações', re.search(r'\d{3}\.\d{3}\.\d{3}', pg.locator('#v-inicio .nComb').first.inner_text()))
        check('logotipo do Lab Coral no cabeçalho', pg.locator('header .lc img[src*="labcoral"]').count() == 1)
        check('rodapé com INPI, TRL e e-mail', all(x in pg.locator('footer.rp').inner_text() for x in ['BR512022003359-3', 'TRL 9', 'wallace.bottacin@ufpe.br']))

        # Gabarito: casos conhecidos
        g = pg.evaluate("""() => { const A = GP_APP, cod = c => A.gabarito(A.lerCodigo(c)).map(x => x.c + (x.ess ? '!' : ''));
          return { c0: cod('0-0-0-0-0'), gest: cod('3-c-0-0-0'), idoso: cod('1-e-0-0-0'), alc: cod('6-0-0-0-0'), xr: cod('0-3-0-1-0'), aine: cod('0-1-0-0-10'),
                   bup: cod('0-c-z-0-0'), concil: cod('0-g-0-0-0') }; }""")
        check('caso 0: diurético à noite, dislipidemia sem tratamento', 'ad4!' in g['c0'] and 'sp1!' in g['c0'])
        check('gestante com IECA, BRA e estatina: contraindicado', g['gest'].count('sp9!') >= 2)
        check('pessoa idosa com clonazepam: Beers', 'sp9!' in g['idoso'])
        check('álcool diário com metformina: interação', 'sp14!' in g['alc'])
        check('triturar metformina XR: forma incorreta', 'ad3!' in g['xr'])
        check('alergia a anti-inflamatório com ibuprofeno', 'sp9!' in g['aine'])
        check('insônia com bupropiona: reação adversa', 're3!' in g['bup'])
        check('duas prescrições: duplicidade entre prescrições', 'cm3!' in g['concil'])
        par = pg.evaluate("() => GP_APP.parametros(GP_APP.lerCodigo('0-0-0-0-0')).map(p => p.id + ':' + p.cls)")
        check('parâmetros do caso 0 (PA, glicemia, LDL)', 'pa:acima' in par and 'gj:acima' in par and 'ldl:acima' in par, str(par))
        imc = pg.evaluate("() => GP_APP.imc(GP_APP.perfil(GP_APP.lerCodigo('0-0-0-0-0')))")
        check('IMC da Sra. Helena (87 kg, 1,74 m) = 28,7, pessoa idosa: sobrepeso', abs(imc['v'] - 28.7) < 0.05 and imc['cl'] == 'Sobrepeso')
        cond = pg.evaluate("() => [GP_APP.conduta(GP_APP.lerCodigo('0-0-m-0-0')).cod, GP_APP.conduta(GP_APP.lerCodigo('0-0-h-0-0')).cod, GP_APP.conduta(GP_APP.lerCodigo('0-0-1-0-0')).cod]")
        check('condutas: cefaleia súbita urgente, diarreia grave urgente, micose na farmácia', cond == ['u', 'u', 'f'], str(cond))
        varre = pg.evaluate("""() => { const A = GP_APP; let erro = 0, vazios = 0;
          for (let i = 0; i < 1500; i++) { const c = A.novoCaso({}); try { const g = A.gabarito(c); A.parametros(c); A.conduta(c); A.cuidados(c); if (!g.some(x => x.ess)) vazios++; } catch (e) { erro++; } }
          return { erro, vazios }; }""")
        check('1.500 casos aleatórios sem erro no gabarito', varre['erro'] == 0, str(varre))
        check('quase todo caso tem ao menos um problema essencial', varre['vazios'] < 30, str(varre))

        # Consulta completa
        pg.goto(base + '#consulta=0-0-0-0-0'); pg.wait_for_timeout(300)
        check('chamada do paciente antes da consulta', pg.locator('#btChamar').count() == 1 and 'Helena' in pg.locator('#csArea').inner_text())
        pg.click('#btChamar'); pg.wait_for_timeout(150)
        check('consulta abre com o paciente do link', 'Helena' in pg.locator('#csPac').inner_text() and pg.locator('#csAvatar svg').count() == 1)
        c0 = int(pg.locator('#csConfV').inner_text())
        for t in ['O que traz', 'Me conte', 'Quais problemas', 'Quais medicamentos', 'exames ou medidas', 'Como você se sente', 'alergias']:
            pg.locator('.perg', has_text=t).click()
        check('confiança do paciente sobe com perguntas abertas', int(pg.locator('#csConfV').inner_text()) > c0)
        pg.wait_for_timeout(300); check('paciente responde no balão', len(pg.locator('#csFala').inner_text()) > 10)
        pg.locator('#csArea .acoes .btn').click(); pg.wait_for_timeout(100)
        check('anamnese completa iniciando pela queixa: 20 pontos', '20 de 20' in pg.locator('#csArea').inner_text())
        pg.locator('#csArea .acoes .btn').click()
        pg.fill('.calc input', '28,7'); pg.locator('.param').first.locator('.opc', has_text='Sobrepeso').click()
        for prm in pg.locator('.param').all()[1:]:
            prm.locator('.opc', has_text='Acima').click()
        pg.locator('#csArea .acoes .btn').click(); pg.wait_for_timeout(100)
        check('parâmetros conferidos com explicação', pg.locator('.param .fb').count() >= 4)
        pg.locator('#csArea .acoes .btn').click()
        pg.locator('.opc', has_text='Manejar na farmácia').click(); pg.locator('.chk', has_text='Nenhum cuidado especial').click()
        pg.locator('#csArea .acoes .btn').click(); pg.wait_for_timeout(100)
        check('queixa: insônia manejada na farmácia', 'Conduta esperada: manejo na farmácia' in pg.locator('#csArea').inner_text())
        pg.locator('#csArea .acoes .btn').click()
        pg.evaluate("document.querySelectorAll('#csArea details').forEach(d => d.open = true)")
        for c in ['ad4', 'sp1', 're2', 'sp4', 'ad2']:
            pg.locator(f'#csArea input[value={c}]').check()
        pg.locator('#csArea .acoes .btn').click(); pg.wait_for_timeout(100)
        check('problemas: todos os essenciais encontrados', 'Você encontrou 5 de 5' in pg.locator('#csArea').inner_text(), pg.locator('#csArea .veredito').inner_text()[:200])
        pg.locator('#csArea .acoes .btn').click()
        for it in pg.locator('.pl-it').all():
            it.locator('input[value=i1]').check(); it.locator('input[value=i2]').check()
        pg.locator('#csArea .acoes .btn').click(); pg.wait_for_timeout(100)
        pg.locator('#csArea .acoes .btn').click(); pg.wait_for_timeout(300)
        r = pg.locator('#csArea').inner_text()
        check('resultado com estrelas e 100 pontos possíveis', 'de 100 pontos' in r and pg.locator('.estrelas .on').count() >= 2, r[:120])
        check('XP e consulta registrados', pg.evaluate('GP_APP.estado().consultas') == 1 and pg.evaluate('GP_APP.estado().xp') > 50)
        check('resultado finaliza a consulta: todas as etapas concluídas', pg.locator('#csPassos.concluida li.feito').count() == 6 and pg.locator('#csPassos li.atual').count() == 0)
        check('estrelas desenhadas como ícones', pg.locator('.estrelas svg').count() == 3)
        check('placar de pontos atualizado', int(pg.evaluate("document.getElementById('csPts').textContent")) > 50)
        check('registro SOAP', 'S (subjetivo)' in pg.locator('.soap pre').text_content())

        # Consultas aleatórias completas, clicando em qualquer coisa
        falhas = 0
        for _ in range(6):
            pg.goto(base + '#consulta'); pg.reload(); pg.wait_for_timeout(200)
            try:
                pg.click('#btChamar')
                for _passo in range(14):
                    if 'de 100 pontos' in pg.locator('#csArea').inner_text(): break
                    livres = pg.locator('.perg:not(.usada)')
                    if livres.count(): livres.first.click()
                    for prm in pg.locator('.param').all():
                        if prm.locator('.opc:not([disabled])').count(): prm.locator('.opc').first.click()
                    urg = pg.locator('.opc', has_text='Encaminhar com urgência')
                    if urg.count() and not urg.is_disabled(): urg.click()
                    pg.locator('#csArea .acoes .btn').first.click(); pg.wait_for_timeout(60)
                if 'de 100 pontos' not in pg.locator('#csArea').inner_text(): falhas += 1
            except Exception as e:
                falhas += 1; print('   ', str(e)[:200])
        check('6 consultas aleatórias chegam ao resultado', falhas == 0, str(falhas))

        # Treino
        pg.goto(base + '#treino'); pg.wait_for_timeout(200)
        f0 = pg.evaluate('GP_APP.estado().quiz.feitos'); fim = False
        check('plantão com 3 vidas e cronômetro', pg.locator('.pl-vidas svg').count() == 3 and not pg.locator('.tr-tempo').evaluate("e => e.classList.contains('off')"))
        for _ in range(30):
            if fim and pg.locator('#trArea .opc').count() == 4: break
            if pg.locator('#trArea .tr-fim').count(): fim = True; pg.keyboard.press('Enter'); pg.wait_for_timeout(80); continue
            pg.keyboard.press('1'); pg.wait_for_timeout(50)
            pg.keyboard.press('Enter'); pg.wait_for_timeout(50)
        check('treino: questões respondidas pelo teclado', pg.evaluate('GP_APP.estado().quiz.feitos') - f0 >= 3)
        check('plantão termina com resultado e recomeça', fim and pg.locator('#trArea .opc').count() == 4)
        pg.locator('.pl-cron').click(); pg.wait_for_timeout(50)
        check('cronômetro pode ser desligado', pg.locator('.tr-tempo').evaluate("e => e.classList.contains('off')"))
        pg.locator('.pl-cron').click()
        pg.set_viewport_size({'width': 1440, 'height': 860}); pg.wait_for_timeout(100)
        check('treino cabe numa tela no desktop', pg.evaluate("document.querySelector('#trArea .opcoes').getBoundingClientRect().bottom <= innerHeight"))
        pg.goto(base + '#inicio'); pg.wait_for_timeout(100)
        check('conquistas com ícones e barra de nível', pg.locator('#conquistas .conq-i > svg').count() == pg.locator('#conquistas .conq').count() and pg.locator('#nivelBarra .nb-b span').count() == 1)
        txt = pg.evaluate('document.body.innerText')
        check('sem emojis ou símbolos no lugar de ícones', not any(ch in txt for ch in '✓✗★↻▣▢⭐🎉🏆'))

        # Gerador livre e links antigos
        pg.goto(base + '#gerador'); pg.wait_for_timeout(200)
        check('gerador livre mostra 5 blocos', pg.locator('#blocos .bloco').count() == 5)
        pg.click('#btGab'); check('gabarito do professor aparece', pg.locator('#gerGab').is_visible() and 'Conduta:' in pg.locator('#gerGab').inner_text())
        pg.select_option('#fSexo', 'F'); pg.select_option('#fIdade', 'idoso')
        okf = True
        for _ in range(15):
            pg.click('#btGerar'); c = pg.evaluate("GP_APP.lerCodigo(location.hash.split('caso=')[1])"); pf = D['perfil'][c['perfil']]
            okf = okf and pf['sexo'] == 'F' and pf['idade'] >= 60
        check('filtros do gerador respeitados', okf)
        pg.goto(base + '#caso=1-2-3-4-5'); pg.reload(); pg.wait_for_timeout(200)
        check('link antigo #caso= abre no gerador', pg.locator('#v-gerador').is_visible() and pg.locator('#blocos .bloco').count() == 5)
        pg.click('#btAtender'); pg.wait_for_timeout(200)
        check('atender o caso do gerador', pg.locator('#v-consulta').is_visible() and pg.url.endswith('#consulta=1-2-3-4-5'))

        # 4.0: personagens, jornada e retorno
        pg.goto(base + '#inicio'); pg.reload(); pg.wait_for_timeout(200)
        check('jornada: 6 níveis, 3 missões, desafio, radar e 28 condições', pg.locator('.tn').count() == 6 and pg.locator('.miss li').count() == 3 and pg.locator('.desaf .btn').count() == 1 and pg.locator('.radar').count() == 1 and pg.locator('.carimbos li').count() == 28)
        check('competências registradas depois da consulta', pg.evaluate("Object.keys(GP_APP.estado().comp).length") == 5)
        pg.click('#btEu'); pg.locator('.eu-o', has_text='black power').click(); pg.locator('#dlgEu .btn.prim').click()
        check('personagem personalizado e salvo', pg.evaluate("JSON.parse(localStorage.getItem('gp_jogo_v1')).eu.cabelo") == 'black')
        pers = pg.evaluate("(() => { let e = 0; GP_DADOS.perfil.forEach((p, i) => { const s = GP_ARTE.personagem(GP_ARTE.doPaciente(i, p, p.t, {})); if (!s.querySelector('.boca') || /undefined|NaN/.test(s.innerHTML)) e++; }); return e; })()")
        check('todos os perfis têm personagem desenhado', pers == 0, str(pers))

        # Projeção
        pg.goto(base + '#consulta=0-0-0-0-0'); pg.reload(); pg.wait_for_timeout(200)
        xp0 = pg.evaluate('GP_APP.estado().xp')
        pg.click('#btProj'); pg.wait_for_timeout(100)
        check('modo turma pede as equipes', pg.locator('.eq-l input').count() == 3); pg.locator('.dlg-eq .btn.prim').click(); check('placar das equipes na barra', pg.locator('.turma .eq').count() == 3)
        pg.locator('.turma .eq button').first.click(); check('equipe ganha 10 pontos', pg.locator('.turma .eq strong').first.inner_text() == '10')
        pg.locator('.turma .tb', has_text='QR do caso').click(); pg.wait_for_timeout(500); check('QR do caso gerado', pg.locator('.qr-s').count() == 1); pg.locator('.dlg-qr .btn').click()
        pg.click('#btChamar')
        pg.locator('#csArea .acoes .btn').click(); pg.locator('#csArea .acoes .btn').click()
        check('projeção mostra uma medida por vez', pg.locator('.params.uv > .uv-on').count() == 1 and pg.locator('.params.uv > .param:visible').count() == 1)
        check('projeção: botão revelar resposta', pg.locator('#csArea .btn.ghost').count() == 1)
        pg.click('#btProj')
        pg.set_viewport_size({'width': 1440, 'height': 860}); pg.goto(base + '#consulta=0-0-0-0-0'); pg.reload(); pg.wait_for_timeout(200)
        pg.locator('.cs-filtros summary').click(); pg.wait_for_timeout(100)
        cx = pg.evaluate("(() => { const c = document.querySelector('.cf-caixa').getBoundingClientRect(); return [...document.querySelectorAll('.cf-caixa select, .cf-caixa .btn')].every(e => { const r = e.getBoundingClientRect(); return r.right <= c.right + 1 && r.left >= c.left - 1; }) && c.right <= innerWidth; })()")
        check('caixa do próximo paciente sem extravasar', cx)
        pg.locator('#btNovaConsulta').click(); pg.wait_for_timeout(100)
        check('caixa fecha ao chamar novo paciente', not pg.evaluate("document.querySelector('.cs-filtros').open"))
        pg.goto(base + '#ficha'); pg.wait_for_timeout(100)
        check('ficha com 7 grupos de problemas', pg.locator('#fichaLista details').count() == 7)

        for w, h in [(375, 760), (820, 1180)]:
            m = b.new_page(viewport={'width': w, 'height': h}); m.route(re.compile(r'gc\.zgo\.at|goatcounter\.com'), lambda r: r.fulfill(status=200, content_type='text/javascript', body=''))
            for hsh in ['', '#consulta=0-0-0-0-0', '#treino', '#gerador']:
                m.goto(base + hsh); m.reload(); m.wait_for_timeout(200)
                if m.evaluate('document.documentElement.scrollWidth > innerWidth'):
                    check(f'sem rolagem horizontal em {w}px ({hsh or "início"})', False)
                    break
            else:
                check(f'sem rolagem horizontal em {w}px (todas as telas)', True)
            m.close()
        for pag in ['privacidade/', 'termos/']:
            pg.goto(base + pag); check(f'página {pag} com rodapé', 'BR512022003359-3' in pg.locator('footer').inner_text())
        # Obesidade só com IMC de 30 ou mais, no sorteio e no botão Trocar (relato de 21/12/2026: 78 de 99 casos errados)
        pg.goto(base); pg.wait_for_timeout(200)
        o = pg.evaluate('''() => { const A = GP_APP, D = GP_DADOS, imc = c => { const p = GP_CON.blocos.perfil[c.perfil]; return p.peso && p.altura ? p.peso / (p.altura * p.altura) : 0; };
          const ob = c => /obesidade/i.test(D.situacao[c.situacao].t); let n = 0, ruim = 0, inc = 0;
          for (let i = 0; i < 6000; i++) { const c = A.novoCaso({}); if (!GP_MOTOR.compativel(c, D)) inc++; if (ob(c)) { n++; if (imc(c) < 30) ruim++; } }
          for (const f of [{cron:'Gota'},{cron:'Infarto prévio'},{cron:'Gota',sexo:'M',idade:'idoso'},{sexo:'M'},{sexo:'F',idade:'idoso'}]) for (let i = 0; i < 300; i++) { const c = A.novoCaso(f); if (c && (!GP_MOTOR.compativel(c, D) || (ob(c) && imc(c) < 30))) ruim++; }
          return [n, ruim, inc]; }''')
        check('6.000 sorteios: obesidade só com IMC de 30 ou mais', o[0] > 50 and o[1] == 0 and o[2] == 0, str(o))
        # PA muito alta: vale a conduta mais grave entre a queixa e a pressão (Diretriz Brasileira de HA 2025)
        pa = pg.evaluate('''() => { const A = GP_APP, D = GP_DADOS, cd = (p, s, q, o) => A.conduta({ perfil: p, situacao: s, queixa: q, experiencia: 0, outros: o || 0 });
          const n = D.queixa.map((x, q) => cd(1, 22, q)), n0 = D.queixa.map((x, q) => GP_GAB.queixa[String(q)][0]), P = 'feu';
          return { tont: cd(1, 22, 1), alarme: cd(1, 22, 22).cod, menor: n.filter((x, q) => P.indexOf(x.cod) < Math.max(1, P.indexOf(n0[q]))).length, sem: cd(1, 9, 1), cef: cd(1, 9, 21), neg: cd(1, 9, 46),
            gest: cd(206, 22, 1), gest160: cd(206, 16, 1).cod, n160: cd(1, 16, 1), baixa: cd(1, 0, 1), g: A.gabarito({ perfil: 1, situacao: 22, queixa: 1, experiencia: 0, outros: 0 }).map(x => x.e).join(' ') }; }''')
        check('PA 167/124 com tontura e queixa simples: encaminhar no mesmo dia, com o manejo da queixa', pa['tont']['cod'] == 'e' and 'mesmo dia' in pa['tont']['motivo'] and 'manejo na farmácia' in pa['tont']['motivo'], pa['tont'])
        check('PA 167/124 com cefaleia súbita intensa: urgência', pa['alarme'] == 'u')
        check('PA muito alta nunca abranda a conduta da queixa', pa['menor'] == 0, str(pa['menor']))
        check('PA 162/112 sem sintoma: encaminhar, consulta em 1 a 7 dias', pa['sem']['cod'] == 'e' and '1 a 7 dias' in pa['sem']['motivo'] and '1 a 7 dias' in pa['neg']['motivo'], pa['sem'])
        check('PA 162/112 com dor de cabeça: mesmo dia', 'mesmo dia' in pa['cef']['motivo'], pa['cef'])
        check('gestante com PA de 160 ou mais: urgência', pa['gest']['cod'] == 'u' and pa['gest160'] == 'u')
        check('PA 160/109 fora da gestação e PA comum não mudam a conduta', pa['n160']['cod'] == 'f' and not pa['n160']['pa'] and not pa['baixa']['pa'])
        check('termo "urgência hipertensiva" não aparece', 'urgência hipertensiva' not in pa['g'])
        pg.goto(base + '#gerador'); pg.reload(); pg.wait_for_timeout(200)
        ruins = pg.evaluate('''async () => { let r = 0; for (let i = 0; i < 400; i++) { const b = document.querySelectorAll('#blocos .bloco .btn'); b[[0, 1, 4][i % 3]].click();
          const c = GP_APP.lerCodigo(location.hash.split('caso=')[1]); if (!GP_MOTOR.compativel(c, GP_DADOS)) r++; } return r; }''')
        check('400 cliques em Trocar sem caso incompatível', ruins == 0, str(ruins))
        # Um número só de combinações
        raiz = pathlib.Path(__file__).resolve().parent.parent; tot = f"{pg.evaluate('GP_MOTOR.total(GP_DADOS)'):,}".replace(',', '.')
        for f in ['index.html', 'README.md']:
            t = (raiz / f).read_text(encoding='utf-8'); nums = set(re.findall(r'\d{1,3}(?:\.\d{3}){2,}(?=(?:</\w+>)? combina)', t))
            check(f'{f}: total de combinações único e igual ao do motor ({tot})', nums == {tot} and not re.search(r'(milh|bilh)ões (de )?combina|</\w+> de combinações|\d de combinações', t), str(nums))
        check('dados estruturados com o mesmo total', f'"{tot} combinações de casos"' in (raiz / 'index.html').read_text(encoding='utf-8'))
        comum.identidade(pathlib.Path(__file__).resolve().parent.parent, check)
        comum.toque(b, base, ['', '#consulta=0-0-0-0-0', '#treino', '#gerador', '#ficha', 'casos-clinicos/', 'casos-clinicos/fibrilacao-atrial-varfarina-idosa/', 'problemas-da-farmacoterapia/', 'privacidade/', 'termos/'], check)
        check('sem erros no console', not errors, '; '.join(errors[:3]))
        b.close()
    srv.shutdown()
    failed = [n for n, ok in results if not ok]
    print(f'\n{len(results) - len(failed)}/{len(results)} testes passaram')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
