"""Testes automatizados do Gerador de Pacientes (navegador real, via Playwright).

Uso:  python tests/run_tests.py            (usa o Chromium do Playwright)
      CHROME=/caminho/chrome python tests/run_tests.py
Sai com código 1 se algum teste falhar.
"""
import functools, http.server, json, os, re, socketserver, subprocess, sys, threading
from playwright.sync_api import sync_playwright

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


def ler(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def dados():
    s = ler('assets/js/dados.js')
    return json.loads(s[s.index('{'):s.rindex('}') + 1])


def main():
    srv = serve()
    errors = []
    antes = ler('assets/js/dados.js')
    subprocess.run([sys.executable, os.path.join(ROOT, 'tools/gen_dados.py')], check=True, capture_output=True)
    check('dados.js está em dia com dados/conteudo.csv (rode tools/gen_dados.py)', ler('assets/js/dados.js') == antes)
    D = dados()
    check('todos os blocos têm conteúdo', all(len(D[k]) > 10 for k in ['perfil', 'situacao', 'queixa', 'experiencia', 'outros']))
    check('todo perfil tem sexo e idade', all(p['sexo'] in ('F', 'M') and p['idade'] for p in D['perfil']))
    check('toda situação clínica tem condição crônica', all(s['cron'] for s in D['situacao']))
    check('nenhum trecho com HTML', not any('<' in x['t'] for k in D for x in D[k]))
    todos = '\n'.join(x['t'] for k in D for x in D[k])
    for erro in ['Arcabose', '400 mg/jato', 'inti-inflamat', 'garganda', 'Se. Alex', '1437/82']:
        check(f'erro corrigido: "{erro}"', erro not in todos)
    textos = todos + ler('index.html') + ler('assets/js/app.js') + ler('README.md') + ler('NOTICE.md')
    check('nenhum travessão (em dash)', '\u2014' not in textos)
    html = ler('index.html')
    json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S).group(1))
    check('JSON-LD válido', True)
    check('meta description entre 70 e 170 caracteres', 70 <= len(re.search(r'name="description" content="([^"]+)"', html).group(1)) <= 170)

    with sync_playwright() as p:
        kw = {'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}
        b = p.chromium.launch(**kw)
        ctx = b.new_context(viewport={'width': 1200, 'height': 900})
        ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=f'http://127.0.0.1:{PORT}')
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errors.append(str(e)))
        pg.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
        base = f'http://127.0.0.1:{PORT}/'
        pg.goto(base)
        check('número de combinações exibido', re.search(r'\d{3}\.\d{3}\.\d{3}', pg.locator('#nComb').inner_text()))
        check('caso começa escondido', pg.locator('#caso').is_hidden())
        pg.click('#btGerar')
        check('gera caso com 5 blocos', pg.locator('#blocos .bloco').count() == 5)
        check('URL com código do caso', re.search(r'#caso=[0-9a-z]+(-[0-9a-z]+){4}$', pg.url))

        # Filtros respeitados em vários sorteios
        pg.select_option('#fSexo', 'F'); pg.select_option('#fIdade', 'idoso'); pg.select_option('#fCron', 'Diabetes')
        ok = True
        for _ in range(25):
            pg.click('#btGerar')
            tags = pg.locator('#blocos .bloco').nth(0).locator('.tag').all_inner_texts()
            tags2 = pg.locator('#blocos .bloco').nth(1).locator('.tag').all_inner_texts()
            if 'Feminino' not in tags or 'Pessoa idosa' not in tags or 'Diabetes' not in tags2:
                ok = False; break
        check('filtros de sexo, idade e condição respeitados', ok)
        pg.select_option('#fQueixa', 'Escabiose')
        pg.click('#btGerar')
        check('filtro de queixa respeitado', 'Escabiose' in pg.locator('#blocos .bloco').nth(2).inner_text())

        # Trocar um bloco não muda os outros
        antes_txt = [pg.locator('#blocos .bloco').nth(i).locator('.txt').inner_text() for i in range(5)]
        pg.locator('#blocos .bloco').nth(3).locator('button').click()
        depois = [pg.locator('#blocos .bloco').nth(i).locator('.txt').inner_text() for i in range(5)]
        check('Trocar muda só o próprio bloco', depois[3] != antes_txt[3] and depois[:3] == antes_txt[:3] and depois[4] == antes_txt[4])
        pg.locator('#blocos .bloco').nth(2).locator('button').click()
        check('aviso quando não há outro trecho para trocar', 'Não há outro' in pg.locator('#status').inner_text())

        # Link compartilhado reabre o mesmo caso
        url = pg.url
        texto = pg.locator('#blocos').inner_text()
        p2 = ctx.new_page(); p2.goto(url)
        check('link do caso reabre o mesmo paciente', p2.locator('#blocos').inner_text() == texto)
        p2.goto(base + '#caso=zz-zz-zz-zz-zz'); p2.reload()
        check('link inválido mostra aviso', 'não é válido' in p2.locator('#status').inner_text())
        p2.close()

        # Copiar caso e referência
        pg.click('#btCopiar'); pg.wait_for_timeout(200)
        clip = pg.evaluate('navigator.clipboard.readText()')
        check('copiar caso traz os 5 blocos', all(s in clip for s in ['PERFIL DO PACIENTE', 'SITUAÇÃO CLÍNICA', 'QUEIXA', 'EXPERIÊNCIA COM A MEDICAÇÃO', 'OUTRAS INFORMAÇÕES']))
        pg.click('#btCitar'); pg.wait_for_timeout(200)
        clip = pg.evaluate('navigator.clipboard.readText()')
        check('copiar referência com Acesso em', clip.startswith('BOTTACIN, Wallace') and 'Acesso em:' in clip)

        # Filtros impossíveis
        pg.select_option('#fCron', 'HIV'); pg.select_option('#fQueixa', 'Escabiose'); pg.select_option('#fIdade', 'adulto'); pg.select_option('#fSexo', 'M')
        pg.click('#btGerar')
        check('não quebra com filtros sem resultado', pg.locator('#status').inner_text() != '' or pg.locator('#blocos .bloco').count() == 5)

        # Celular
        m = b.new_page(viewport={'width': 375, 'height': 800}); m.goto(base); m.click('#btGerar')
        check('sem rolagem horizontal no celular', m.evaluate('document.documentElement.scrollWidth <= innerWidth'))
        m.close()
        check('sem erros no console', not errors, '; '.join(errors[:3]))
        b.close()
    srv.shutdown()
    failed = [n for n, ok in results if not ok]
    print(f'\n{len(results) - len(failed)}/{len(results)} testes passaram')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
