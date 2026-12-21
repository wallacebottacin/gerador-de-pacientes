#!/usr/bin/env python3
"""Gera assets/js/dados.js a partir de dados/conteudo.csv.

dados/conteudo.csv é a aba "Conteúdo" da planilha do Gerador de Pacientes, exportada em CSV
(Arquivo > Fazer download > CSV). Cada coluna é um bloco do caso; cada célula é um trecho.
O script limpa o texto, corrige erros de digitação conhecidos, remove repetições e marca cada
trecho com as informações usadas nos filtros (sexo, faixa etária, condições crônicas e queixa).
"""
import csv, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import blocos_novos as BN

RAIZ = pathlib.Path(__file__).resolve().parent.parent
BLOCOS = ['perfil', 'situacao', 'queixa', 'experiencia', 'outros']

# Correções de digitação aplicadas sempre que o CSV for regenerado
CORRECOES = {
    'Arcabose': 'Acarbose', 'Beclometasona 400 mg/jato': 'Beclometasona 400 mcg/jato',
    'de segunda à sexa': 'de segunda a sexta', 'obteu-se': 'obteve-se', 'superficias': 'superficiais',
    'abdomem': 'abdome', 'garganda': 'garganta', 'se alimitar': 'se alimentar', 'elimiar': 'eliminar',
    'inti-inflamatórios': 'anti-inflamatórios', 'irmão - hemofilia': 'irmão - hemofilia', 'imão - hemofilia': 'irmão - hemofilia',
    'alívo': 'alívio', 'podrá': 'poderá', 'nausea': 'náusea', 'cachorro domestico': 'cachorro doméstico',
    'Flatulencia': 'Flatulência', 'diarréia': 'diarreia', 'alcóolicas': 'alcoólicas', 'alcool': 'álcool',
    'Ômega 3 capsula': 'Ômega 3 cápsula', 'ao unha': 'a unha', 'apresente nenhum': 'apresenta nenhum',
    'outro sinais': 'outros sinais', 'nao sabe dizer': 'não sabe dizer', 'cancer de próstata': 'câncer de próstata',
    'Se. Alex': 'Sr. Alex', '1437/82 mmHg': '143/82 mmHg', 'necessida de': 'necessita de', 'assitir': 'assistir', 'datilógrafra': 'datilógrafa',
    'apostentada': 'aposentada', 'viuvo': 'viúvo', 'cacháça': 'cachaça', 'hamister': 'hamster', 'indústria textil': 'indústria têxtil',
    'diminuido': 'diminuído', 'tabalho': 'trabalho', 'peder a barriga': 'perder a barriga', 'equanto': 'enquanto',
    'wisky': 'uísque', 'Whisky': 'uísque', 'beber gyn': 'beber gim', 'area educacional': 'área educacional', 'empresa área': 'empresa aérea',
    'empresa,por': 'empresa, por', 'diversàs': 'diversas', 'é "nunca sentiu': '"nunca sentiu', 'As vezes': 'Às vezes', 'as vezes': 'às vezes',
}

NOMES = {'Alice': 'F', 'Laura': 'F', 'Heloísa': 'F', 'Júlia': 'F', 'Bernardo': 'M', 'Carlos': 'M', 'Fernando': 'M'}

CRONICAS = [  # (rótulo, padrão no HMP)
    ('Diabetes', r'\bDM\d?\b|diabet'), ('Hipertensão', r'\bHAS\b|hipertens'), ('Dislipidemia', r'\bDSLP\b|dislipid'),
    ('Asma', r'\basma\b'), ('HIV', r'\bHIV\b'), ('Depressão', r'depress'), ('Ansiedade', r'ansiedade'),
    ('Insuficiência cardíaca', r'\bICC\b'), ('Infarto prévio', r'\bIAM\b|infarto'), ('Osteoporose', r'osteopor'),
    ('Fibromialgia', r'fibromialg'), ('Insônia', r'ins[ôo]nia'), ('Câncer em remissão', r'c[âa]ncer'),
    ('Prótese valvar (anticoagulação)', r'v[áa]lvula'),
    ('Doença renal crônica', r'renal cr[ôo]nica'), ('Fibrilação atrial', r'fibrila[çc][ãa]o atrial'), ('DPOC', r'\bDPOC\b'),
    ('Hipotireoidismo', r'hipotireoid'), ('Gota', r'\bgota\b'), ('Epilepsia', r'epileps'), ('Demência', r'alzheimer|dem[êe]ncia'),
    ('Hiperplasia prostática', r'pr[óo]stat'), ('Tuberculose', r'tubercul'), ('Transtorno bipolar', r'bipolar'), ('AVC prévio', r'\bAVC\b'),
    ('Anemia', r'anemia'), ('Osteoartrite', r'osteoartrite'), ('Enxaqueca', r'enxaqueca'),
]

QUEIXAS = [  # (rótulo, padrão) avaliados em ordem
    ('Aftas', r'afta'), ('Insônia', r'dormir|ins[ôo]nia'), ('Micose de pele ou unha', r'micose|tinea|entre os dedos dos dois p[ée]s|pano branco|pitir'),
    ('Tosse, resfriado e gripe', r'tosse|resfriad|gripe'), ('Acne e rosácea', r'acne|ros[áa]cea'),
    ('Azia e má digestão', r'queima[cç][ãa]o|est[ôo]mago pesado'), ('Caspa e couro cabeludo', r'caspa|queda capilar|piolho|cabe[çc]a co[çc]ando'),
    ('Cólica, gases e constipação', r'c[óo]lica|constipa|pris[ãa]o de ventre|gases|barulhos estranhos|meteorismo'),
    ('Congestão nasal e rinite', r'congest[ãa]o nasal|nariz entupido|espirros'), ('Ferimentos, queimaduras e picadas', r'corte|queimadura|picad|hematoma'),
    ('Dermatites', r'dermatite|desodorante'), ('Diarreia e desidratação', r'diarreia'), ('Disúria', r'ardência ao urinar'),
    ('Febre', r'febre'), ('Hemorroidas', r'hemorroid'), ('Varizes', r'varicos'), ('Enjoo', r'enjoo'), ('Escabiose', r'escabiose'),
    ('Fraqueza', r'fraqueza'), ('Olhos secos', r'olhos'), ('Dores', r'\bdor\b|dores|torcicolo'),
]


def limpar(t):
    t = t.replace('\r', '')
    t = re.sub(r'<br\s*/?>', '\n', t, flags=re.I)
    t = re.sub(r'</?(b|strong|i|em|p|span)[^>]*>', '', t, flags=re.I)
    t = re.sub(r'<[^>]+>', '', t)
    t = t.replace('&nbsp;', ' ')
    for a, b in CORRECOES.items():
        t = t.replace(a, b)
    t = re.sub(r'(?<=\w)às\b', 'as', t)  # "muitàs", "duàs": erro de substituição automática na planilha
    t = '\n'.join(l.strip() for l in t.split('\n'))
    t = re.sub(r'\n{2,}(?=- )', '\n', t)
    t = re.sub(r':\n{2,}', ':\n', t)
    t = re.sub(r'\n{3,}', '\n\n', t).strip()
    t = re.sub(r'[ \t]{2,}', ' ', t)
    if t and t[-1] in ',;':
        t = t[:-1].rstrip() + '.'
    elif t and t[-1] not in '.!?)"':
        t += '.'
    return t


def main():
    linhas = list(csv.reader((RAIZ / 'dados/conteudo.csv').open(encoding='utf-8')))
    cab, corpo = linhas[0], linhas[1:]
    if len(cab) < 5:
        sys.exit('dados/conteudo.csv precisa ter as 5 colunas da planilha')
    dados = {b: [] for b in BLOCOS}
    for i, b in enumerate(BLOCOS):
        vistos = set()
        for r in corpo:
            if i < len(r) and r[i].strip():
                t = limpar(r[i])
                chave = re.sub(r'\W+', '', t.lower())
                if chave in vistos:
                    continue
                vistos.add(chave)
                dados[b].append({'t': t})

    # exames complementares das situações originais e blocos novos (sempre no fim das listas)
    for i, ex in BN.SUPLEMENTOS_EXAMES.items():
        t = dados['situacao'][i]['t']
        if 'Exames: Sem exames' in t:
            continue
        m = re.search(r'(Exames:[^\n]*?)(\.?)(\n|$)', t)
        dados['situacao'][i]['t'] = t[:m.end(1)] + ', ' + ex + '.' + t[m.end(0) - len(m.group(3)):] if m else t
    for i, x in BN.SITUACAO_FATOS.items():
        dados['situacao'][i].update({k: v for k, v in x.items()})
    n_orig = {b: len(dados[b]) for b in BLOCOS}
    for x in BN.NOVAS_SITUACOES:
        dados['situacao'].append(dict(x, novo=1))
    for x in BN.NOVOS_OUTROS:
        dados['outros'].append(dict(x, novo=1))
    for x in BN.NOVOS_PERFIS:
        dados['perfil'].append({k: v for k, v in x.items() if k != 'tags'} | {'novo': 1})

    for p in dados['perfil']:
        t = p['t']
        if p.get('novo'):
            continue
        p['sexo'] = 'F' if re.match(r'(Sra|Srta|Dona)\b', t) else ('M' if re.match(r'(Sr|Seu)\b', t) else '')
        if not p['sexo']:  # perfis sem pronome de tratamento: pelo primeiro nome
            nome = re.match(r'([A-ZÀ-Ú][a-zà-ú]+)', t)
            p['sexo'] = NOMES.get(nome.group(1), '') if nome else ''
        m = re.search(r'(\d{1,3})\s*anos', t)
        p['idade'] = int(m.group(1)) if m else None
    for s in dados['situacao']:
        m = re.search(r'HMP:(.*)', s['t'])
        hmp = m.group(1) if m else s['t']
        cr = [r for r, pad in CRONICAS if re.search(pad, hmp, re.I)]
        s['cron'] = list(dict.fromkeys((s.get('cron') or []) + cr))
    for q in dados['queixa']:
        q['tipo'] = next((r for r, pad in QUEIXAS if re.search(pad, q['t'], re.I)), 'Outras queixas')

    sem_sexo = [p['t'][:40] for p in dados['perfil'] if not p['sexo'] or p['idade'] is None]
    if sem_sexo:
        print('Atenção, perfis sem sexo ou idade identificados:', sem_sexo)
    js = ('// Gerado por tools/gen_dados.py a partir de dados/conteudo.csv. Não edite à mão.\n'
          'window.GP_DADOS = ' + json.dumps(dados, ensure_ascii=False, separators=(',', ':')) + ';\n')
    (RAIZ / 'assets/js/dados.js').write_text(js, encoding='utf-8')
    n = 1
    for b in BLOCOS:
        n *= len(dados[b])
    print(' · '.join(f'{b}: {len(dados[b])}' for b in BLOCOS), f'· combinações: {n:,}'.replace(',', '.'))


if __name__ == '__main__':
    main()
