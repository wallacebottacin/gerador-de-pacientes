"""Blocos acrescentados ao Gerador (dez/2026) e exames complementares dos casos originais.

Os blocos novos entram SEMPRE no fim de cada lista, para que os códigos de caso antigos
continuem apontando para o mesmo paciente. Cada bloco pode declarar:
  requer: restrições de compatibilidade usadas no sorteio (sexo, idade_min, idade_max, gestante)
  fatos:  fatos que o bloco publica para o motor de regras (além do que o texto permite extrair)
"""

# Exames acrescentados ao fim da linha "Exames" de situações originais
SUPLEMENTOS_EXAMES = {
    0: 'Creatinina: 0,9 mg/dL, Potássio: 4,2 mEq/L',
    1: 'Creatinina: 1,3 mg/dL, Potássio: 4,8 mEq/L',
    2: 'Creatinina: 1,1 mg/dL',
    3: 'Creatinina: 1,0 mg/dL',
    5: 'Creatinina: 0,8 mg/dL',
    6: 'Creatinina: 1,2 mg/dL',
    7: 'Creatinina: 1,4 mg/dL',
    11: 'Creatinina: 1,4 mg/dL, Potássio: 5,4 mEq/L, Frequência cardíaca: 54 bpm',
    12: 'Creatinina: 1,0 mg/dL, Potássio: 4,6 mEq/L',
    13: 'Creatinina: 1,6 mg/dL, Potássio: 5,2 mEq/L',
    15: 'Creatinina: 1,5 mg/dL, RAC: 280 mg/g',
    16: 'Creatinina: 1,1 mg/dL',
    17: 'Creatinina: 1,8 mg/dL, Potássio: 5,0 mEq/L',
    18: 'Creatinina: 1,2 mg/dL',
    19: 'Creatinina: 1,3 mg/dL',
    23: 'Creatinina: 1,0 mg/dL',
}

# Fatos que o texto das situações originais não deixa claro
SITUACAO_FATOS = {
    3: {'fatos': {}},
    7: {'fatos': {'retard': True}},
    9: {'fatos': {}},
    10: {'fatos': {'protese': True}},
    15: {'cond': ['dm1']},
}

S = lambda hmp, meds, exames, cron, **kw: dict(t='HMP: ' + hmp + '\n\nFarmacoterapia atual:\n' + '\n'.join('- ' + m for m in meds) + '\n\nExames: ' + exames, cron=cron, **kw)

NOVAS_SITUACOES = [
    S('DM2, HAS, doença renal crônica', [
        'Metformina 850 mg 1-1-1, toma 1-1-1', 'Glibenclamida 5 mg 1-0-1, toma 1-0-1',
        'Losartana 50 mg 1-0-1, toma 1-0-1', 'Hidroclorotiazida 25 mg 1-0-0, toma 1-0-0'],
      'PA em consultório: 142/88 mmHg, HbA1c: 7,8%, Creatinina: 1,9 mg/dL, Potássio: 5,1 mEq/L, RAC: 320 mg/g, LDL: 118 mg/dL.',
      ['Diabetes', 'Hipertensão', 'Doença renal crônica'], cond=['drc']),
    S('Fibrilação atrial, HAS, insuficiência cardíaca', [
        'Varfarina 5 mg 1-0-0, toma 1-0-0', 'Amiodarona 200 mg 1-0-0, iniciada há 3 semanas pelo cardiologista, toma 1-0-0',
        'Sinvastatina 40 mg 0-0-1, toma 0-0-1', 'Digoxina 0,25 mg 1-0-0, toma 1-0-0', 'Furosemida 40 mg 1-0-0, toma 1-0-0'],
      'RNI: 4,2, Potássio: 3,3 mEq/L, Creatinina: 1,2 mg/dL, Frequência cardíaca: 52 bpm, PA em consultório: 118/72 mmHg.',
      ['Fibrilação atrial', 'Hipertensão', 'Insuficiência cardíaca'], cond=['fa', 'ic']),
    S('DPOC, HAS', [
        'Salbutamol 100 mcg/jato 2 jatos SN, usa quase todos os dias', 'Propranolol 40 mg 1-0-1, toma 1-0-1',
        'Prednisona 20 mg 1-0-0 por conta própria quando falta ar (automedicação)'],
      'PA em consultório: 134/84 mmHg, Espirometria: VEF1/CVF 0,58 após broncodilatador, CAT: 21.',
      ['DPOC', 'Hipertensão'], cond=['dpoc']),
    S('Hipotireoidismo, doença do refluxo gastroesofágico', [
        'Levotiroxina 75 mcg 1-0-0 em jejum, toma junto com o café da manhã', 'Omeprazol 20 mg 1-0-0, toma 1-0-0 há 4 anos',
        'Carbonato de cálcio 500 mg + Colecalciferol 400 UI 1-0-0, toma junto com a levotiroxina'],
      'TSH: 9,4 mUI/L, T4 livre: 0,8 ng/dL.',
      ['Hipotireoidismo'], cond=['hipotireoidismo', 'drge'], fatos={'levo_com_cafe': True}),
    S('Gota, HAS, obesidade', [
        'Alopurinol 300 mg 1-0-0, toma só quando tem crise', 'Colchicina 0,5 mg 1-1-1, toma todos os dias há 6 meses',
        'Hidroclorotiazida 25 mg 1-0-0, toma 1-0-0', 'Diclofenaco 50 mg 1-1-1 nas crises (automedicação)'],
      'Ácido úrico: 9,1 mg/dL, Creatinina: 1,5 mg/dL, PA em consultório: 146/92 mmHg.',
      ['Gota', 'Hipertensão'], cond=['gota', 'obesidade']),
    S('Epilepsia generalizada', ['Ácido valproico 500 mg 1-0-1, toma 1-0-0 porque esquece a dose da noite'],
      'Sem crises há 2 anos, TGO: 24 U/L, TGP: 22 U/L, Plaquetas: 210.000/mm³.',
      ['Epilepsia'], cond=['epilepsia']),
    S('Depressão, insônia, HAS', [
        'Paroxetina 20 mg 1-0-0, toma 1-0-0', 'Diazepam 10 mg 0-0-1, toma 0-0-1 há 8 anos',
        'Dexclorfeniramina 2 mg 1-1-1 SN para coceira (automedicação), usa quase todos os dias', 'Losartana 50 mg 1-0-0, toma 1-0-0'],
      'PA em consultório: 128/78 mmHg, Sódio: 133 mEq/L, Creatinina: 0,9 mg/dL, Potássio: 4,3 mEq/L, PHQ-9: 8.',
      ['Depressão', 'Insônia', 'Hipertensão']),
    S('Osteoartrite de joelhos, HAS, doença do refluxo gastroesofágico', [
        'Diclofenaco 50 mg 1-1-1, toma todos os dias há 1 ano', 'Losartana 50 mg 1-0-1, toma 1-0-1',
        'Hidroclorotiazida 25 mg 1-0-0, toma 1-0-0', 'Omeprazol 20 mg 1-0-0, toma 1-0-0',
        'Paracetamol 750 mg 1-1-1-1 SN, toma 2 por dia'],
      'PA em consultório: 148/90 mmHg, Creatinina: 1,3 mg/dL, Potássio: 4,9 mEq/L, Escala de dor: 6/10.',
      ['Osteoartrite', 'Hipertensão'], cond=['oa', 'drge']),
    S('Asma', ['Salbutamol 100 mcg/jato 2 jatos SN, usa 4 a 5 vezes por semana e acorda à noite com falta de ar 2 vezes por semana'],
      'ACT (teste de controle da asma): 14.', ['Asma']),
    S('DM2, HAS, infarto há 2 anos, obesidade', [
        'Metformina 1000 mg 1-0-1, toma 1-0-1', 'Sinvastatina 20 mg 0-0-1, toma 0-0-1', 'AAS 100 mg 0-1-0, toma 0-1-0',
        'Enalapril 20 mg 1-0-1, toma 1-0-1', 'Carvedilol 25 mg 1-0-1, toma 1-0-1'],
      'PA em consultório: 128/78 mmHg, HbA1c: 8,1%, LDL: 98 mg/dL, Creatinina: 1,0 mg/dL, Potássio: 4,6 mEq/L.',
      ['Diabetes', 'Hipertensão', 'Infarto prévio'], cond=['obesidade']),
    S('Insuficiência cardíaca com fração de ejeção reduzida, HAS', [
        'Furosemida 40 mg 1-0-0, toma 1-0-0', 'Enalapril 10 mg 1-0-1, toma 1-0-1', 'Carvedilol 25 mg 1-0-1, toma 1-0-1',
        'Ibuprofeno 400 mg SN para dor nas costas (automedicação)'],
      'Fração de ejeção: 32%, PA em consultório: 112/70 mmHg, Potássio: 4,4 mEq/L, Creatinina: 1,1 mg/dL. Relata ganho de 2 kg em 3 dias e inchaço nos pés.',
      ['Insuficiência cardíaca', 'Hipertensão'], sint=['edema']),
    S('Doença de Alzheimer, HAS, incontinência urinária', [
        'Donepezila 10 mg 0-0-1, toma 0-0-1', 'Oxibutinina 5 mg 1-1-1, iniciada há 2 meses para a incontinência, toma 1-1-1',
        'Anlodipino 5 mg 1-0-0, toma 1-0-0', 'Risperidona 1 mg 0-0-1 para agitação, toma 0-0-1'],
      'PA em consultório: 126/76 mmHg, Frequência cardíaca: 58 bpm.',
      ['Demência', 'Hipertensão'], cond=['demencia'], requer={'idade_min': 60}),
    S('Hiperplasia prostática benigna, HAS', [
        'Doxazosina 4 mg 0-0-1, prescrita pelo clínico, toma 0-0-1', 'Tansulosina 0,4 mg 0-0-1, prescrita pelo urologista, toma 0-0-1',
        'Finasterida 5 mg 1-0-0, toma 1-0-0', 'Anlodipino 10 mg 1-0-0, toma 1-0-0'],
      'PA em consultório: 96/60 mmHg.', ['Hiperplasia prostática', 'Hipertensão'], cond=['hpb'], requer={'sexo': 'M', 'idade_min': 40}),
    S('Tuberculose pulmonar (2º mês de tratamento), DM2', [
        'RHZE 150/75/400/275 mg 3 comprimidos 1-0-0 em jejum, toma 1-0-0', 'Metformina 850 mg 1-0-1, toma 1-0-1'],
      'HbA1c: 7,4%, Baciloscopia de controle: negativa.', ['Tuberculose', 'Diabetes'], cond=['tb']),
    S('Transtorno bipolar, HAS', [
        'Carbonato de lítio 300 mg 1-1-1, toma 1-1-1', 'Hidroclorotiazida 25 mg 1-0-0, iniciada há 1 mês, toma 1-0-0',
        'Ibuprofeno 600 mg 1-0-1 para dor no joelho (automedicação)'],
      'Litemia: 1,4 mEq/L, Creatinina: 1,0 mg/dL, TSH: 3,1 mUI/L, PA em consultório: 132/84 mmHg.',
      ['Transtorno bipolar', 'Hipertensão'], cond=['bipolar']),
    S('AVC isquêmico há 1 ano, HAS, DSLP', [
        'Clopidogrel 75 mg 1-0-0, toma 1-0-0', 'Omeprazol 20 mg 1-0-0, toma 1-0-0', 'Atorvastatina 20 mg 0-0-1, toma 0-0-1',
        'Losartana 50 mg 1-0-1, toma 1-0-1'],
      'PA em consultório: 136/82 mmHg, LDL: 88 mg/dL, Creatinina: 1,0 mg/dL, Potássio: 4,5 mEq/L.',
      ['AVC prévio', 'Hipertensão', 'Dislipidemia'], cond=['avc']),
    S('Anemia ferropriva, hipotireoidismo', [
        'Sulfato ferroso 40 mg de ferro elementar 1-1-0, toma junto com o leite no café e no almoço',
        'Levotiroxina 50 mcg 1-0-0, toma junto com o sulfato ferroso'],
      'Hemoglobina: 9,8 g/dL, Ferritina: 8 ng/mL, TSH: 6,2 mUI/L.', ['Anemia', 'Hipotireoidismo'], cond=['anemia', 'hipotireoidismo'],
      fatos={'ferro_com_leite': True, 'levo_com_cafe': True}),
    S('Epilepsia focal, enxaqueca com aura', [
        'Carbamazepina 200 mg 1-0-1, toma 1-0-1',
        'Anticoncepcional oral (etinilestradiol 0,03 mg + levonorgestrel 0,15 mg) 1 comprimido ao dia, toma conforme prescrito'],
      'Sódio: 137 mEq/L.', ['Epilepsia', 'Enxaqueca'], cond=['epilepsia'], fatos={'enxaqueca_aura': True, 'contracepcao': True},
      requer={'sexo': 'F', 'idade_min': 15, 'idade_max': 49, 'gestante': False}),
]

# Anotações próprias (o que o motor não deduz sozinho) das situações novas, pela ordem acima
NOVAS_SITUACOES_GAB = [
    [],
    [],
    [('ad13', 'Prednisona', 'Corticoide oral por conta própria nas crises: precisa de avaliação médica e de plano de ação por escrito.', True)],
    [],
    [('ad10', 'Alopurinol', 'Alopurinol só nas crises: é tratamento contínuo; iniciar ou interromper na crise piora o quadro.', True)],
    [('ad10', 'Ácido valproico', 'Omite a dose da noite: na epilepsia, a falha de doses é a principal causa de crise. Organizar horários e lembretes.', True)],
    [('sp8', 'Diazepam', 'Benzodiazepínico há 8 anos para insônia: uso prolongado causa dependência e tolerância; planejar desmame gradual e terapia cognitivo-comportamental para insônia.', True)],
    [('sp12', 'Paracetamol e diclofenaco', 'Dois analgésicos de uso diário: com dor de 6/10, revisar o plano de analgesia (paracetamol regular, AINE tópico, exercício).', False)],
    [('re2', 'Asma', 'Asma não controlada (ACT 14, sintomas noturnos e uso frequente de broncodilatador de alívio).', True)],
    [],
    [('mo2', 'Insuficiência cardíaca', 'Ganho de 2 kg em 3 dias e edema: sinal de congestão. Encaminhar para ajuste do diurético.', True)],
    [('sp11', 'Oxibutinina', 'Cascata de prescrição: a incontinência apareceu depois da donepezila e foi tratada com um anticolinérgico.', True)],
    [('cm3', 'Doxazosina e tansulosina', 'Duas prescrições (clínico e urologista) com alfabloqueadores: conciliar.', True)],
    [],
    [],
    [],
    [],
    [],
]

NOVOS_OUTROS = [
    dict(t='Trouxe exames recentes: creatinina 1,7 mg/dL e potássio 5,3 mEq/L.', fatos={'labs': {'creat': 1.7, 'k': 5.3}}),
    dict(t='Diz que o nefrologista falou que "os rins estão funcionando pela metade" (SIC).', fatos={'drc_relato': True}),
    dict(t='Caiu duas vezes nos últimos 6 meses, uma delas no banheiro à noite.', fatos={'quedas': True}),
    dict(t='Está tentando engravidar há 4 meses.', fatos={'contracepcao': False, 'deseja_gestar': True}, requer={'sexo': 'F', 'idade_min': 15, 'idade_max': 49, 'gestante': False}),
    dict(t='Usa anticoncepcional oral há 5 anos.', fatos={'contracepcao': True, 'meds': ['contraceptivo_oral']}, requer={'sexo': 'F', 'idade_min': 15, 'idade_max': 49, 'gestante': False}),
    dict(t='Toma chá de erva-de-são-joão para ansiedade, comprado na feira.', fatos={'meds': ['erva_sao_joao'], 'automed': ['erva_sao_joao']}),
    dict(t='Toma ginkgo biloba por conta própria "para a memória" (SIC).', fatos={'meds': ['ginkgo'], 'automed': ['ginkgo']}),
    dict(t='Usa sal light em casa "para cuidar da pressão" (SIC).', fatos={'sal_light': True}),
    dict(t='Toma omeprazol por conta própria há 3 anos, sem receita, "para proteger o estômago" (SIC).', fatos={'meds': ['omeprazol'], 'automed': ['omeprazol'], 'ibp_sem_indicacao': True}),
    dict(t='Usa diclofenaco por conta própria quase todos os dias para dor nas costas.', fatos={'meds': ['diclofenaco'], 'automed': ['diclofenaco']}),
    dict(t='Tem alergia a sulfa.', fatos={'alergia': ['sulfa']}),
    dict(t='Tem glaucoma de ângulo fechado, acompanhado pelo oftalmologista.', fatos={'glaucoma_fechado': True}),
    dict(t='Teve crises convulsivas na adolescência.', fatos={'convulsao': True}),
    dict(t='Tem enxaqueca com aura.', fatos={'enxaqueca_aura': True}),
    dict(t='Mede a glicemia em casa todos os dias e anota em um caderno.', fatos={'automonitora': True}),
    dict(t='Esquece de tomar os medicamentos com frequência, principalmente à noite.', fatos={'esquece': True}),
    dict(t='Faz hemodiálise três vezes por semana.', fatos={'drc_relato': True, 'dialise': True, 'cond': ['drc']}),
    dict(t='Recebeu ontem uma prescrição de claritromicina do dentista, para uma infecção.', fatos={'meds': ['claritromicina']}),
    dict(t='Toma um suplemento de potássio indicado por um amigo.', fatos={'meds': ['cloreto_potassio'], 'automed': ['cloreto_potassio']}),
    dict(t='Tem hiperplasia prostática e às vezes tem dificuldade para urinar.', fatos={'cond': ['hpb']}, requer={'sexo': 'M', 'idade_min': 40}),
    dict(t='Trouxe exame recente: hemoglobina glicada de 6,1%.', fatos={'labs': {'hba1c': 6.1}}),
    dict(t='Trouxe exame com TFG estimada pelo laboratório: 38 mL/min/1,73 m².', fatos={'labs': {'tfg': 38}}),
    dict(t='Diz que fica com tontura ao se levantar da cama.', fatos={'sint': ['tontura']}),
    dict(t='Tem gota e já teve duas crises este ano.', fatos={'cond': ['gota']}),
]

NOVOS_OUTROS_GAB = [
    [], [], [], [], [], [], [],
    [], [('ad13', 'Omeprazol', 'Automedicação prolongada com omeprazol.', False)], [('ad13', 'Diclofenaco', 'Automedicação contínua com anti-inflamatório.', True)],
    [], [], [], [], [], [('ad10', 'Adesão', 'Esquece doses com frequência: organizar horários, usar lembretes e simplificar o esquema.', True)],
    [], [], [('ad13', 'Potássio', 'Suplemento de potássio sem indicação.', True)], [], [], [], [], [],
]

NOVOS_PERFIS = [
    dict(t='Sra. Rosa, 84 anos, viúva, mora com a filha, 52 kg, 1,55 m de altura. Usa andador e caiu em casa duas vezes este ano. Não fuma e não bebe.', sexo='F', idade=84, fatos={'quedas': True}),
    dict(t='Sr. Antônio, 72 anos, pedreiro aposentado, 68 kg, 1,68 m de altura. Fuma 20 cigarros por dia há 50 anos e bebe cachaça todos os dias.', sexo='M', idade=72, tags=['fumante', 'alcool']),
    dict(t='Ana, 27 anos, professora, 60 kg, 1,63 m de altura. Não fuma e bebe socialmente nos fins de semana. Diz que não usa nenhum método para evitar gravidez.', sexo='F', idade=27, tags=['alcool_leve'], fatos={'contracepcao': False}),
    dict(t='Sra. Lúcia, 38 anos, cabeleireira, 74 kg, 1,60 m de altura. Fuma 10 cigarros por dia. Usa anticoncepcional oral.', sexo='F', idade=38, tags=['fumante'], fatos={'contracepcao': True, 'meds': ['contraceptivo_oral']}),
    dict(t='Sr. Jorge, 58 anos, motorista de aplicativo, 112 kg, 1,75 m de altura. Não fuma e não bebe. Diz que não tem tempo para fazer exercícios.', sexo='M', idade=58),
    dict(t='Sr. Pedro, 34 anos, auxiliar de pedreiro, 47 kg, 1,70 m de altura. Emagreceu 8 kg nos últimos meses. Fuma e bebe nos fins de semana.', sexo='M', idade=34, tags=['fumante', 'alcool_leve']),
    dict(t='Sra. Benedita, 91 anos, acamada, cuidada pela neta, 45 kg, 1,50 m de altura. Tem dificuldade para engolir comprimidos.', sexo='F', idade=91, fatos={'acamado': True, 'disfagia': True}, tags=['motora']),
    dict(t='Mariana, 31 anos, gestante de 10 semanas, 66 kg, 1,65 m de altura. Não fuma e não bebe.', sexo='F', idade=31, tags=['gestante']),
    dict(t='Sr. Raimundo, 66 anos, agricultor, 70 kg, 1,72 m de altura. Não fuma. Bebe uma dose de cachaça no almoço.', sexo='M', idade=66, tags=['alcool_leve']),
]
