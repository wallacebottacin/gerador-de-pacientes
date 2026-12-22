"""Base de conhecimento do motor de regras do Gerador de Pacientes.

Cada bloco do caso funciona como uma "API": publica FATOS (idade, sexo, peso, condições,
exames, medicamentos, sintomas, alergias, hábitos) e cada medicamento publica CONTRATOS,
isto é, análises que já ficam previstas e só disparam quando outro bloco fornece o fato
que as ativa. Exemplo: a metformina carrega regras de função renal; elas só disparam se
algum bloco trouxer creatinina (o motor estima a TFG com a idade e o sexo do perfil) ou um
relato de problema renal.

Linguagem das condições (todas as chaves de um objeto precisam ser verdadeiras):
  tfg< / tfg>= / tfg?      TFG estimada (CKD-EPI 2021); tfg? = false quando não há creatinina
  clcr< / clcr>=           depuração de creatinina (Cockcroft-Gault, usa o peso)
  idade>= / idade<         idade em anos
  sexo, fertil, gestante   fertil = mulher de 15 a 49 anos não gestante
  alcool                   'pesado' ou 'qualquer'
  fumante, fragil, quedas, contracepcao (True/False/None)
  cond / sem_cond          condição clínica (lista = qualquer uma)
  sint                     sintoma trazido pela queixa ou por outro bloco
  lab> / lab< / sem_lab    exame: ['k', 5.5]
  dose> / dose<            dose diária do próprio medicamento, em mg (ou UI)
  peso>= / peso<           peso em kg
  classe / sem_classe      classe de OUTRO medicamento em uso (lista = qualquer uma)
  droga / sem_droga        chave de OUTRO medicamento em uso
  alergia                  classe alérgica relatada
  fato / sem_fato          fato booleano qualquer (tritura, drc_relato, sal_light...)
  ativo                    o próprio medicamento está sendo tomado
  any / not                composição
"""

REFS = {
    'HAS2025': 'Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN)',
    'SBD2025': 'Diretriz da Sociedade Brasileira de Diabetes 2025',
    'SBD2026': 'Diretriz da SBD 2026: doença renal do diabetes',
    'DISLIP2025': 'Diretriz Brasileira de Dislipidemias e Prevenção da Aterosclerose 2025 (SBC)',
    'KDIGO': 'KDIGO 2024 (DRC) e KDIGO diabetes na DRC',
    'BEERS': 'Critérios de Beers da AGS, 2023',
    'STOPP': 'Critérios STOPP/START, versão 3 (2023)',
    'GINA': 'GINA 2025 (asma)',
    'GOLD': 'GOLD 2025 (DPOC)',
    'GINA_GOLD': 'GINA 2025 (asma) e GOLD 2025 (DPOC)',
    'OMS_CME': 'Critérios médicos de elegibilidade para uso de contraceptivos (OMS)',
    'FEBRASGO': 'Recomendações da FEBRASGO e do Ministério da Saúde para o planejamento da gravidez',
    'IC': 'Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC',
    'FA': 'Diretrizes de fibrilação atrial (SBC e ESC 2024)',
    'TB': 'Manual de Recomendações para o Controle da Tuberculose no Brasil (Ministério da Saúde)',
    'HIV': 'PCDT para Manejo da Infecção pelo HIV em Adultos (Ministério da Saúde)',
    'ANVISA_VPA': 'Alerta da Anvisa e da EMA sobre valproato em mulheres em idade fértil',
    'BULA': 'Bula aprovada pela Anvisa',
    'GOTA': 'Recomendações da Sociedade Brasileira de Reumatologia para gota',
    'TIREOIDE': 'Consenso brasileiro de hipotireoidismo (SBEM)',
    'LITIO': 'Diretrizes de transtorno bipolar (CANMAT/ISBD)',
    'GEST': 'Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde)',
    'ACB': 'Escala de carga anticolinérgica (Anticholinergic Cognitive Burden)',
    'INTERACAO': 'Bases de interação (Micromedex, Lexicomp) e bula',
    'OSTEO': 'Diretrizes brasileiras para osteoporose (ABRASSO, FEBRASGO)',
    'TABACO': 'PCDT do Tabagismo (Ministério da Saúde)',
}

# Propriedades das classes. Um medicamento herda as propriedades das suas classes.
CLASSES = {
    'ieca': ['sraa', 'k_up'], 'bra': ['sraa', 'k_up'], 'poupador_k': ['k_up', 'diuretico'], 'k_supl': ['k_up'],
    'tiazidico': ['k_down', 'diuretico', 'na_down'], 'diur_alca': ['k_down', 'diuretico'],
    'bcc_dhp': ['anti_has'], 'bcc_ndhp': ['bradi', 'anti_has'], 'bb': ['bradi', 'anti_has'], 'bb_ns': ['bradi', 'anti_has', 'bronco'],
    'alfa_bloq': ['ortostat'], 'central': ['sedativo', 'ortostat', 'bradi'],
    'aine': ['sangra', 'gastrolesivo', 'nefrotox'], 'aas': ['sangra', 'gastrolesivo', 'antiplaq'], 'antiplaq': ['sangra'], 'anticoag': ['sangra'],
    'isrs': ['serot', 'sangra', 'na_down'], 'tca': ['serot', 'sedativo', 'ortostat'], 'bdz': ['sedativo'], 'z': ['sedativo'],
    'antihist1': ['sedativo'], 'antipsic': ['sedativo', 'ortostat'], 'opioide': ['sedativo'], 'tramadol': ['serot', 'sedativo', 'opioide'],
    'sulfonilureia': ['hipoglic'], 'insulina': ['hipoglic'], 'corticoide': ['gastrolesivo', 'hiperglic'],
    'anticonv_indutor': ['indutor'], 'rifamicina': ['indutor'], 'ipde5': [], 'nitrato': ['ortostat'],
    'iache': ['bradi'], 'antimuscarinico': [], 'digitalico': ['bradi'], 'amiodarona': ['bradi', 'qt', 'inib_cyp'],
    'macrolideo': ['qt'], 'quinolona': ['qt'], 'azolico': ['inib_cyp'],
}

def M(nome, sin, classes, acb=0, regras=(), **kw):
    d = {'nome': nome, 'sin': sin, 'classes': list(classes), 'acb': acb, 'regras': [dict(r) for r in regras]}
    d.update(kw)
    return d

def R(q, c, e, t, r='BULA'):
    return {'q': q, 'c': c, 'e': e, 't': t, 'r': r}

# Regras reutilizáveis ---------------------------------------------------------------
def gest(t, ess=True):
    return R({'gestante': True}, 'sp9', ess, '{med} na gestação: ' + t, 'GEST')

def fertil(t, ess=False, ref='GEST'):
    return R({'fertil': True, 'contracepcao': False}, 'sp9' if ess else 'sp18', ess, '{med} em mulher em idade fértil sem método contraceptivo informado: ' + t, ref)

def beers(t, ess=True, idade=65, cod='sp9'):
    return R({'idade>=': idade}, cod, ess, '{med} em pessoa com {idade} anos: ' + t + ' (potencialmente inapropriado).', 'BEERS')

def alcool(t, ess_pesado=True):
    return [R({'alcool': 'pesado'}, 'sp14', ess_pesado, 'Consumo frequente ou excessivo de álcool com {med}: ' + t + '.'),
            R({'alcool': 'leve'}, 'sp14', False, 'Consumo regular, ainda que moderado, de álcool com {med}: ' + t + '. Orientar.')]

def ram(sint, t, ess=False, cod='re3'):
    return R({'sint': sint, 'ativo': True}, cod, ess, t)

SRAA_GEST = gest('IECA e BRA são contraindicados (toxicidade fetal no 2º e 3º trimestres). Substituir.')
SRAA_FERTIL = fertil('IECA e BRA são fetotóxicos. Confirmar método contraceptivo e planejar troca se houver desejo de gestação.')
ESTAT_GEST = gest('estatinas devem ser suspensas na gestação.', ess=True)
AINE_COMUNS = [
    R({'any': [{'tfg<': 30}, {'fato': 'drc_relato'}]}, 'sp9', True, '{med} com função renal reduzida (TFG {tfg}) ou problema renal relatado: risco de lesão renal aguda. Evitar.', 'KDIGO'),
    R({'tfg<': 60, 'tfg>=': 30}, 'sp16', False, '{med} com TFG {tfg}: usar o menor tempo possível ou preferir alternativa (paracetamol, dipirona, tópico).', 'KDIGO'),
    R({'cond': ['ic']}, 'sp9', True, '{med} na insuficiência cardíaca: retém sódio e água e descompensa a IC.', 'IC'),
    R({'alergia': 'aine'}, 'sp9', True, 'Alergia relatada a anti-inflamatórios e uso de {med}.'),
    R({'cond': ['asma'], 'alergia': 'aine'}, 'sp9', True, 'Asma com reação a anti-inflamatório: risco de broncoespasmo grave com {med}.', 'GINA'),
    R({'cond': ['dac']}, 'sp16', False, '{med} aumenta o risco cardiovascular em quem já teve infarto.', 'BEERS'),
    R({'cond': ['has'], 'lab>': ['pas', 129]}, 'sp16', False, '{med} eleva a pressão e reduz o efeito dos anti-hipertensivos; a PA está acima da meta.', 'HAS2025'),
    R({'idade>=': 65, 'sem_classe': 'ibp'}, 'sp9', True, '{med} de uso contínuo em pessoa com {idade} anos, sem gastroproteção: risco de sangramento digestivo e de lesão renal.', 'BEERS'),
    R({'gestante': True}, 'sp9', True, '{med} na gestação: evitar, sobretudo a partir de 20 semanas (oligoâmnio, fechamento do ducto arterial).', 'GEST'),
    ram('dispepsia', 'A azia ou a dor no estômago pode ser efeito do {med}.', False),
    ram('edema', 'O inchaço pode ser retenção de sódio e água causada pelo {med}.', False),
] + alcool('aumenta o risco de sangramento gastrointestinal')

BDZ_COMUNS = [beers('benzodiazepínicos aumentam quedas, fraturas, confusão e acidentes', True),
              R({'any': [{'fato': 'quedas'}, {'fragil': True}]}, 'sp9', True, '{med} em quem tem quedas ou fragilidade: risco alto de nova queda e fratura.', 'STOPP'),
              R({'cond': ['dpoc']}, 'sp16', False, '{med} na DPOC: depressão respiratória.', 'STOPP'),
              gest('benzodiazepínicos no fim da gestação causam síndrome do bebê hipotônico e abstinência neonatal.', False),
              ram('sonolencia', 'A sonolência ou o esquecimento podem ser efeito do {med}.'),
              ram('queda', 'A queda pode ter relação com o {med} (sedação, lentidão de reflexos).', True)] + alcool('soma sedação, risco de queda e depressão respiratória')

SULF_COMUNS = [ram('hipoglicemia', 'Os sintomas sugerem hipoglicemia causada pelo {med}.', True),
               R({'lab<': ['glic_min', 70]}, 're3', True, 'Glicemia de {glic_min} mg/dL com {med}: hipoglicemia.', 'SBD2025'),
               gest('sulfonilureias não são a escolha na gestação; a insulina é preferida.', False)] + alcool('risco de hipoglicemia, inclusive tardia')

ISGLT2 = [
    R({'tfg<': 20, 'ativo': True}, 'mo1', False, '{med} com TFG {tfg}: não iniciar abaixo de 20, mas pode ser mantido até a diálise se já estava em uso. Acompanhar com o nefrologista.', 'KDIGO'),
    R({'tfg<': 45, 'tfg>=': 20, 'cond': ['dm2'], 'sem_cond': ['ic']}, 'mo2', False, '{med} com TFG {tfg}: o efeito sobre a glicemia diminui, mas a proteção renal e cardíaca continua. Pode ser preciso outro antidiabético para a HbA1c.', 'SBD2026'),
    R({'cond': ['dm1']}, 'sp9', True, '{med} no diabetes tipo 1 (fora de indicação aprovada no SUS): risco de cetoacidose euglicêmica.', 'SBD2025'),
    R({'idade>=': 75, 'sem_fato': 'hidratacao_ok'}, 'mo2', False, '{med} em pessoa com {idade} anos: orientar hidratação e ficar atento a tontura e infecção urinária.', 'SBD2025'),
    ram('itu', 'A infecção urinária pode estar relacionada ao {med} (glicosúria).'),
    ram('candidiase', 'A candidíase genital é efeito conhecido do {med}.'),
    ram('desidratacao', 'Com desidratação, o {med} deve ser suspenso temporariamente (risco de cetoacidose e de lesão renal).', True),
    gest('não recomendado na gestação; a insulina é a escolha.'),
]

ESTATINA_COMUNS = [ESTAT_GEST, fertil('estatinas devem ser suspensas se houver gestação; orientar contracepção.', False),
                   ram('mialgia', 'Dor muscular pode ser miopatia associada à {med}. Avaliar intensidade e dosar CK se for importante.'),
                   R({'tfg<': 30, 'dose>': 20}, 'sp5', False, '{med} {dose} mg/dia com TFG {tfg}: rever dose na DRC avançada.', 'KDIGO')]

FORMULARIO = {
    # ---------------- Anti-hipertensivos e cardiovasculares
    'hidroclorotiazida': M('Hidroclorotiazida', r'hidroclorotiazida|\bhctz\b', ['tiazidico'], regras=[
        R({'tfg<': 30}, 'sp10', False, '{med} perde efeito com TFG {tfg}; a clortalidona ou um diurético de alça funcionam melhor.', 'HAS2025'),
        R({'cond': ['gota']}, 'sp16', True, '{med} aumenta o ácido úrico e precipita crises de gota.', 'GOTA'),
        R({'lab<': ['na', 135]}, 're3', True, 'Sódio baixo ({na} mEq/L) com {med}: hiponatremia por tiazídico.', 'BULA'),
        R({'lab<': ['k', 3.5]}, 're3', True, 'Potássio baixo ({k} mEq/L) com {med}.', 'BULA'),
        R({'sem_lab': 'k', 'ativo': True}, 'mo1', False, 'Uso de {med} sem potássio e sódio recentes: solicitar.', 'HAS2025'),
        R({'idade>=': 65, 'lab<': ['na', 135]}, 'sp16', True, 'Pessoa idosa com hiponatremia em uso de {med}.', 'BEERS'),
        ram('caibra', 'Cãibras podem indicar potássio ou magnésio baixos pelo {med}.'),
        ram('tontura', 'A tontura pode ser queda da pressão ou desidratação pelo {med}.'),
        gest('diuréticos não são usados para tratar hipertensão na gestação (reduzem o volume plasmático).', False)]),
    'clortalidona': M('Clortalidona', r'clortalidona', ['tiazidico'], regras=[
        R({'cond': ['gota']}, 'sp16', True, '{med} aumenta o ácido úrico e precipita crises de gota.', 'GOTA'),
        R({'lab<': ['na', 135]}, 're3', True, 'Sódio baixo ({na} mEq/L) com {med}.', 'BULA'),
        R({'sem_lab': 'k', 'ativo': True}, 'mo1', False, 'Uso de {med} sem potássio e sódio recentes: solicitar.', 'HAS2025'),
        gest('diuréticos não são usados para tratar hipertensão na gestação.', False)]),
    'furosemida': M('Furosemida', r'furosemida', ['diur_alca'], regras=[
        R({'lab<': ['k', 3.5]}, 're3', True, 'Potássio baixo ({k} mEq/L) com {med}.', 'BULA'),
        R({'sem_lab': 'k', 'ativo': True}, 'mo1', False, 'Uso de {med} sem potássio, sódio e creatinina recentes: solicitar.', 'IC'),
        R({'sem_cond': ['ic', 'drc'], 'cond': ['has']}, 'sp15', False, '{med} não é a melhor escolha para hipertensão sem IC ou DRC avançada; preferir tiazídico.', 'HAS2025'),
        ram('tontura', 'A tontura pode ser hipotensão ou desidratação pelo {med}.')]),
    'espironolactona': M('Espironolactona', r'espironolactona', ['poupador_k'], regras=[
        R({'tfg<': 30}, 'sp9', True, '{med} com TFG {tfg}: risco alto de hiperpotassemia. Evitar.', 'IC'),
        R({'lab>': ['k', 5.0]}, 're3', True, 'Potássio de {k} mEq/L com {med}: hiperpotassemia.', 'IC'),
        R({'sem_lab': 'k', 'ativo': True}, 'mo1', True, 'Uso de {med} sem potássio e creatinina recentes: obrigatório monitorar.', 'IC'),
        R({'fato': 'sal_light'}, 'sp14', True, 'Sal light (cloreto de potássio) com {med}: risco de hiperpotassemia.', 'INTERACAO'),
        ram('ginecomastia', 'Ginecomastia ou dor mamária é efeito conhecido da {med}; a eplerenona é alternativa.'),
        gest('antiandrogênico; evitar na gestação.', False)]),
    'enalapril': M('Enalapril', r'enalapril', ['ieca'], regras=[SRAA_GEST, SRAA_FERTIL,
        R({'lab>': ['k', 5.5]}, 're3', True, 'Potássio de {k} mEq/L com {med}: hiperpotassemia.', 'KDIGO'),
        R({'sem_lab': 'creat', 'ativo': True}, 'mo1', False, 'Uso de {med} sem creatinina e potássio recentes: solicitar.', 'HAS2025'),
        R({'tfg<': 30, 'dose>': 20}, 'sp5', False, '{med} {dose} mg/dia com TFG {tfg}: rever dose e monitorar potássio.', 'KDIGO'),
        ram('tosse', 'Tosse seca persistente é efeito clássico do {med} (IECA). Trocar por um BRA.', True),
        ram('angioedema', 'Inchaço de lábios, língua ou face com {med}: angioedema. Suspender e encaminhar com urgência.', True, 're4')]),
    'captopril': M('Captopril', r'captopril', ['ieca'], regras=[SRAA_GEST, SRAA_FERTIL,
        R({'lab>': ['k', 5.5]}, 're3', True, 'Potássio de {k} mEq/L com {med}: hiperpotassemia.', 'KDIGO'),
        R({'sem_lab': 'creat', 'ativo': True}, 'mo1', False, 'Uso de {med} sem creatinina e potássio recentes: solicitar.', 'HAS2025'),
        R({'cond': ['has', 'ic']}, 'sp17', False, '{med} precisa de 2 a 3 tomadas por dia; enalapril ou losartana facilitam a adesão.', 'HAS2025'),
        ram('tosse', 'Tosse seca persistente é efeito clássico do {med} (IECA). Trocar por um BRA.', True)]),
    'lisinopril': M('Lisinopril', r'lisinopril', ['ieca'], regras=[SRAA_GEST, SRAA_FERTIL,
        R({'lab>': ['k', 5.5]}, 're3', True, 'Potássio de {k} mEq/L com {med}: hiperpotassemia.', 'KDIGO'),
        R({'sem_lab': 'creat', 'ativo': True}, 'mo1', False, 'Uso de {med} sem creatinina e potássio recentes: solicitar.', 'HAS2025'),
        ram('tosse', 'Tosse seca persistente é efeito clássico do {med} (IECA). Trocar por um BRA.', True)]),
    'losartana': M('Losartana', r'losartana', ['bra'], regras=[SRAA_GEST, SRAA_FERTIL,
        R({'lab>': ['k', 5.5]}, 're3', True, 'Potássio de {k} mEq/L com {med}: hiperpotassemia.', 'KDIGO'),
        R({'sem_lab': 'creat', 'ativo': True}, 'mo1', False, 'Uso de {med} sem creatinina e potássio recentes: solicitar.', 'HAS2025'),
        R({'dose<': 100, 'cond': ['has'], 'lab>': ['pas', 129]}, 'sp4', False, '{med} {dose} mg/dia com PA fora da meta: há espaço para otimizar a dose (até 100 mg/dia) ou associar.', 'HAS2025')]),
    'valsartana': M('Valsartana', r'valsartana', ['bra'], regras=[SRAA_GEST, SRAA_FERTIL,
        R({'lab>': ['k', 5.5]}, 're3', True, 'Potássio de {k} mEq/L com {med}: hiperpotassemia.', 'KDIGO'),
        R({'sem_lab': 'creat', 'ativo': True}, 'mo1', False, 'Uso de {med} sem creatinina e potássio recentes: solicitar.', 'HAS2025')]),
    'anlodipino': M('Anlodipino', r'anlodipin', ['bcc_dhp'], regras=[
        ram('edema', 'O inchaço nos tornozelos é efeito comum do {med}, dose-dependente. Associar IECA/BRA ou reduzir a dose.'),
        ram('cefaleia', 'Dor de cabeça e rubor podem ser efeito vasodilatador do {med}.')]),
    'nifedipino': M('Nifedipino', r'nifedipin', ['bcc_dhp'], regras=[
        R({'xr': False, 'cond': ['has']}, 'sp9', True, '{med} de liberação imediata para hipertensão crônica: queda brusca da pressão e taquicardia reflexa.', 'BEERS'),
        R({'fato': 'tritura'}, 'ad3', True, '{med} retard não pode ser triturado ou partido.', 'BULA'),
        ram('edema', 'O inchaço nos tornozelos é efeito comum do {med}.')], xr=True),
    'atenolol': M('Atenolol', r'atenolol', ['bb'], regras=[
        R({'cond': ['has'], 'sem_cond': ['dac', 'ic', 'fa']}, 'sp15', False, '{med} isolado não é primeira linha na hipertensão sem indicação específica (IECA/BRA, BCC ou tiazídico são preferidos).', 'HAS2025'),
        R({'tfg<': 30, 'dose>': 50}, 'sp5', False, '{med} é eliminado pelos rins: com TFG {tfg}, a dose máxima é 50 mg/dia.', 'BULA'),
        R({'lab<': ['fc', 55]}, 're3', True, 'Frequência cardíaca de {fc} bpm com {med}: bradicardia.', 'BULA'),
        ram('bradicardia', 'Cansaço e pulso lento podem ser bradicardia pelo {med}.'),
        gest('o atenolol está associado a restrição de crescimento fetal; não é a escolha na gestação.', False)]),
    'carvedilol': M('Carvedilol', r'carvedilol', ['bb_ns'], regras=[
        R({'cond': ['asma']}, 'sp9', True, '{med} é betabloqueador não seletivo: contraindicado na asma (broncoespasmo).', 'GINA'),
        R({'lab<': ['fc', 55]}, 're3', True, 'Frequência cardíaca de {fc} bpm com {med}: bradicardia.', 'BULA'),
        ram('tontura', 'Tontura ao levantar pode ser hipotensão ortostática pelo {med} (bloqueio alfa).')]),
    'propranolol': M('Propranolol', r'propranolol', ['bb_ns'], regras=[
        R({'cond': ['asma', 'dpoc']}, 'sp9', True, '{med} é betabloqueador não seletivo: contraindicado na asma e evitado na DPOC.', 'GINA_GOLD'),
        R({'cond': ['dm1', 'dm2'], 'classe': 'insulina'}, 'sp16', True, '{med} mascara os sinais de hipoglicemia em quem usa insulina.', 'SBD2025'),
        R({'cond': ['has'], 'sem_cond': ['dac', 'fa']}, 'sp15', False, '{med} não é primeira linha na hipertensão.', 'HAS2025')]),
    'metoprolol': M('Succinato de metoprolol', r'metoprolol', ['bb'], xr=True, regras=[
        R({'fato': 'tritura'}, 'ad3', True, '{med} é de liberação prolongada e não pode ser triturado.', 'BULA'),
        R({'lab<': ['fc', 55]}, 're3', True, 'Frequência cardíaca de {fc} bpm com {med}.', 'BULA')]),
    'bisoprolol': M('Bisoprolol', r'bisoprolol', ['bb'], regras=[
        R({'dose>': 10}, 'sp5', True, '{med} {dose} mg/dia ultrapassa a dose máxima de 10 mg/dia.', 'IC'),
        R({'lab<': ['fc', 55]}, 're3', True, 'Frequência cardíaca de {fc} bpm com {med}.', 'BULA')]),
    'clonidina': M('Clonidina', r'clonidina', ['central'], regras=[
        beers('evitar como anti-hipertensivo de rotina: sedação, bradicardia e hipotensão ortostática', False, cod='sp16'),
        R({'cond': ['has']}, 'sp15', False, '{med} não é primeira linha; reservar para hipertensão resistente.', 'HAS2025'),
        R({'fato': 'esquece'}, 'ad8', True, 'Esquecer doses de {med} causa hipertensão de rebote.', 'BULA'),
        ram('constipacao', 'A constipação e a boca seca podem ser efeito da {med}.')] + alcool('soma sedação', False)),
    'metildopa': M('Alfametildopa', r'metildopa', ['central'], regras=[
        beers('evitar como anti-hipertensivo de rotina: sedação, bradicardia e hipotensão ortostática', False, cod='sp16'),
        R({'cond': ['has'], 'gestante': False}, 'sp15', True, '{med} é reservada à gestação; fora dela, há opções mais efetivas e mais bem toleradas.', 'HAS2025')] + alcool('soma sedação', False)),
    'doxazosina': M('Doxazosina', r'doxazosina', ['alfa_bloq'], regras=[
        beers('hipotensão ortostática e quedas; não usar como anti-hipertensivo de rotina', False, cod='sp16'),
        ram('tontura', 'Tontura ao levantar pode ser hipotensão ortostática pela {med}.', True)]),
    'tansulosina': M('Tansulosina', r'tansulosina|tamsulosina', ['alfa_bloq'], regras=[
        ram('tontura', 'Tontura ao levantar pode ser hipotensão ortostática pela {med}.'),
        R({'fato': 'tritura'}, 'ad3', True, '{med} é cápsula de liberação modificada: não abrir nem triturar.', 'BULA')]),
    'digoxina': M('Digoxina', r'digoxina', ['digitalico'], regras=[
        R({'lab>': ['digoxina', 0.9]}, 're3', False, 'Digoxina sérica de {digoxina} ng/mL acima da faixa recomendada na IC (0,5 a 0,9).', 'IC'),
        R({'tfg<': 50, 'dose>': 0.125}, 'sp5', True, '{med} {dose} mg/dia com TFG {tfg}: reduzir a dose (eliminação renal).', 'BULA'),
        R({'lab<': ['k', 3.5]}, 'sp13', True, 'Potássio baixo ({k} mEq/L) aumenta a toxicidade da {med}.', 'BULA'),
        beers('evitar como primeira linha na FA e na IC; se usada, não passar de 0,125 mg/dia', False, cod='sp16'),
        ram('nausea', 'Náusea, falta de apetite e alterações visuais podem ser intoxicação por {med}.', True)]),
    'amiodarona': M('Amiodarona', r'amiodarona', ['amiodarona'], regras=[
        R({'sem_lab': 'tsh', 'ativo': True}, 'mo1', True, '{med} exige TSH, enzimas hepáticas e avaliação pulmonar periódicos.', 'FA'),
        R({'lab>': ['tsh', 4.5]}, 're5', True, 'TSH elevado em uso de {med}: hipotireoidismo induzido.', 'FA')]),
    'isossorbida': M('Mononitrato de isossorbida', r'isossorbida', ['nitrato'], regras=[
        ram('cefaleia', 'Dor de cabeça é efeito comum dos nitratos como a {med}.')]),
    'aas': M('AAS', r'\baas\b|[áa]cido acetilsalic', ['aas'], regras=[
        R({'sem_cond': ['dac', 'avc', 'dap'], 'idade>=': 70}, 'sp11', True, '{med} para prevenção primária em pessoa com {idade} anos: risco de sangramento supera o benefício.', 'BEERS'),
        R({'sem_cond': ['dac', 'avc', 'dap']}, 'sp11', False, '{med} sem doença aterosclerótica estabelecida: prevenção primária não é recomendada de rotina.', 'DISLIP2025'),
        R({'dose>': 100, 'cond': ['dac', 'avc']}, 'sp5', False, '{med} acima de 100 mg/dia não aumenta a proteção e eleva o sangramento.', 'BULA'),
        ram('sangramento', 'Sangramento pode estar relacionado ao {med}.', True),
        ram('dispepsia', 'A azia pode ser efeito gastrolesivo do {med}.')] + alcool('aumenta o risco de sangramento gastrointestinal', False)),
    'clopidogrel': M('Clopidogrel', r'clopidogrel', ['antiplaq'], regras=[
        ram('sangramento', 'Sangramento pode estar relacionado ao {med}.', True)]),
    'varfarina': M('Varfarina', r'varfarina', ['anticoag'], regras=[
        gest('teratogênica (embriopatia varfarínica). Trocar por heparina.'),
        fertil('é teratogênica; orientar contracepção e planejar gestação com o médico.', True),
        R({'sem_lab': 'rni', 'ativo': True}, 'mo1', True, 'Uso de {med} sem RNI recente.', 'FA'),
        R({'lab>': ['rni', 3.5]}, 're3', True, 'RNI de {rni} acima da faixa: risco de sangramento.', 'FA'),
        R({'idade>=': 65, 'cond': ['fa'], 'sem_fato': 'protese'}, 'sp15', False, 'Na FA não valvar, os anticoagulantes orais diretos têm menor risco de sangramento intracraniano que a {med} (quando disponíveis).', 'FA'),
        R({'fato': 'fitoterapico_desconhecido'}, 'sp13', True, 'Chá ou planta de composição desconhecida com {med}: muitas plantas alteram o RNI.', 'INTERACAO'),
        ram('sangramento', 'Sangramento com {med}: verificar o RNI.', True)] + alcool('altera o RNI e aumenta o risco de sangramento')),
    'sinvastatina': M('Sinvastatina', r'sinvastatina', ['estatina'], regras=ESTATINA_COMUNS + [
        R({'droga': 'amiodarona', 'dose>': 20}, 'sp13', True, '{med} acima de 20 mg/dia com amiodarona: risco de miopatia e rabdomiólise.', 'INTERACAO'),
        R({'cond': ['dac']}, 'sp15', True, '{med} não é estatina de alta intensidade; após infarto, preferir atorvastatina 40-80 mg ou rosuvastatina 20-40 mg.', 'DISLIP2025')]),
    'atorvastatina': M('Atorvastatina', r'atorvastatina', ['estatina'], regras=ESTATINA_COMUNS),
    'rosuvastatina': M('Rosuvastatina', r'rosuvastatina', ['estatina'], regras=ESTATINA_COMUNS + [
        R({'tfg<': 30, 'dose>': 10}, 'sp5', True, '{med} {dose} mg/dia com TFG {tfg}: máximo de 10 mg/dia.', 'BULA')]),
    'genfibrozila': M('Genfibrozila', r'genfibrozila|gemfibrozila', ['fibrato'], regras=[
        R({'tfg<': 30}, 'sp9', True, '{med} com TFG {tfg}: contraindicada.', 'BULA')]),
    'omega3': M('Ômega 3', r'[ôo]mega\s?3', ['suplemento'], regras=[
        R({'lab<': ['tg', 500]}, 'sp11', False, '{med} em cápsulas comuns não reduz eventos cardiovasculares; não substitui a estatina.', 'DISLIP2025')]),

    # ---------------- Diabetes
    'metformina': M('Metformina', r'metformina', ['biguanida'], regras=[
        R({'tfg<': 30}, 'sp9', True, '{med} com TFG {tfg} mL/min/1,73 m²: contraindicada (risco de acidose lática). Suspender.', 'SBD2026'),
        R({'tfg<': 45, 'tfg>=': 30, 'dose>': 1000}, 'sp5', True, '{med} {dose} mg/dia com TFG {tfg}: a dose máxima é 1.000 mg/dia nessa faixa.', 'SBD2026'),
        R({'tfg<': 45, 'tfg>=': 30, 'dose<': 1001}, 'mo1', False, '{med} com TFG {tfg}: dose adequada, mas reavaliar a função renal a cada 3 a 6 meses.', 'KDIGO'),
        R({'tfg?': False, 'any': [{'fato': 'drc_relato'}, {'idade>=': 80}]}, 'mo1', True, '{med} sem creatinina para estimar a TFG, em quem tem relato de problema renal ou 80 anos ou mais: solicitar antes de decidir a dose.', 'SBD2026'),
        R({'sem_lab': 'b12', 'ativo': True}, 'mo1', False, 'Uso prolongado de {med}: dosar vitamina B12 periodicamente (deficiência e neuropatia).', 'SBD2025'),
        R({'cond': ['ic'], 'sint': 'dispneia'}, 'mo2', False, '{med} na IC descompensada: risco de hipóxia e acidose; reavaliar com o médico.', 'SBD2025'),
        R({'fato': 'tritura', 'xr': True}, 'ad3', True, '{med} XR não pode ser triturada.', 'BULA'),
        R({'dose>': 2550}, 'sp5', True, '{med} {dose} mg/dia acima da dose máxima (2.550 mg/dia).', 'BULA'),
        ram('diarreia', 'A diarreia pode ser efeito da {med}; tomar junto com as refeições, aumentar a dose aos poucos ou usar a forma XR.'),
        ram('desidratacao', 'Na desidratação, a {med} deve ser suspensa temporariamente (risco de acidose lática e lesão renal).', True),
    ] + alcool('risco de acidose lática e de hipoglicemia')),
    'glibenclamida': M('Glibenclamida', r'glibenclamida', ['sulfonilureia'], regras=SULF_COMUNS + [
        beers('sulfonilureia de longa ação, com hipoglicemia prolongada; preferir gliclazida ou outra classe', True),
        R({'tfg<': 60}, 'sp9', True, '{med} com TFG {tfg}: metabólitos ativos se acumulam e causam hipoglicemia grave. Evitar.', 'SBD2026'),
        R({'fato': 'drc_relato'}, 'sp16', True, '{med} com relato de problema renal: risco de hipoglicemia grave. Investigar a função renal.', 'SBD2026'),
        R({'cond': ['dac', 'ic']}, 'sp15', False, 'Em quem tem doença cardiovascular, iSGLT2 ou agonista de GLP-1 são preferidos à {med}.', 'SBD2025')]),
    'glimepirida': M('Glimepirida', r'glimepirida', ['sulfonilureia'], regras=SULF_COMUNS + [
        beers('sulfonilureia de longa ação, com risco de hipoglicemia prolongada', True),
        R({'tfg<': 30}, 'sp9', True, '{med} com TFG {tfg}: evitar (hipoglicemia).', 'SBD2026'),
        R({'dose>': 8}, 'sp5', True, '{med} acima de 8 mg/dia.', 'BULA')]),
    'gliclazida': M('Gliclazida', r'gliclazida', ['sulfonilureia'], regras=SULF_COMUNS + [
        R({'tfg<': 30}, 'sp16', False, '{med} com TFG {tfg}: usar com cautela e dose baixa.', 'SBD2026')]),
    'acarbose': M('Acarbose', r'acarbose', ['acarbose'], regras=[
        ram('flatulencia', 'Gases e distensão são efeito esperado da {med}; começar com dose baixa e aumentar aos poucos.'),
        R({'tfg<': 25}, 'sp9', False, '{med} com TFG {tfg}: não recomendada.', 'BULA')]),
    'vildagliptina': M('Vildagliptina', r'vildagliptina', ['idpp4'], regras=[
        R({'tfg<': 50, 'dose>': 50}, 'sp5', True, '{med} {dose} mg/dia com TFG {tfg}: a dose máxima é 50 mg/dia.', 'BULA'),
        R({'sem_lab': 'tgo', 'ativo': True}, 'mo1', False, '{med}: acompanhar enzimas hepáticas.', 'BULA'),
        gest('inibidores de DPP-4 não são recomendados na gestação.')]),
    'saxagliptina': M('Saxagliptina', r'saxagliptina', ['idpp4'], regras=[
        R({'tfg<': 45, 'dose>': 2.5}, 'sp5', True, '{med} {dose} mg/dia com TFG {tfg}: a dose máxima é 2,5 mg/dia.', 'BULA'),
        R({'cond': ['ic']}, 'sp9', True, '{med} aumentou internação por insuficiência cardíaca (SAVOR-TIMI 53). Evitar na IC.', 'SBD2025'),
        gest('inibidores de DPP-4 não são recomendados na gestação.')]),
    'sitagliptina': M('Sitagliptina', r'sitagliptina', ['idpp4'], regras=[
        R({'tfg<': 45, 'tfg>=': 30, 'dose>': 50}, 'sp5', True, '{med} {dose} mg/dia com TFG {tfg}: máximo de 50 mg/dia.', 'BULA'),
        R({'tfg<': 30, 'dose>': 25}, 'sp5', True, '{med} {dose} mg/dia com TFG {tfg}: máximo de 25 mg/dia.', 'BULA')]),
    'dapagliflozina': M('Dapagliflozina', r'dapagliflozina', ['isglt2'], regras=ISGLT2),
    'empagliflozina': M('Empagliflozina', r'empagliflozina', ['isglt2'], regras=ISGLT2),
    'pioglitazona': M('Pioglitazona', r'pioglitazona', ['tzd'], regras=[
        R({'cond': ['ic']}, 'sp9', True, '{med} retém líquido e é contraindicada na insuficiência cardíaca.', 'SBD2025'),
        R({'cond': ['osteoporose']}, 'sp16', True, '{med} aumenta o risco de fratura; há osteoporose.', 'SBD2025'),
        gest('não recomendada na gestação.'),
        ram('edema', 'Inchaço e ganho de peso são efeitos da {med} (retenção hídrica).')]),
    'insulina_nph': M('Insulina NPH', r'insulina\s+(?:humana\s+)?nph', ['insulina'], regras=[
        ram('hipoglicemia', 'Os sintomas sugerem hipoglicemia pela insulina.', True),
        R({'any': [{'fato': 'visao'}, {'fato': 'motora'}]}, 'ad2', True, 'Limitação visual ou motora dificulta a aplicação de insulina: avaliar caneta, apoio do cuidador ou do serviço.', 'SBD2025'),
        R({'sem_fato': 'automonitora'}, 'mo3', False, 'Quem usa insulina precisa fazer automonitoramento da glicemia capilar.', 'SBD2025')] + alcool('risco de hipoglicemia, inclusive tardia')),
    'insulina_regular': M('Insulina regular', r'insulina\s+(?:humana\s+)?regular', ['insulina'], regras=[
        ram('hipoglicemia', 'Os sintomas sugerem hipoglicemia pela insulina.', True)] + alcool('risco de hipoglicemia, inclusive tardia')),
    'insulina_detemir': M('Insulina detemir', r'detemir|glargina|degludeca', ['insulina'], regras=[
        ram('hipoglicemia', 'Os sintomas sugerem hipoglicemia pela insulina.', True),
        R({'any': [{'fato': 'visao'}, {'fato': 'motora'}]}, 'ad2', True, 'Limitação visual ou motora dificulta a aplicação de insulina.', 'SBD2025')] + alcool('risco de hipoglicemia, inclusive tardia')),

    # ---------------- Respiratório
    'salbutamol': M('Salbutamol', r'salbutamol', ['saba'], regras=[
        R({'fato': 'tecnica_inalatoria_ruim'}, 'ad2', True, 'Técnica inalatória inadequada com {med}.', 'GINA')]),
    'formoterol': M('Formoterol', r'formoterol', ['laba'], regras=[
        R({'cond': ['asma'], 'sem_classe': 'ics', 'sem_fato': 'associacao_ics'}, 'sp9', True, '{med} (LABA) sem corticoide inalatório na asma: aumenta o risco de crise grave e morte.', 'GINA')]),
    'budesonida_formoterol': M('Budesonida + formoterol', r'budesonida\s*\+\s*formoterol', ['ics', 'laba'], regras=[]),
    'beclometasona': M('Beclometasona', r'beclometasona', ['ics'], regras=[
        R({'sem_fato': 'enxagua_boca'}, 'ad14', False, 'Orientar enxaguar a boca após o corticoide inalatório ({med}) para evitar candidíase oral.', 'GINA'),
        ram('rouquidao', 'Rouquidão ou sapinho podem ser efeito local do corticoide inalatório.')]),
    'budesonida': M('Budesonida', r'budesonida(?!\s*\+)', ['ics'], regras=[]),
    'tiotropio': M('Tiotrópio', r'tiotr[óo]pio', ['lama'], acb=1, regras=[
        R({'fato': 'glaucoma_fechado'}, 'sp16', False, '{med} pode piorar glaucoma de ângulo fechado.', 'BULA')]),
    'prednisona': M('Prednisona', r'prednisona', ['corticoide'], regras=[
        R({'cond': ['dm2', 'dm1'], 'ativo': True}, 'mo3', True, '{med} eleva a glicemia: intensificar o automonitoramento no diabetes.', 'SBD2025'),
        R({'dose>': 7.5, 'sn': False, 'sem_classe': ['bisfosfonato', 'calcio']}, 'sp3', False, '{med} acima de 7,5 mg/dia por mais de 3 meses: prevenir osteoporose (cálcio, vitamina D e avaliar bisfosfonato).', 'OSTEO')]),
    'loratadina': M('Loratadina', r'loratadina', ['antihist2'], regras=[]),
    'dexclorfeniramina': M('Dexclorfeniramina', r'dexclorfeniramina|clorfeniramina|prometazina|hidroxizina|difenidramina', ['antihist1'], acb=3, regras=[
        beers('anti-histamínico de primeira geração, fortemente anticolinérgico (confusão, constipação, retenção urinária, quedas)', True),
        R({'fato': 'glaucoma_fechado'}, 'sp9', True, '{med} pode precipitar crise de glaucoma de ângulo fechado.', 'BULA'),
        R({'cond': ['hpb']}, 'sp16', True, '{med} pode causar retenção urinária na hiperplasia prostática.', 'BEERS')] + alcool('soma sedação')),

    # ---------------- Saúde mental e neurologia
    'fluoxetina': M('Fluoxetina', r'fluoxetina', ['isrs'], regras=[
        ram('insonia', 'A {med} pode causar insônia; tomar pela manhã.'),
        R({'lab<': ['na', 135], 'idade>=': 65}, 're3', True, 'Hiponatremia em pessoa idosa com {med} (secreção inapropriada de ADH).', 'BEERS')]),
    'sertralina': M('Sertralina', r'sertralina', ['isrs'], regras=[
        R({'lab<': ['na', 135], 'idade>=': 65}, 're3', True, 'Hiponatremia em pessoa idosa com {med}.', 'BEERS')]),
    'citalopram': M('Citalopram', r'citalopram', ['isrs'], regras=[
        R({'idade>=': 60, 'dose>': 20}, 'sp5', True, '{med} acima de 20 mg/dia a partir de 60 anos: risco de prolongamento do QT.', 'BULA'),
        R({'lab<': ['na', 135], 'idade>=': 65}, 're3', True, 'Hiponatremia em pessoa idosa com {med}.', 'BEERS')]),
    'paroxetina': M('Paroxetina', r'paroxetina', ['isrs'], acb=3, regras=[
        beers('é o ISRS mais anticolinérgico; preferir sertralina ou escitalopram', True),
        gest('associada a malformações cardíacas no 1º trimestre.', True),
        R({'fato': 'esquece'}, 'ad8', False, 'Falhas de dose de {med} causam síndrome de descontinuação (tontura, irritabilidade).', 'BULA')]),
    'amitriptilina': M('Amitriptilina', r'amitriptilina', ['tca'], acb=3, regras=[
        beers('tricíclico fortemente anticolinérgico e sedativo (confusão, constipação, hipotensão ortostática e quedas)', True),
        R({'cond': ['dac', 'ic', 'fa']}, 'sp16', True, '{med} é cardiotóxica (arritmias) em quem tem doença cardíaca.', 'STOPP'),
        R({'cond': ['hpb']}, 'sp16', True, '{med} causa retenção urinária na hiperplasia prostática.', 'STOPP'),
        R({'fato': 'glaucoma_fechado'}, 'sp9', True, '{med} pode precipitar crise de glaucoma de ângulo fechado.', 'BULA'),
        ram('boca_seca', 'Boca e olhos secos são efeitos anticolinérgicos da {med}.'),
        ram('constipacao', 'A constipação pode ser efeito anticolinérgico da {med}.'),
        ram('tontura', 'Tontura ao levantar pode ser hipotensão ortostática pela {med}.')] + alcool('soma sedação e risco de quedas')),
    'bupropiona': M('Bupropiona', r'bupropiona', ['ndri'], regras=[
        R({'fato': 'convulsao'}, 'sp9', True, '{med} reduz o limiar convulsivo e é contraindicada com história de convulsão.', 'BULA'),
        R({'cond': ['epilepsia']}, 'sp9', True, '{med} é contraindicada na epilepsia.', 'BULA'),
        ram('insonia', 'A {med} causa insônia; a segunda dose não deve ser tomada à noite.', True)] + alcool('reduz o limiar convulsivo')),
    'clonazepam': M('Clonazepam', r'clonazepam', ['bdz'], regras=BDZ_COMUNS),
    'diazepam': M('Diazepam', r'diazepam', ['bdz'], regras=BDZ_COMUNS + [
        beers('benzodiazepínico de meia-vida longa, que se acumula na pessoa idosa', True)]),
    'zolpidem': M('Zolpidem', r'zolpidem', ['z'], regras=[
        beers('hipnótico "Z": quedas, fraturas, sonambulismo e acidentes', True)] + alcool('soma sedação e comportamentos complexos do sono')),
    'litio': M('Carbonato de lítio', r'l[íi]tio', ['litio'], regras=[
        R({'sem_lab': 'litemia', 'ativo': True}, 'mo1', True, '{med} exige litemia, creatinina e TSH periódicos.', 'LITIO'),
        R({'lab>': ['litemia', 1.2]}, 're3', True, 'Litemia de {litemia} mEq/L acima da faixa de manutenção: risco de intoxicação.', 'LITIO'),
        R({'tfg<': 60}, 'mo1', True, '{med} com TFG {tfg}: risco de acúmulo e de piora renal; monitorar de perto.', 'LITIO'),
        gest('associado a malformação cardíaca (anomalia de Ebstein); planejamento com o psiquiatra.', False),
        ram('tremor', 'Tremor pode indicar nível alto de {med}.', True),
        ram('diarreia', 'Diarreia e vômitos com {med} aumentam o risco de intoxicação: dosar a litemia.', True)]),
    'acido_valproico': M('Ácido valproico', r'valpro', ['anticonv'], regras=[
        R({'fertil': True}, 'sp9', True, '{med} em mulher em idade fértil: alto risco de malformações e de prejuízo ao neurodesenvolvimento. Só com programa de prevenção da gravidez, contracepção eficaz e revisão com o neurologista.', 'ANVISA_VPA'),
        gest('teratogênico (defeitos do tubo neural, autismo). Encaminhar com urgência ao especialista; não suspender por conta própria.'),
        R({'sem_lab': 'tgo', 'ativo': True}, 'mo1', False, '{med}: acompanhar enzimas hepáticas e plaquetas.', 'BULA')]),
    'carbamazepina': M('Carbamazepina', r'carbamazepina', ['anticonv_indutor'], regras=[
        R({'lab<': ['na', 135]}, 're3', True, 'Sódio baixo ({na} mEq/L) com {med}.', 'BULA'),
        gest('teratogênica (defeitos do tubo neural); planejar com o neurologista e suplementar ácido fólico.', True),
        fertil('é teratogênica e reduz o efeito dos contraceptivos hormonais.', True),
        R({'idade>=': 65}, 'mo1', False, '{med} em pessoa idosa: dosar sódio periodicamente.', 'BEERS')]),
    'fenitoina': M('Fenitoína', r'fenito[íi]na', ['anticonv_indutor'], regras=[
        gest('teratogênica (síndrome da hidantoína fetal).', True),
        fertil('é teratogênica e reduz o efeito dos contraceptivos hormonais.', True)]),
    'haloperidol': M('Haloperidol', r'haloperidol', ['antipsic'], acb=1, regras=[
        R({'cond': ['demencia']}, 'sp9', True, 'Antipsicótico na demência: aumenta AVC e mortalidade; só para sintomas graves e pelo menor tempo.', 'BEERS'),
        R({'cond': ['parkinson']}, 'sp9', True, '{med} piora o Parkinson.', 'BEERS')]),
    'risperidona': M('Risperidona', r'risperidona', ['antipsic'], acb=1, regras=[
        R({'cond': ['demencia']}, 'sp9', True, 'Antipsicótico na demência: aumenta AVC e mortalidade.', 'BEERS')]),
    'donepezila': M('Donepezila', r'donepezila', ['iache'], regras=[
        R({'lab<': ['fc', 55]}, 're3', True, 'Bradicardia ({fc} bpm) com {med}.', 'BEERS'),
        ram('incontinencia', 'Incontinência urinária pode ser efeito colinérgico da {med}. Tratá-la com anticolinérgico gera cascata de prescrição.', True),
        ram('nausea', 'Náusea e perda de apetite são efeitos comuns da {med}.')]),
    'oxibutinina': M('Oxibutinina', r'oxibutinina', ['antimuscarinico'], acb=3, regras=[
        beers('fortemente anticolinérgica (confusão, piora cognitiva, constipação)', True),
        R({'cond': ['demencia']}, 'sp9', True, '{med} piora a cognição na demência.', 'BEERS')]),

    # ---------------- Endócrino, osso, gota
    'levotiroxina': M('Levotiroxina', r'levotiroxina', ['levotiroxina'], regras=[
        R({'lab>': ['tsh', 4.5]}, 're2', True, 'TSH de {tsh} mUI/L acima do normal em uso de {med}: verificar adesão e a forma de tomar antes de aumentar a dose.', 'TIREOIDE'),
        R({'lab<': ['tsh', 0.4]}, 'sp5', True, 'TSH de {tsh} mUI/L suprimido em uso de {med}: dose excessiva (risco de FA e osteoporose).', 'TIREOIDE'),
        R({'sem_lab': 'tsh', 'ativo': True}, 'mo1', False, 'Uso de {med} sem TSH recente.', 'TIREOIDE'),
        R({'fato': 'levo_com_cafe'}, 'ad4', True, '{med} tomada com café ou alimento: tomar em jejum, 30 a 60 minutos antes do café da manhã.', 'TIREOIDE'),
        gest('na gestação a necessidade de dose aumenta cerca de 30%: avisar o médico e dosar TSH.', False)]),
    'alendronato': M('Alendronato de sódio', r'alendronato', ['bisfosfonato'], regras=[
        R({'tfg<': 35}, 'sp9', True, '{med} com TFG {tfg}: não recomendado.', 'OSTEO'),
        R({'fato': 'alendronato_errado'}, 'ad4', True, '{med} precisa ser tomado em jejum, com um copo cheio de água, e a pessoa deve ficar em pé por 30 minutos.', 'OSTEO'),
        ram('dispepsia', 'Azia ou dor ao engolir podem ser esofagite pelo {med}.', True),
        R({'fato': 'acamado'}, 'sp9', True, '{med} em pessoa acamada: não consegue ficar 30 minutos em pé (risco de esofagite).', 'OSTEO'),
        gest('não usar na gestação.', False)]),
    'calcio_vitd': M('Carbonato de cálcio + colecalciferol', r'carbonato de c[áa]lcio', ['calcio'], regras=[
        ram('constipacao', 'O cálcio pode causar constipação.')]),
    'vitamina_d': M('Vitamina D', r'vitamina d|colecalciferol(?!.*c[áa]lcio)', ['vitd'], regras=[]),
    'alopurinol': M('Alopurinol', r'alopurinol', ['hipouricemiante'], regras=[
        R({'tfg<': 30, 'dose>': 200}, 'sp5', False, '{med} {dose} mg/dia com TFG {tfg}: começar com dose baixa e ajustar devagar (risco de hipersensibilidade).', 'GOTA'),
        R({'lab>': ['acido_urico', 6]}, 're2', False, 'Ácido úrico de {acido_urico} mg/dL acima da meta (abaixo de 6) com {med}: dose pode ser aumentada gradualmente se a função renal permitir.', 'GOTA'),
        ram('rash', 'Manchas na pele com {med}: suspender e procurar atendimento (risco de reação grave).', True, 're4')]),
    'colchicina': M('Colchicina', r'colchicina', ['colchicina'], regras=[
        R({'tfg<': 30, 'dose>': 0.5}, 'sp5', True, '{med} com TFG {tfg}: reduzir a dose (toxicidade neuromuscular).', 'GOTA'),
        R({'dose>': 1.5}, 'sp5', True, '{med} acima de 1,5 mg/dia em uso contínuo.', 'GOTA'),
        ram('diarreia', 'A diarreia é o primeiro sinal de toxicidade da {med}.', True)]),
    'sulfato_ferroso': M('Sulfato ferroso', r'sulfato ferroso', ['ferro'], regras=[
        R({'fato': 'ferro_com_leite'}, 'ad4', True, '{med} com leite ou com as refeições perde absorção: tomar 1 hora antes, com suco de fruta cítrica.', 'BULA'),
        ram('constipacao', 'Constipação e fezes escuras são efeitos do {med}.')]),
    'acido_folico': M('Ácido fólico', r'[áa]cido f[óo]lico', ['folato'], regras=[]),
    'contraceptivo_oral': M('Contraceptivo oral combinado', r'etinilestradiol|levonorgestrel|anticoncepcional', ['contraceptivo'], regras=[
        R({'fumante': True, 'idade>=': 35}, 'sp9', True, '{med} em fumante com 35 anos ou mais: risco alto de trombose e infarto (critério 4 da OMS).', 'OMS_CME'),
        R({'fato': 'enxaqueca_aura'}, 'sp9', True, '{med} com enxaqueca com aura: risco de AVC.', 'OMS_CME'),
        R({'lab>': ['pas', 159]}, 'sp9', True, '{med} com PA de {pas} mmHg ou mais: contraindicado.', 'OMS_CME')]),

    # ---------------- Gastro
    'omeprazol': M('Omeprazol', r'omeprazol(?!.*esom)', ['ibp'], regras=[
        R({'fato': 'ibp_sem_indicacao'}, 'sp11', False, '{med} por mais de 8 semanas sem indicação definida: risco de deficiência de B12, magnésio, fraturas e infecção.', 'BEERS'),
        R({'droga': 'clopidogrel'}, 'sp13', False, '{med} reduz a ativação do clopidogrel; preferir pantoprazol.', 'INTERACAO')]),
    'esomeprazol': M('Esomeprazol', r'esomeprazol', ['ibp'], regras=[
        beers('inibidor de bomba de prótons por mais de 8 semanas sem indicação clara', False, cod='sp16'),
        R({'droga': 'clopidogrel'}, 'sp13', False, '{med} reduz a ativação do clopidogrel; preferir pantoprazol.', 'INTERACAO')]),
    'pantoprazol': M('Pantoprazol', r'pantoprazol', ['ibp'], regras=[]),
    'metoclopramida': M('Metoclopramida', r'metoclopramida', ['antidopa'], acb=1, regras=[
        beers('sintomas extrapiramidais e discinesia tardia', True),
        R({'cond': ['parkinson']}, 'sp9', True, '{med} piora o Parkinson.', 'BEERS')]),

    # ---------------- Analgésicos e anti-inflamatórios
    'ibuprofeno': M('Ibuprofeno', r'ibuprofeno', ['aine'], regras=AINE_COMUNS),
    'nimesulida': M('Nimesulida', r'nimesulida', ['aine'], regras=AINE_COMUNS + [
        R({'ativo': True}, 'sp16', False, '{med} tem risco de hepatotoxicidade e não deve passar de 15 dias.', 'BULA')]),
    'diclofenaco': M('Diclofenaco', r'diclofenaco', ['aine'], regras=AINE_COMUNS + [
        R({'cond': ['dac', 'avc', 'ic']}, 'sp9', True, '{med} é contraindicado em doença cardiovascular estabelecida.', 'BULA')]),
    'dipirona': M('Dipirona', r'dipirona|metamizol', ['analgesico'], regras=[
        R({'alergia': 'dipirona'}, 'sp9', True, 'Alergia a dipirona e uso de {med}.'),
        R({'alergia': 'aine'}, 'sp16', False, 'Alergia a anti-inflamatórios: avaliar reatividade cruzada com a {med}.')]),
    'paracetamol': M('Paracetamol', r'paracetamol|acetaminofen', ['analgesico'], regras=[
        R({'dose>': 4000}, 'sp5', True, '{med} acima de 4 g/dia: hepatotoxicidade.', 'BULA'),
        R({'alcool': 'pesado', 'dose>': 2000}, 'sp14', True, '{med} acima de 2 g/dia em quem bebe muito: risco de lesão hepática.', 'BULA'),
        R({'alergia': 'paracetamol'}, 'sp9', True, 'Alergia relatada ao {med}.')]),
    'tramadol': M('Tramadol', r'tramadol', ['tramadol'], regras=[
        R({'fato': 'convulsao'}, 'sp9', True, '{med} reduz o limiar convulsivo.', 'BULA'),
        beers('risco de hiponatremia, quedas e síndrome serotoninérgica', False, cod='sp16'),
        ram('constipacao', 'A constipação é efeito esperado do opioide ({med}): prescrever laxante junto.')]),
    'codeina': M('Codeína', r'code[íi]na', ['opioide'], regras=[
        ram('constipacao', 'A constipação é efeito esperado do opioide ({med}).')]),

    # ---------------- Anti-infecciosos
    'tdf_3tc_dtg': M('Tenofovir + lamivudina + dolutegravir', r'tenofovir|\btdf\b', ['tarv'], regras=[
        R({'tfg<': 50}, 'sp9', True, 'Tenofovir (TDF) com TFG {tfg}: nefrotóxico; o esquema precisa ser revisto pelo infectologista.', 'HIV'),
        R({'sem_lab': 'creat', 'ativo': True}, 'mo1', False, 'Tenofovir exige creatinina e exame de urina periódicos.', 'HIV'),
        R({'classe': ['calcio', 'ferro']}, 'ad4', True, 'Dolutegravir deve ser tomado 2 horas antes ou 6 horas depois de cálcio, ferro ou antiácidos.', 'HIV'),
        R({'classe': 'rifamicina'}, 'sp13', True, 'Rifampicina reduz o dolutegravir: a dose de dolutegravir precisa ser dobrada (50 mg 2 vezes ao dia).', 'HIV'),
        R({'droga': 'metformina'}, 'mo1', False, 'Dolutegravir aumenta a metformina: limitar a 1.000 mg/dia e monitorar.', 'HIV')]),
    'rhze': M('RHZE (esquema básico da tuberculose)', r'\brhze\b|rifampicina', ['rifamicina', 'tuberculostatico'], regras=[
        R({'peso>=': 50, 'dose<': 4}, 'sp4', True, 'RHZE: com {peso} kg, a dose é de 4 comprimidos por dia (50 kg ou mais). A subdose favorece falha e resistência.', 'TB'),
        R({'peso<': 50, 'peso>=': 36, 'dose>': 3}, 'sp5', True, 'RHZE: com {peso} kg, a dose é de 3 comprimidos por dia (36 a 50 kg).', 'TB'),
        R({'peso<': 36, 'peso>=': 20, 'dose>': 2}, 'sp5', True, 'RHZE: com {peso} kg, a dose é de 2 comprimidos por dia (20 a 35 kg).', 'TB'),
        R({'alcool': 'qualquer'}, 'sp14', True, 'Álcool durante o tratamento da tuberculose aumenta a hepatotoxicidade e o abandono.', 'TB'),
        R({'sem_lab': 'tgo', 'ativo': True, 'any': [{'idade>=': 60}, {'alcool': 'qualquer'}, {'cond': ['hiv']}]}, 'mo1', True, 'RHZE em pessoa com risco de hepatotoxicidade: monitorar enzimas hepáticas.', 'TB'),
        R({'sem_droga': 'piridoxina', 'any': [{'alcool': 'pesado'}, {'cond': ['dm2', 'hiv']}, {'gestante': True}]}, 'sp3', False, 'Isoniazida em quem tem risco de neuropatia: associar piridoxina.', 'TB'),
        ram('urina_laranja', 'Urina, suor e lágrimas alaranjados são esperados com rifampicina: orientar, não é motivo para parar.'),
        ram('nausea', 'Náusea com RHZE: tomar após uma refeição leve; se houver icterícia, procurar o serviço.')]),
    'ciprofloxacino': M('Ciprofloxacino', r'ciprofloxacin', ['quinolona'], regras=[
        R({'idade>=': 60, 'classe': 'corticoide'}, 'sp16', True, '{med} com corticoide em pessoa idosa: risco de ruptura de tendão.', 'BEERS'),
        R({'classe': ['calcio', 'ferro']}, 'ad4', True, '{med} perde absorção com cálcio ou ferro: separar as tomadas.', 'BULA')]),
    'claritromicina': M('Claritromicina', r'claritromicina', ['macrolideo'], regras=[
        R({'droga': ['sinvastatina', 'atorvastatina']}, 'sp13', True, '{med} inibe o CYP3A4 e eleva a estatina: risco de rabdomiólise. Suspender a estatina durante o antibiótico.', 'INTERACAO'),
        R({'alergia': 'macrolideo'}, 'sp9', True, 'Alergia a macrolídeo e uso de {med}.')]),
    'amoxicilina': M('Amoxicilina', r'amoxicilina', ['betalactamico'], regras=[
        R({'alergia': 'betalactamico'}, 'sp9', True, 'Alergia a penicilina ou betalactâmico e uso de {med}.')]),
    'smx_tmp': M('Sulfametoxazol + trimetoprima', r'sulfametoxazol', ['sulfa', 'k_supl'], regras=[
        R({'alergia': 'sulfa'}, 'sp9', True, 'Alergia a sulfa e uso de {med}.'),
        R({'tfg<': 30}, 'sp5', True, '{med} com TFG {tfg}: reduzir a dose pela metade.', 'BULA')]),
    'fluconazol': M('Fluconazol', r'fluconazol', ['azolico'], regras=[]),

    # ---------------- Urológico, outros
    'finasterida': M('Finasterida', r'finasterida', ['5ari'], regras=[]),
    'sildenafila': M('Sildenafila', r'sildenafil|tadalafil', ['ipde5'], regras=[]),
    'cloreto_potassio': M('Cloreto de potássio', r'cloreto de pot[áa]ssio|\bkcl\b', ['k_supl'], regras=[]),
    'piridoxina': M('Piridoxina', r'piridoxina', ['vitamina'], regras=[]),
    'ginkgo': M('Ginkgo biloba', r'ginkgo', ['fitoterapico'], regras=[]),
    'erva_sao_joao': M('Erva-de-são-joão (hipérico)', r'erva-de-s[ãa]o-jo[ãa]o|hip[ée]rico', ['fitoterapico', 'serot'], regras=[]),
}

# Interações entre medicamentos ------------------------------------------------------
# a e b: chave de medicamento ou classe. 'tambem': condição extra (mesma linguagem).
def I(a, b, c, e, t, r='INTERACAO', **kw):
    d = {'a': a, 'b': b, 'c': c, 'e': e, 't': t, 'r': r}
    d.update(kw)
    return d

INTERACOES = [
    I('sraa', 'aine', 'sp13', False, '{a} com {b}: o anti-inflamatório reduz o efeito anti-hipertensivo e aumenta o risco de lesão renal.'),
    I('sraa', 'aine', 'sp13', True, '"Tripla ameaça": {a} + diurético + {b} aumentam muito o risco de lesão renal aguda.', tambem={'classe': 'diuretico'}),
    I('ieca', 'bra', 'sp12', True, 'IECA ({a}) com BRA ({b}): duplo bloqueio do SRAA, sem benefício e com risco de hiperpotassemia e lesão renal.', 'KDIGO'),
    I('sraa', 'poupador_k', 'sp13', False, '{a} com {b}: risco de hiperpotassemia. Monitorar potássio e creatinina.', 'IC'),
    I('sraa', 'poupador_k', 'sp13', True, '{a} com {b} e potássio já alto ou TFG abaixo de 45: risco elevado de hiperpotassemia.', 'IC', tambem={'any': [{'lab>': ['k', 5.0]}, {'tfg<': 45}]}),
    I('sraa', 'k_supl', 'sp13', True, '{a} com {b}: risco de hiperpotassemia.', 'KDIGO'),
    I('anticoag', 'aine', 'sp13', True, '{a} com {b}: risco alto de sangramento.'),
    I('anticoag', 'aas', 'sp13', True, '{a} com {b}: risco alto de sangramento; só com indicação formal do cardiologista.'),
    I('antiplaq', 'aine', 'sp13', True, '{a} com {b}: risco de sangramento digestivo.'),
    I('aas', 'ibuprofeno', 'sp13', True, '{b} ocupa a COX-1 e bloqueia o efeito antiplaquetário do {a} em quem precisa dele para prevenção cardiovascular.'),
    I('aas', 'aine', 'sp13', False, '{a} com {b}: risco de sangramento digestivo.'),
    I('isrs', 'aine', 'sp13', False, '{a} com {b}: risco de sangramento digestivo; considerar gastroproteção.'),
    I('isrs', 'anticoag', 'sp13', False, '{a} com {b}: risco aumentado de sangramento.'),
    I('varfarina', 'amiodarona', 'sp13', True, 'Amiodarona inibe o metabolismo da varfarina e eleva o RNI: a dose de varfarina costuma precisar de redução.'),
    I('varfarina', 'azolico', 'sp13', True, '{b} eleva o RNI com varfarina.'),
    I('varfarina', 'sulfa', 'sp13', True, '{b} eleva muito o RNI com varfarina.'),
    I('varfarina', 'macrolideo', 'sp13', False, '{b} pode elevar o RNI com varfarina: controlar o RNI.'),
    I('varfarina', 'quinolona', 'sp13', False, '{b} pode elevar o RNI com varfarina: controlar o RNI.'),
    I('varfarina', 'indutor', 'sp13', True, '{b} induz o metabolismo e reduz o RNI com varfarina.'),
    I('varfarina', 'ginkgo', 'sp13', True, 'Ginkgo com varfarina: risco de sangramento.'),
    I('varfarina', 'erva_sao_joao', 'sp13', True, 'Erva-de-são-joão reduz o efeito da varfarina.'),
    I('sinvastatina', 'amiodarona', 'sp13', True, 'Amiodarona eleva a sinvastatina: não passar de 20 mg/dia.', tambem={'dose_a>': 20}),
    I('estatina', 'genfibrozila', 'sp13', True, '{a} com genfibrozila: risco alto de miopatia e rabdomiólise; se precisar de fibrato, usar fenofibrato.'),
    I('clopidogrel', 'omeprazol', 'sp13', False, 'Omeprazol reduz a ativação do clopidogrel; preferir pantoprazol.'),
    I('clopidogrel', 'esomeprazol', 'sp13', False, 'Esomeprazol reduz a ativação do clopidogrel; preferir pantoprazol.'),
    I('sedativo', 'opioide', 'sp13', True, '{a} com opioide ({b}): risco de depressão respiratória e morte.'),
    I('isrs', 'tramadol', 'sp13', True, '{a} com tramadol: risco de síndrome serotoninérgica e de convulsão.'),
    I('isrs', 'tca', 'sp13', False, '{a} com {b}: risco de síndrome serotoninérgica; a fluoxetina e a paroxetina também elevam o tricíclico.'),
    I('isrs', 'erva_sao_joao', 'sp13', True, 'Erva-de-são-joão com {a}: risco de síndrome serotoninérgica.'),
    I('litio', 'tiazidico', 'sp13', True, 'Tiazídico com lítio: eleva a litemia em até 40%.', 'LITIO'),
    I('litio', 'sraa', 'sp13', True, '{b} com lítio: eleva a litemia.', 'LITIO'),
    I('litio', 'aine', 'sp13', True, '{b} com lítio: eleva a litemia.', 'LITIO'),
    I('digoxina', 'amiodarona', 'sp13', True, 'Amiodarona eleva a digoxina: reduzir a dose de digoxina pela metade.'),
    I('digoxina', 'k_down', 'sp13', False, '{b} pode baixar o potássio e aumentar a toxicidade da digoxina.'),
    I('bb', 'bcc_ndhp', 'sp13', True, 'Betabloqueador com verapamil ou diltiazem: bradicardia e bloqueio.'),
    I('bb_ns', 'bcc_ndhp', 'sp13', True, 'Betabloqueador com verapamil ou diltiazem: bradicardia e bloqueio.'),
    I('bb', 'central', 'sp13', False, '{a} com {b}: bradicardia; a suspensão da clonidina com betabloqueador causa rebote hipertensivo grave.'),
    I('bb_ns', 'central', 'sp13', False, '{a} com {b}: bradicardia e rebote hipertensivo na suspensão.'),
    I('nitrato', 'ipde5', 'sp13', True, 'Nitrato com sildenafila ou tadalafila: hipotensão grave. Contraindicado.'),
    I('alfa_bloq', 'alfa_bloq', 'sp12', True, 'Dois alfabloqueadores ({a} e {b}): duplicidade com hipotensão ortostática.'),
    I('iache', 'antimuscarinico', 'sp13', True, '{a} com {b}: efeitos opostos. Em geral é cascata de prescrição (incontinência pela donepezila tratada com anticolinérgico).', 'BEERS'),
    I('anticonv_indutor', 'contraceptivo', 'sp13', True, '{a} reduz o efeito do contraceptivo hormonal: risco de gestação. Usar DIU ou outro método.'),
    I('rifamicina', 'contraceptivo', 'sp13', True, 'Rifampicina reduz o efeito do contraceptivo hormonal: usar método de barreira ou DIU.', 'TB'),
    I('rifamicina', 'estatina', 'sp13', False, 'Rifampicina reduz o efeito da estatina.', 'TB'),
    I('sulfonilureia', 'azolico', 'sp13', True, '{b} eleva a sulfonilureia: risco de hipoglicemia.'),
    I('sulfonilureia', 'sulfa', 'sp13', True, '{b} eleva a sulfonilureia: risco de hipoglicemia.'),
    I('sulfonilureia', 'sulfonilureia', 'sp12', True, 'Duas sulfonilureias ({a} e {b}): duplicidade.'),
    I('sulfonilureia', 'insulina', 'sp13', False, '{a} com insulina: risco somado de hipoglicemia; revisar a necessidade da sulfonilureia.', 'SBD2025'),
    I('levotiroxina', 'calcio', 'ad4', True, 'Cálcio reduz a absorção da levotiroxina: separar por 4 horas.', 'TIREOIDE'),
    I('levotiroxina', 'ferro', 'ad4', True, 'Ferro reduz a absorção da levotiroxina: separar por 4 horas.', 'TIREOIDE'),
    I('levotiroxina', 'ibp', 'sp13', False, '{b} reduz a absorção da levotiroxina; considerar ao interpretar o TSH.', 'TIREOIDE'),
    I('bisfosfonato', 'calcio', 'ad4', True, 'Cálcio no mesmo horário anula a absorção do alendronato: tomar o cálcio em outro momento do dia.', 'OSTEO'),
    I('ibp', 'ibp', 'sp12', True, 'Dois inibidores de bomba de prótons: duplicidade.'),
    I('estatina', 'estatina', 'sp12', True, 'Duas estatinas ({a} e {b}): duplicidade.'),
    I('isrs', 'isrs', 'sp12', True, 'Dois ISRS: duplicidade e risco serotoninérgico.'),
    I('tdf_3tc_dtg', 'aine', 'sp13', False, 'Tenofovir com {b}: risco somado de lesão renal.', 'HIV'),
]

# Regras por condição, metas e necessidades (avaliadas uma vez por caso) -------------
def C(q, c, e, alvo, t, r):
    return {'q': q, 'c': c, 'e': e, 'alvo': alvo, 't': t, 'r': r}

CONDICOES = [
    C({'fato': 'sal_light', 'classe': 'sraa'}, 'sp14', True, 'Sal light', 'O sal light é rico em cloreto de potássio: com IECA, BRA ou outro medicamento que retém potássio, há risco de hiperpotassemia. Trocar por redução de sal e temperos naturais.', 'INTERACAO'),
    C({'fato': 'sal_light', 'cond': ['drc'], 'sem_classe': 'sraa'}, 'sp14', True, 'Sal light', 'O sal light é rico em cloreto de potássio: evitar na doença renal crônica pelo risco de hiperpotassemia.', 'KDIGO'),
    C({'fato': 'deseja_gestar', 'sem_classe': 'folato'}, 'sp3', True, 'Planejamento da gravidez', 'Quer engravidar e não usa ácido fólico: começar antes da concepção para prevenir defeitos do tubo neural, com dose definida pelo médico (maior em quem usa anticonvulsivante).', 'FEBRASGO'),
    C({'cond': ['has'], 'pa_fora': True}, 're2', True, 'Hipertensão', 'PA {pas}/{pad} mmHg acima da meta ({meta_pa}).', 'HAS2025'),
    C({'cond': ['has'], 'lab<': ['pas', 100]}, 're3', True, 'Hipotensão', 'PA {pas}/{pad} mmHg: hipotensão; rever os anti-hipertensivos.', 'HAS2025'),
    C({'cond': ['has'], 'sem_lab': 'pas'}, 'mo2', False, 'Hipertensão', 'Hipertensão sem PA aferida recentemente.', 'HAS2025'),
    C({'cond': ['dm2', 'dm1'], 'hba1c_fora': True}, 're2', True, 'Diabetes', 'HbA1c de {hba1c}% acima da meta individual ({meta_hba1c}).', 'SBD2025'),
    C({'cond': ['dm2', 'dm1'], 'sem_lab': 'hba1c'}, 'mo1', False, 'Diabetes', 'Sem hemoglobina glicada recente para avaliar o controle.', 'SBD2025'),
    C({'cond': ['dm2'], 'supertrat': True}, 'sp5', True, 'Diabetes', 'HbA1c de {hba1c}% muito baixa para a meta desta pessoa, com medicamento que causa hipoglicemia: risco de supertratamento.', 'SBD2025'),
    C({'cond': ['dm2'], 'cardiorrenal': True, 'sem_classe': 'isglt2'}, 'sp2', True, 'Diabetes', 'Diabetes com doença cardiovascular, insuficiência cardíaca ou doença renal: iSGLT2 indicado independentemente da HbA1c (dapagliflozina no SUS).', 'SBD2025'),
    C({'any': [{'cond': ['dm2', 'dm1', 'has', 'drc']}], 'lab>': ['rac', 29], 'sem_classe': 'sraa'}, 'sp2', True, 'Albuminúria', 'Albuminúria (RAC {rac} mg/g) sem IECA ou BRA.', 'KDIGO'),
    C({'any': [{'tfg<': 60}, {'lab>': ['rac', 29]}], 'sem_cond': ['drc']}, 'sp1', False, 'Doença renal crônica', 'TFG {tfg} ou albuminúria sugerem doença renal crônica ainda não registrada: confirmar e acompanhar.', 'KDIGO'),
    C({'cond': ['dm2', 'dm1'], 'sem_lab': 'creat'}, 'mo1', False, 'Função renal', 'Diabetes sem creatinina (TFG) e albuminúria do último ano.', 'SBD2026'),
    C({'ldl_fora': True, 'sem_classe': 'estatina'}, 'sp1', True, 'Dislipidemia', 'LDL de {ldl} mg/dL acima da meta para risco {risco_cv} ({meta_ldl}) e sem estatina.', 'DISLIP2025'),
    C({'ldl_fora': True, 'classe': 'estatina'}, 're2', True, 'Dislipidemia', 'LDL de {ldl} mg/dL acima da meta para risco {risco_cv} ({meta_ldl}) apesar da estatina: verificar adesão e intensificar (estatina de alta intensidade, ezetimiba).', 'DISLIP2025'),
    C({'any': [{'cond': ['dac', 'avc']}, {'all': [{'cond': ['dm2']}, {'idade>=': 40}]}], 'sem_classe': 'estatina', 'sem_lab': 'ldl'}, 'sp2', True, 'Prevenção cardiovascular', 'Indicação de estatina pelo risco cardiovascular ({risco_cv}), mesmo sem LDL disponível.', 'DISLIP2025'),
    C({'cond': ['dac', 'avc', 'dap'], 'sem_classe': ['antiplaq', 'aas', 'anticoag']}, 'sp2', True, 'Doença aterosclerótica', 'Doença aterosclerótica sem antiagregante plaquetário.', 'DISLIP2025'),
    C({'cond': ['ic'], 'sem_classe': 'isglt2'}, 'sp2', False, 'Insuficiência cardíaca', 'IC sem iSGLT2 (um dos 4 pilares do tratamento da IC com fração reduzida).', 'IC'),
    C({'cond': ['ic'], 'sem_classe': ['bb', 'bb_ns']}, 'sp2', False, 'Insuficiência cardíaca', 'IC sem betabloqueador com evidência (carvedilol, bisoprolol ou succinato de metoprolol).', 'IC'),
    C({'cond': ['ic'], 'sem_classe': 'poupador_k', 'tfg>=': 30}, 'sp2', False, 'Insuficiência cardíaca', 'IC sem antagonista mineralocorticoide (espironolactona).', 'IC'),
    C({'cond': ['ic'], 'sem_classe': 'sraa'}, 'sp2', False, 'Insuficiência cardíaca', 'IC sem IECA, BRA ou sacubitril-valsartana.', 'IC'),
    C({'cond': ['ic'], 'lab<': ['fe', 41], 'sem_classe': 'isglt2'}, 'sp2', True, 'Insuficiência cardíaca', 'IC com fração de ejeção de {fe}% sem iSGLT2.', 'IC'),
    C({'cond': ['ic'], 'lab<': ['fe', 41], 'sem_classe': 'poupador_k', 'tfg>=': 30}, 'sp2', True, 'Insuficiência cardíaca', 'IC com fração de ejeção de {fe}% sem espironolactona.', 'IC'),
    C({'cond': ['fa'], 'sem_classe': 'anticoag'}, 'sp1', True, 'Fibrilação atrial', 'Fibrilação atrial sem anticoagulação (CHA₂DS₂-VA {chads}).', 'FA'),
    C({'cond': ['asma'], 'sem_classe': 'ics'}, 'sp2', True, 'Asma', 'Asma sem corticoide inalatório: todo asmático precisa de ICS (no SUS, budesonida + formoterol ou beclometasona).', 'GINA'),
    C({'cond': ['dpoc'], 'sem_classe': ['lama', 'laba']}, 'sp2', True, 'DPOC', 'DPOC sintomática sem broncodilatador de longa ação (LAMA ou LABA).', 'GOLD'),
    C({'cond': ['dpoc'], 'fumante': True}, 'sp1', True, 'Tabagismo', 'DPOC em fumante: cessar o tabagismo é a intervenção que mais muda o prognóstico.', 'GOLD'),
    C({'fumante': True, 'sem_cond': ['dpoc']}, 'sp1', False, 'Tabagismo', 'Tabagismo ativo sem abordagem: oferecer apoio para parar de fumar.', 'TABACO'),
    C({'cond': ['osteoporose'], 'sem_classe': ['bisfosfonato']}, 'sp2', False, 'Osteoporose', 'Osteoporose sem tratamento antirreabsortivo.', 'OSTEO'),
    C({'cond': ['osteoporose'], 'sem_classe': ['calcio', 'vitd']}, 'sp2', False, 'Osteoporose', 'Osteoporose sem cálcio e vitamina D.', 'OSTEO'),
    C({'cond': ['hipotireoidismo'], 'sem_classe': 'levotiroxina'}, 'sp1', True, 'Hipotireoidismo', 'Hipotireoidismo sem levotiroxina.', 'TIREOIDE'),
    C({'cond': ['gota'], 'lab>': ['acido_urico', 6], 'sem_classe': 'hipouricemiante'}, 'sp1', False, 'Gota', 'Gota com ácido úrico de {acido_urico} mg/dL sem hipouricemiante.', 'GOTA'),
    C({'gestante': True, 'sem_classe': 'folato'}, 'sp3', False, 'Gestação', 'Gestante: suplementação de ácido fólico (e de ferro a partir da 20ª semana).', 'GEST'),
    C({'acb>=': 3, 'idade>=': 65}, 'sp16', True, 'Carga anticolinérgica', 'Carga anticolinérgica total de {acb} (escala ACB) em pessoa idosa: risco de confusão, quedas e declínio cognitivo.', 'ACB'),
    C({'sedativos>=': 3, 'idade>=': 65}, 'sp13', True, 'Sedativos', '{sedativos} medicamentos que agem no sistema nervoso central em pessoa idosa: risco alto de quedas e fraturas.', 'BEERS'),
    C({'any': [{'fato': 'quedas'}, {'sint': 'queda'}], 'classe': ['sedativo', 'ortostat']}, 'sp16', True, 'Quedas', 'Quedas recentes em uso de medicamento que causa sedação ou hipotensão ortostática: revisar a farmacoterapia.', 'STOPP'),
    C({'lab<': ['glic_min', 70], 'classe': 'hipoglic'}, 're3', True, 'Hipoglicemia', 'Glicemia de {glic_min} mg/dL em uso de medicamento que causa hipoglicemia.', 'SBD2025'),
    C({'lab>': ['glic_max', 299]}, 're2', True, 'Hiperglicemia', 'Glicemia de {glic_max} mg/dL: hiperglicemia importante. Encaminhar para avaliação no mesmo dia se houver sintomas.', 'SBD2025'),
    C({'lab<': ['fc', 55], 'classe': 'bradi'}, 're3', True, 'Bradicardia', 'Frequência cardíaca de {fc} bpm em uso de medicamento que reduz a frequência.', 'BULA'),
    C({'cond': ['asma'], 'lab<': ['act', 20]}, 're2', True, 'Asma', 'Asma não controlada (ACT {act}).', 'GINA'),
    C({'lab>': ['k', 5.5]}, 're3', True, 'Hiperpotassemia', 'Potássio de {k} mEq/L: hiperpotassemia; revisar medicamentos que retêm potássio.', 'KDIGO'),
    C({'qt>=': 2}, 'sp13', True, 'Intervalo QT', 'Dois ou mais medicamentos que prolongam o QT ({lista_qt}).', 'INTERACAO'),
]

# Sintomas que cada QUEIXA publica (índice da queixa -> sintomas)
QUEIXA_SINTOMAS = {
    0: ['insonia'], 2: ['tosse'], 3: ['tosse', 'febre'], 5: ['dor'], 6: ['dispepsia'], 8: ['constipacao', 'dor'], 9: ['congestao'],
    10: ['congestao', 'dor'], 11: ['constipacao'], 12: ['constipacao', 'dor'], 17: ['diarreia', 'desidratacao'], 18: ['diarreia'],
    19: ['itu'], 20: ['dor'], 21: ['dor', 'cefaleia'], 22: ['dor', 'cefaleia'], 23: ['dor'], 24: ['dor'], 25: ['dor'], 26: ['dor', 'febre', 'mialgia'],
    27: ['dor', 'mialgia'], 28: ['nausea'], 30: ['febre'], 31: ['febre'], 32: ['flatulencia'], 33: ['fraqueza'], 34: ['sangramento'],
    35: ['insonia'], 36: ['flatulencia', 'dor'], 44: ['tosse', 'congestao'], 45: ['tosse', 'febre', 'dor', 'congestao'], 46: ['congestao'],
    48: ['boca_seca'], 49: ['sangramento', 'dor'], 50: ['edema'], 52: ['dor'],
}

# Fatos que os blocos de EXPERIÊNCIA publicam (além das anotações próprias)
EXPERIENCIA_FATOS = {1: {'tritura': True}, 50: {'tritura': True}}

# Fatos que os blocos de OUTRAS INFORMAÇÕES publicam
OUTROS_FATOS = {
    1: {'fitoterapico_desconhecido': True}, 8: {'alergia': ['betalactamico']}, 9: {'alergia': ['betalactamico']},
    24: {'drc_relato': True}, 36: {'alergia': ['aine']}, 37: {'alergia': ['paracetamol']}, 41: {'alergia': ['macrolideo']},
}
