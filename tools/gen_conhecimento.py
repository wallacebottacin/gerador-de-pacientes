#!/usr/bin/env python3
"""Gera assets/js/conhecimento.js (base do motor de regras) e docs/matriz-de-cruzamentos.md.

1. Extrai os FATOS que cada bloco publica (perfil, situação, queixa, experiência, outros).
2. Copia o formulário de medicamentos, as interações e as regras por condição de tools/conhecimento.py.
3. Escreve a matriz de cruzamentos em linguagem natural, para validação por especialistas.
Rodar depois de gen_dados.py e gen_gabarito.py.
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import conhecimento as K
import blocos_novos as BN

RAIZ = pathlib.Path(__file__).resolve().parent.parent

CRON_COND = {
    'Diabetes': 'dm2', 'Hipertensão': 'has', 'Dislipidemia': 'dsl', 'Asma': 'asma', 'HIV': 'hiv', 'Depressão': 'depressao',
    'Ansiedade': 'ansiedade', 'Insuficiência cardíaca': 'ic', 'Infarto prévio': 'dac', 'Osteoporose': 'osteoporose',
    'Fibromialgia': 'fibromialgia', 'Insônia': 'insonia', 'Câncer em remissão': 'cancer', 'Prótese valvar (anticoagulação)': 'valvar',
    'Doença renal crônica': 'drc', 'Fibrilação atrial': 'fa', 'DPOC': 'dpoc', 'Hipotireoidismo': 'hipotireoidismo', 'Gota': 'gota',
    'Epilepsia': 'epilepsia', 'Demência': 'demencia', 'Hiperplasia prostática': 'hpb', 'Tuberculose': 'tb',
    'Transtorno bipolar': 'bipolar', 'AVC prévio': 'avc', 'Anemia': 'anemia', 'Osteoartrite': 'oa', 'Enxaqueca': 'enxaqueca',
}

LABS = [  # (chave, padrão, decimal)
    ('creat', r'Creatinina:\s*([\d,]+)'), ('k', r'Pot[áa]ssio:\s*([\d,]+)'), ('na', r'S[óo]dio:\s*([\d,]+)'),
    ('rac', r'RAC:\s*([\d,]+)'), ('tsh', r'TSH:\s*([\d,]+)'), ('litemia', r'Litemia:\s*([\d,]+)'),
    ('acido_urico', r'[ÁA]cido [úu]rico:\s*([\d,]+)'), ('fe', r'Fra[çc][ãa]o de eje[çc][ãa]o:\s*(\d+)'),
    ('fc', r'Frequ[êe]ncia card[íi]aca:\s*(\d+)'), ('act', r'ACT[^:]*:\s*(\d+)'), ('hb', r'Hemoglobina:\s*([\d,]+)'),
    ('ferritina', r'Ferritina:\s*([\d,]+)'), ('tgo', r'TGO:\s*(\d+)'), ('hba1c', r'HbA1c:\s*([\d,]+)'), ('ldl', r'LDL:\s*(\d+)'),
    ('ct', r'\bCT(?: \(teste r[áa]pido\))?:\s*(\d+)'), ('hdl', r'HDL:\s*(\d+)'), ('tg', r'\bTG:?\s*(\d+)'), ('rni', r'RNI:\s*([\d,]+)'),
    ('digoxina', r'Digoxina:\s*([\d,]+)'), ('b12', r'B12:\s*(\d+)'),
]

def num(s):
    s = s.strip(',.')
    return float(s.replace('.', '').replace(',', '.')) if s.count('.') and s.count(',') else float(s.replace(',', '.'))

def labs_de(t):
    L = {}
    for k, pad in LABS:
        m = re.search(pad, t, re.I if k not in ('ct', 'tg', 'hdl', 'ldl') else 0)
        if m: L[k] = num(m.group(1))
    m = re.search(r'PA[^:]{0,30}:\s*(\d{2,3})\s*/\s*(\d{2,3})', t)
    if m: L['pas'], L['pad'] = int(m.group(1)), int(m.group(2))
    g = [int(x) for x in re.findall(r'Glicemia[^:]*:\s*(\d+)', t, re.I)]
    if g: L['glic_min'], L['glic_max'] = min(g), max(g)
    return L

SINONIMOS = sorted(((k, re.compile(m['sin'], re.I)) for k, m in K.FORMULARIO.items()), key=lambda x: x[0])

def droga_da_linha(l):
    melhor = None
    for k, rx in SINONIMOS:
        m = rx.search(l)
        if m and (melhor is None or m.start() < melhor[1] or (m.start() == melhor[1] and len(m.group(0)) > melhor[2])):
            melhor = (k, m.start(), len(m.group(0)))
    return melhor[0] if melhor else None

def conta(pos):
    return sum(int(x) for x in pos.split('-'))

def med_de(l):
    k = droga_da_linha(l)
    if not k:
        return None
    f = K.FORMULARIO[k]
    m = re.search(r'(\d+(?:,\d+)?)\s*(mg|mcg|UI|g)\b', l)
    dose = num(m.group(1)) if m else None
    pres = re.search(r'\b(\d(?:-\d){2,3})\b', l)
    n_pres = conta(pres.group(1)) if pres else None
    if n_pres is None:
        h = re.search(r'(\d{1,2})/\1\s*h', l)
        if h: n_pres = 24 // int(h.group(1))
    tm = re.search(r'toma\s+(\d(?:-\d){2,3})', l)
    n_toma = conta(tm.group(1)) if tm else None
    t2 = re.search(r'toma\s+(\d)\s+por dia', l)
    if t2: n_toma = int(t2.group(1))
    inativo = bool(re.search(r'n[ãa]o toma|parou|desistiu|n[ãa]o iniciou', l, re.I))
    sn = bool(re.search(r'\bSN\b|em caso de|nas crises|s[óo] quando|quando falta', l)) and not re.search(r'continuamente|todos os dias|quase todos os dias|todo dia', l)
    n = n_toma if n_toma is not None else n_pres
    if 'continuamente' in l and n is None: n = n_pres
    dose_dia = round(dose * n, 3) if dose is not None and n else (dose if dose is not None and not sn else None)
    if k == 'rhze':
        c = re.search(r'(\d+)\s*comprimidos', l)
        dose_dia = int(c.group(1)) if c else None
    if re.search(r'1 vez por semana', l): dose_dia = round((dose or 0) / 7, 2)
    return {'k': k, 'dose': dose, 'dose_dia': dose_dia, 'ativo': not inativo, 'sn': sn,
            'auto': bool(re.search(r'automedica|por conta pr[óo]pria', l, re.I)),
            'xr': bool(re.search(r'\bXR\b|retard|libera[çc][ãa]o prolongada', l)) or bool(f.get('xr')),
            'linha': l.strip('- ').strip()}

def fatos_perfil(p, i, G):
    t = p['t']; F = {'idade': p.get('idade'), 'sexo': p.get('sexo')}
    peso = re.search(r'(\d{2,3}(?:,\d)?)\s?kg', t); alt = re.search(r'(\d,\d{1,2})\s?(?:m\b|de altura)', t)
    if peso: F['peso'] = num(peso.group(1))
    if alt: F['altura'] = num(alt.group(1))
    tg = {k: i in v for k, v in G['perfil'].items()}
    if tg.get('fumante'): F['fumante'] = True
    if tg.get('alcool'): F['alcool'] = 'pesado'
    elif tg.get('alcool_leve'): F['alcool'] = 'leve'
    if tg.get('gestante'): F['gestante'] = True
    if tg.get('visao'): F['visao'] = True
    if tg.get('motora'): F['motora'] = True
    if re.search(r'acamad', t, re.I): F['acamado'] = True
    if re.search(r'\bca[íi]u\b|quedas?\b', t, re.I): F['quedas'] = True
    if re.search(r'alzheimer|dem[êe]ncia', t, re.I): F['cond'] = ['demencia']
    F.update(p.get('fatos', {}))
    return {k: v for k, v in F.items() if v is not None}

def fatos_situacao(s):
    t = s['t']; F = {}
    cond = [CRON_COND[c] for c in s.get('cron', []) if c in CRON_COND] + list(s.get('cond', []))
    if 'dm1' in cond: cond = [c for c in cond if c != 'dm2']
    if re.search(r'\bDM1\b', t): cond = [c for c in cond if c != 'dm2'] + ['dm1']
    F['cond'] = sorted(set(cond))
    F['labs'] = labs_de(t)
    meds = []
    for l in t.split('\n'):
        if l.startswith('- '):
            m = med_de(l)
            if m: meds.append(m)
    F['meds'] = meds
    fx = dict(s.get('fatos', {}))
    if 'cond' in fx: F['cond'] = sorted(set(F['cond'] + fx.pop('cond')))
    if s.get('sint'): F['sint'] = list(s['sint'])
    if 'valvar' in F['cond']: fx['protese'] = True
    if re.search(r'Medicamentos prescritos pel', t): fx['conciliacao'] = True
    F['fatos'] = fx
    return F

def fatos_outros(o, i):
    F = dict(K.OUTROS_FATOS.get(i, {}))
    F.update(o.get('fatos', {}))
    return F

def main():
    s = (RAIZ / 'assets/js/dados.js').read_text(encoding='utf-8'); D = json.loads(s[s.index('{'):s.rindex('}') + 1])
    g = (RAIZ / 'assets/js/gabarito.js').read_text(encoding='utf-8'); G = json.loads(g[g.index('{'):g.rindex('}') + 1])
    blocos = {
        'perfil': [fatos_perfil(p, i, G) for i, p in enumerate(D['perfil'])],
        'situacao': [fatos_situacao(x) for x in D['situacao']],
        'queixa': [{'sint': K.QUEIXA_SINTOMAS.get(i, [])} for i in range(len(D['queixa']))],
        'experiencia': [K.EXPERIENCIA_FATOS.get(i, {}) for i in range(len(D['experiencia']))],
        'outros': [fatos_outros(o, i) for i, o in enumerate(D['outros'])],
    }
    # conferências: todo medicamento citado nas situações precisa estar no formulário
    faltas = []
    for i, x in enumerate(D['situacao']):
        for l in x['t'].split('\n'):
            if l.startswith('- ') and not droga_da_linha(l):
                faltas.append((i, l))
    for k, m in K.FORMULARIO.items():
        for r in m['regras']:
            assert r['c'] in {c for _, _, its in G['grupos'] for c, _ in its}, (k, r['c'])
            assert r['r'] in K.REFS, (k, r['r'])
    for r in K.INTERACOES + K.CONDICOES:
        assert r['r'] in K.REFS, r
    if faltas:
        print('Atenção, linhas sem medicamento reconhecido:', faltas)
    requer = {b: {i: x['requer'] for i, x in enumerate(D[b]) if x.get('requer')} for b in ('situacao', 'outros')}
    out = {'refs': K.REFS, 'classes': K.CLASSES, 'formulario': K.FORMULARIO, 'interacoes': K.INTERACOES,
           'condicoes': K.CONDICOES, 'blocos': blocos, 'requer': requer}
    (RAIZ / 'assets/js/conhecimento.js').write_text(
        '/* Gerado por tools/gen_conhecimento.py a partir de tools/conhecimento.py e tools/blocos_novos.py. Não edite à mão. */\n'
        'window.GP_CON = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    escreve_matriz(D, G, blocos)
    nm = sum(len(m['regras']) for m in K.FORMULARIO.values())
    print(f"formulário: {len(K.FORMULARIO)} medicamentos, {nm} regras · interações: {len(K.INTERACOES)} · condições: {len(K.CONDICOES)}")

# ------------------------------------------------------------------ matriz legível
COND_NOME = {'dm2': 'diabetes tipo 2', 'dm1': 'diabetes tipo 1', 'has': 'hipertensão', 'dsl': 'dislipidemia', 'asma': 'asma', 'hiv': 'HIV',
             'ic': 'insuficiência cardíaca', 'dac': 'doença arterial coronariana', 'avc': 'AVC prévio', 'dap': 'doença arterial periférica',
             'drc': 'doença renal crônica', 'fa': 'fibrilação atrial', 'dpoc': 'DPOC', 'hipotireoidismo': 'hipotireoidismo', 'gota': 'gota',
             'epilepsia': 'epilepsia', 'demencia': 'demência', 'hpb': 'hiperplasia prostática', 'tb': 'tuberculose', 'osteoporose': 'osteoporose',
             'parkinson': 'Parkinson', 'depressao': 'depressão', 'bipolar': 'transtorno bipolar'}
LAB_NOME = {'k': 'potássio', 'na': 'sódio', 'pas': 'PA sistólica', 'rni': 'RNI', 'tsh': 'TSH', 'litemia': 'litemia', 'acido_urico': 'ácido úrico',
            'fc': 'frequência cardíaca', 'digoxina': 'digoxina sérica', 'glic_min': 'menor glicemia', 'glic_max': 'maior glicemia', 'rac': 'RAC',
            'fe': 'fração de ejeção', 'creat': 'creatinina', 'b12': 'vitamina B12', 'tgo': 'enzimas hepáticas', 'tg': 'triglicerídeos', 'act': 'ACT',
            'hba1c': 'HbA1c', 'ldl': 'LDL', 'tfg': 'TFG'}
BLOCO_DE = {'tfg': 'Situação/Outros + Perfil', 'clcr': 'Situação/Outros + Perfil', 'idade': 'Perfil', 'sexo': 'Perfil', 'fertil': 'Perfil',
            'gestante': 'Perfil', 'alcool': 'Perfil', 'fumante': 'Perfil', 'fragil': 'Perfil/Outros', 'peso': 'Perfil', 'contracepcao': 'Perfil/Outros',
            'cond': 'Situação/Outros', 'sem_cond': 'Situação', 'sint': 'Queixa/Outros', 'lab': 'Situação/Outros', 'classe': 'Situação/Outros',
            'droga': 'Situação/Outros', 'alergia': 'Outros', 'fato': 'Experiência/Outros/Perfil'}

def lista(v): return v if isinstance(v, list) else [v]

def descreve(q):
    P = []
    for k, v in q.items():
        if k == 'tfg<': P.append(f'TFG < {v}')
        elif k == 'tfg>=': P.append(f'TFG ≥ {v}')
        elif k == 'tfg?': P.append('sem creatinina para estimar a TFG')
        elif k == 'clcr<': P.append(f'ClCr < {v}')
        elif k == 'idade>=': P.append(f'idade ≥ {v}')
        elif k == 'idade<': P.append(f'idade < {v}')
        elif k == 'peso>=': P.append(f'peso ≥ {v} kg')
        elif k == 'peso<': P.append(f'peso < {v} kg')
        elif k == 'dose>': P.append(f'dose diária > {v}')
        elif k == 'sn': P.append('uso quando necessário' if v else 'uso contínuo')
        elif k == 'dose<': P.append(f'dose diária < {v}')
        elif k == 'fertil': P.append('mulher em idade fértil')
        elif k == 'contracepcao': P.append('sem contracepção informada' if v is False else 'com contracepção')
        elif k == 'gestante': P.append('gestante' if v else 'não gestante')
        elif k == 'alcool': P.append({'pesado': 'álcool frequente/excessivo', 'leve': 'álcool moderado regular', 'qualquer': 'qualquer consumo de álcool'}[v])
        elif k == 'fumante': P.append('fumante')
        elif k == 'fragil': P.append('fragilidade')
        elif k == 'cond': P.append(' ou '.join(COND_NOME.get(c, c) for c in lista(v)))
        elif k == 'sem_cond': P.append('sem ' + ' nem '.join(COND_NOME.get(c, c) for c in lista(v)))
        elif k == 'sint': P.append('sintoma: ' + ' ou '.join(lista(v)))
        elif k == 'lab>': P.append(f'{LAB_NOME.get(v[0], v[0])} > {v[1]}')
        elif k == 'lab<': P.append(f'{LAB_NOME.get(v[0], v[0])} < {v[1]}')
        elif k == 'sem_lab': P.append(f'sem {LAB_NOME.get(v, v)} recente')
        elif k == 'classe': P.append('em uso de ' + ' ou '.join(lista(v)))
        elif k == 'sem_classe': P.append('sem ' + ' nem '.join(lista(v)))
        elif k == 'droga': P.append('em uso de ' + ' ou '.join(lista(v)))
        elif k == 'sem_droga': P.append('sem ' + ' nem '.join(lista(v)))
        elif k == 'alergia': P.append('alergia a ' + v)
        elif k == 'fato': P.append(v.replace('_', ' '))
        elif k == 'sem_fato': P.append('sem ' + v.replace('_', ' '))
        elif k == 'ativo': P.append('medicamento em uso')
        elif k == 'xr': P.append('forma de liberação prolongada')
        elif k == 'any': P.append('(' + ' ou '.join(descreve(x) for x in v) + ')')
        elif k == 'all': P.append('(' + ' e '.join(descreve(x) for x in v) + ')')
        elif k == 'pa_fora': P.append('PA fora da meta individual')
        elif k == 'hba1c_fora': P.append('HbA1c fora da meta individual')
        elif k == 'ldl_fora': P.append('LDL acima da meta do risco cardiovascular')
        elif k == 'supertrat': P.append('HbA1c muito abaixo da meta com hipoglicemiante')
        elif k == 'cardiorrenal': P.append('doença cardiovascular, IC ou doença renal')
        elif k == 'acb>=': P.append(f'carga anticolinérgica ≥ {v}')
        elif k == 'sedativos>=': P.append(f'{v} ou mais sedativos')
        elif k == 'qt>=': P.append(f'{v} ou mais medicamentos que prolongam o QT')
        else: P.append(f'{k}={v}')
    return ' e '.join(P) if P else 'sempre'

def blocos_q(q):
    b = set()
    for k in q:
        kk = 'lab' if k.startswith('lab') or k.startswith('sem_lab') else k.rstrip('<>=?')
        if kk in ('any', 'all'):
            for x in q[k]: b |= blocos_q(x)
        elif kk in BLOCO_DE: b.add(BLOCO_DE[kk])
    return b

def escreve_matriz(D, G, B):
    nome = {c: t for _, _, its in G['grupos'] for c, t in its}
    L = ['# Matriz de cruzamentos do Gerador de Pacientes', '',
         'Gerada por `tools/gen_conhecimento.py` a partir de `tools/conhecimento.py`. É o documento para validação clínica das regras do motor.', '',
         '## Como o motor funciona', '',
         'Cada bloco do caso publica **fatos**: o perfil publica idade, sexo, peso, altura, hábitos, gestação e fragilidade; a situação clínica publica condições, exames e a lista estruturada de medicamentos (dose, posologia prescrita, o que a pessoa realmente toma, automedicação, liberação prolongada); a queixa publica sintomas; a experiência e as outras informações publicam fatos como alergias, relatos de problema renal, quedas, contracepção, exames trazidos e medicamentos ou fitoterápicos usados por conta própria.',
         '', 'Cada medicamento traz um **contrato**: análises já previstas que só disparam quando algum outro bloco fornece o fato que as ativa. O motor também calcula fatos derivados:',
         '', '- **TFG estimada** pela equação CKD-EPI 2021 (creatinina da situação ou das outras informações + idade e sexo do perfil). Hemodiálise relatada assume TFG abaixo de 15.',
         '- **Depuração de creatinina** por Cockcroft-Gault (usa também o peso do perfil).',
         '- **Idade fértil** (mulher de 15 a 49 anos não gestante) e **fragilidade** (acamado, quedas, demência ou 80 anos ou mais com limitação motora).',
         '- **Metas individuais**: PA abaixo de 130/80 mmHg para todos os hipertensos, individualizada (até 140/90) em pessoa frágil ou com 80 anos ou mais (HAS 2025); HbA1c abaixo de 7% no adulto, 7,5% na pessoa idosa robusta e 8% na frágil ou com TFG abaixo de 45 (SBD 2025); LDL conforme a categoria de risco da Diretriz de Dislipidemias 2025 (baixo < 115, intermediário < 100, alto < 70, muito alto < 50, extremo < 40 mg/dL).',
         '- **Risco cardiovascular** pelos critérios clínicos da diretriz de 2025 (o motor não calcula o escore PREVENT): doença aterosclerótica = muito alto, e extremo se houver 2 ou mais condições de alto risco; diabetes com doença renal, albuminúria ou LDL ≥ 190 = muito alto; diabetes em homem a partir de 50 ou mulher a partir de 56 anos, DRC ou LDL ≥ 190 = alto; hipertensão, tabagismo ou 55 anos ou mais = intermediário.',
         '- **CHA₂DS₂-VA** na fibrilação atrial, **carga anticolinérgica** (escala ACB), número de sedativos e de medicamentos que prolongam o QT.',
         '', '**E** = essencial (conta para a nota); **A** = aceito (vale pontos extras). A coluna "Blocos" mostra de onde vêm os fatos que disparam a regra, além da própria situação clínica.', '']
    L += ['## 1. Contratos dos medicamentos', '']
    for k, m in sorted(K.FORMULARIO.items(), key=lambda x: x[1]['nome']):
        if not m['regras']:
            continue
        L += [f"### {m['nome']}", '', f"Classes: {', '.join(m['classes'])}" + (f" · ACB {m['acb']}" if m['acb'] else ''), '',
              '| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |', '|---|---|---|---|---|---|']
        for r in m['regras']:
            L.append(f"| {descreve(r['q'])} | {', '.join(sorted(blocos_q(r['q']))) or 'Situação'} | {r['c']} · {nome[r['c']]} | {'E' if r['e'] else 'A'} | {re.sub(r'\{(\w+)\}', r'[\1]', r['t'].replace('{med}', m['nome'])).replace('|', '/')} | {K.REFS[r['r']]} |")
        L.append('')
    L += ['## 2. Interações entre medicamentos', '', 'A e B podem ser um medicamento ou uma classe. Os dois precisam estar em uso; podem vir de blocos diferentes (por exemplo, a situação traz a varfarina e as outras informações trazem o ginkgo).', '',
          '| A | B | Condição extra | PF | Peso | Texto | Fonte |', '|---|---|---|---|---|---|---|']
    for r in K.INTERACOES:
        L.append(f"| {r['a']} | {r['b']} | {descreve(r['tambem']) if r.get('tambem') else ''} | {r['c']} | {'E' if r['e'] else 'A'} | {re.sub(r'\{(\w+)\}', r'[\1]', r['t']).replace('|', '/')} | {K.REFS[r['r']]} |")
    L += ['', '## 3. Regras por condição clínica, metas e necessidades', '', '| Gatilho | Blocos | Alvo | PF | Peso | Texto | Fonte |', '|---|---|---|---|---|---|---|']
    for r in K.CONDICOES:
        L.append(f"| {descreve(r['q'])} | {', '.join(sorted(blocos_q(r['q']))) or 'Situação'} | {r['alvo']} | {r['c']} | {'E' if r['e'] else 'A'} | {re.sub(r'\{(\w+)\}', r'[\1]', r['t']).replace('|', '/')} | {K.REFS[r['r']]} |")
    L += ['', '## 4. Fatos publicados pelos blocos', '', '### Situações clínicas (medicamentos reconhecidos e exames)', '']
    for i, f in enumerate(B['situacao']):
        meds = ', '.join(K.FORMULARIO[m['k']]['nome'] + (f" ({m['dose_dia']}/dia)" if m['dose_dia'] else '') + ('' if m['ativo'] else ' [não toma]') + (' [automedicação]' if m['auto'] else '') for m in f['meds'])
        labs = ', '.join(f'{LAB_NOME.get(k, k)} {v}' for k, v in f['labs'].items())
        L.append(f"- **Situação {i}** · condições: {', '.join(COND_NOME.get(c, c) for c in f['cond']) or 'nenhuma'} · medicamentos: {meds} · exames: {labs or 'nenhum'}")
    L += ['', '### Outras informações que publicam fatos', '']
    for i, f in enumerate(B['outros']):
        if f: L.append(f"- **Outros {i}**: {D['outros'][i]['t'][:90]} → `{json.dumps(f, ensure_ascii=False)}`")
    L += ['', '### Queixas que publicam sintomas', '']
    for i, f in enumerate(B['queixa']):
        if f['sint']: L.append(f"- **Queixa {i}** ({D['queixa'][i]['tipo']}): {', '.join(f['sint'])}")
    L += ['', '## 5. Limites conhecidos', '',
          '- O motor não calcula o escore PREVENT nem o risco de sangramento (HAS-BLED); usa critérios clínicos simplificados.',
          '- A fração de ejeção só é conhecida quando a situação informa; sem ela, os 4 pilares da IC contam como aceitos, não essenciais.',
          '- A dose diária é lida do texto (dose × número de tomadas). Esquemas complexos (doses diferentes em dias diferentes) podem não ser lidos.',
          '- Fitoterápicos de composição desconhecida geram alerta genérico; o motor não identifica a planta.',
          '- O gabarito é didático e não substitui o julgamento clínico nem a consulta às diretrizes completas.', '']
    (RAIZ / 'docs/matriz-de-cruzamentos.md').write_text('\n'.join(L), encoding='utf-8')

if __name__ == '__main__':
    main()
