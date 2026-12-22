"""Gabarito didático dos problemas da farmacoterapia (PF) do Gerador de Pacientes.

Cada trecho dos blocos traz os PF que ele mesmo evidencia. As regras cruzadas (entre blocos) ficam no motor de regras
(tools/conhecimento.py, assets/js/motor.js). Este script gera assets/js/gabarito.js e docs/gabarito.md.

Classificação: ficha "Problemas da farmacoterapia", desenvolvida pela Profa. Dra. Thaís Teles de Souza (UFPB)
e adaptada pelo Prof. Dr. Wallace Entringer Bottacin (UFPE).

Cada anotação: (código, alvo, explicação, essencial). Essencial = conta para a nota; não essencial = aceito,
vale pontos extras e não é cobrado.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GRUPOS = [
    ('sp', 'Seleção e prescrição', [
        ('sp1', 'Condição clínica sem tratamento'), ('sp2', 'Necessidade de medicamento adicional'), ('sp3', 'Necessidade de tratamento preventivo'),
        ('sp4', 'Medicamento prescrito em subdose'), ('sp5', 'Medicamento prescrito em sobredose'), ('sp6', 'Forma farmacêutica, apresentação ou via incorreta (prescrição)'),
        ('sp7', 'Frequência ou horário incorreto na prescrição, sem alterar a dose diária'), ('sp8', 'Duração do tratamento incorreta (prescrição)'),
        ('sp9', 'Medicamento inapropriado ou contraindicado'), ('sp10', 'Medicamento ineficaz para o caso'), ('sp11', 'Medicamento sem indicação clínica'),
        ('sp12', 'Duplicidade terapêutica na mesma prescrição'), ('sp13', 'Interação medicamento-medicamento'), ('sp14', 'Interação medicamento-alimento (inclui bebida alcoólica)'),
        ('sp15', 'Alternativa terapêutica mais efetiva'), ('sp16', 'Alternativa terapêutica mais segura'), ('sp17', 'Alternativa terapêutica mais custo-efetiva'),
        ('sp18', 'Outros problemas de seleção e prescrição')]),
    ('ad', 'Administração e adesão', [
        ('ad1', 'Toma um medicamento incorreto'), ('ad2', 'Dificuldade na técnica de administração'), ('ad3', 'Forma farmacêutica, apresentação ou via incorreta (uso)'),
        ('ad4', 'Frequência ou horário de administração incorreto, sem alterar a dose diária'), ('ad5', 'Duração do tratamento seguida incorreta'),
        ('ad6', 'Descontinuação indevida'), ('ad7', 'Continuou o uso depois do fim do tratamento'), ('ad8', 'Redução abrupta de dose'),
        ('ad9', 'Não iniciou o tratamento'), ('ad10', 'Omissão de doses'), ('ad11', 'Adição de doses'), ('ad12', 'Uso abusivo de medicamento'),
        ('ad13', 'Automedicação indevida'), ('ad14', 'Outros problemas de administração e adesão')]),
    ('ql', 'Qualidade dos medicamentos', [
        ('ql1', 'Desvio de qualidade aparente'), ('ql2', 'Medicamento vencido'), ('ql3', 'Armazenamento incorreto'),
        ('ql4', 'Suspeita de falsificação'), ('ql5', 'Medicamento sem registro na Anvisa'), ('ql6', 'Outros problemas de qualidade')]),
    ('dm', 'Dispensação ou manipulação', [
        ('dm1', 'Erro de rotulagem'), ('dm2', 'Dispensação de medicamento incorreto'), ('dm3', 'Dispensação com dose incorreta'),
        ('dm4', 'Dispensação com forma farmacêutica incorreta'), ('dm5', 'Quantidade dispensada incorreta'), ('dm6', 'Paciente incorreto'),
        ('dm7', 'Omissão de dispensação'), ('dm8', 'Outros erros de dispensação ou manipulação')]),
    ('cm', 'Conciliação medicamentosa', [
        ('cm1', 'Omissão de medicamento prescrito'), ('cm2', 'Medicamento discrepante entre prescrições'), ('cm3', 'Duplicidade terapêutica entre prescrições'),
        ('cm4', 'Dose discrepante entre prescrições'), ('cm5', 'Forma, apresentação ou via discrepante entre prescrições'),
        ('cm6', 'Frequência ou horário discrepante entre prescrições'), ('cm7', 'Duração discrepante entre prescrições'), ('cm8', 'Outras discrepâncias')]),
    ('mo', 'Monitoramento', [
        ('mo1', 'Necessidade de exame laboratorial'), ('mo2', 'Necessidade de monitoramento não laboratorial'), ('mo3', 'Necessidade de automonitoramento'),
        ('mo4', 'Outros problemas de monitoramento')]),
    ('re', 'Resultados da farmacoterapia', [
        ('re1', 'Tratamento não efetivo por problema no processo de uso'), ('re2', 'Tratamento não efetivo sem causa definida'),
        ('re3', 'Reação adversa dose-dependente (tipo A)'), ('re4', 'Reação alérgica ou idiossincrática (tipo B)'), ('re5', 'Reação por exposição crônica (tipo C)'),
        ('re6', 'Reação retardada ou teratogênese (tipo D)'), ('re7', 'Efeito de descontinuação (tipo E)'), ('re8', 'Reação adversa não especificada'),
        ('re9', 'Intoxicação acidental'), ('re10', 'Intoxicação intencional')]),
]

INTERV = [
    ('i1', 'Orientar o paciente sobre o uso correto (horário, dose, técnica, finalidade)'),
    ('i2', 'Contatar o prescritor propondo ajuste (dose, troca, inclusão ou suspensão)'),
    ('i3', 'Encaminhar a outro profissional ou serviço de saúde'),
    ('i4', 'Recomendar medidas não farmacológicas'),
    ('i5', 'Solicitar ou encaminhar exame, aferição ou monitoramento'),
    ('i6', 'Organizar a farmacoterapia (tabela de horários, organizador, lembretes)'),
    ('i7', 'Fazer a conciliação das prescrições com os prescritores'),
    ('i8', 'Orientar armazenamento e descarte correto'),
    ('i9', 'Notificar à farmacovigilância ou registrar queixa técnica'),
    ('i10', 'Indicar medicamento isento de prescrição'),
]
# Intervenções aceitas por código (a primeira é a principal)
ACEITAS = {}
for c in ['sp1', 'sp2', 'sp4', 'sp5', 'sp6', 'sp7', 'sp8', 'sp9', 'sp10', 'sp11', 'sp12', 'sp15', 'sp16', 'sp17', 'sp18']:
    ACEITAS[c] = ['i2', 'i3']
ACEITAS.update({
    'sp3': ['i2', 'i3', 'i1'], 'sp13': ['i2', 'i1', 'i5'], 'sp14': ['i1', 'i4'],
    'ad1': ['i1', 'i6'], 'ad2': ['i1'], 'ad3': ['i1', 'i2'], 'ad4': ['i1', 'i6'], 'ad5': ['i1'], 'ad6': ['i1', 'i2'], 'ad7': ['i1'],
    'ad8': ['i1', 'i2'], 'ad9': ['i1', 'i6'], 'ad10': ['i6', 'i1'], 'ad11': ['i1', 'i6'], 'ad12': ['i1', 'i2', 'i3'], 'ad13': ['i1'], 'ad14': ['i1', 'i3'],
    'ql1': ['i9'], 'ql2': ['i8', 'i1'], 'ql3': ['i8'], 'ql4': ['i9'], 'ql5': ['i9'], 'ql6': ['i9', 'i8'],
    'mo1': ['i5', 'i2'], 'mo2': ['i5'], 'mo3': ['i5', 'i1'], 'mo4': ['i5'],
    're1': ['i1', 'i6'], 're2': ['i2', 'i3'], 're3': ['i2', 'i9'], 're4': ['i2', 'i9', 'i3'], 're5': ['i2', 'i9'], 're6': ['i2', 'i9'], 're7': ['i2', 'i1'],
    're8': ['i2', 'i9'], 're9': ['i3'], 're10': ['i3'],
})
for g, _, itens in GRUPOS:
    for c, _ in itens:
        ACEITAS.setdefault(c, ['i7'] if g == 'cm' else (['i2', 'i9'] if g == 'dm' else ['i1']))

E, A = True, False  # essencial / aceito

SITUACAO = {
    0: ('Hidroclorotiazida 25 mg', [
        ('ad4', 'Hidroclorotiazida', 'Prescrita pela manhã, tomada à noite: o diurético à noite causa noctúria e atrapalha o sono.', E),
        ('sp1', 'Dislipidemia', 'LDL 192 mg/dL em pessoa com diabetes e sem estatina.', E),
        ('re2', 'Hipertensão', 'PA 150/90 mmHg, acima da meta para quem tem diabetes (abaixo de 130/80 mmHg).', E),
        ('sp4', 'Metformina', 'Metformina 500 mg/dia está abaixo da dose usual eficaz, com glicemia de jejum de 150 mg/dL.', E),
        ('mo1', 'Diabetes', 'Não há hemoglobina glicada para avaliar o controle do diabetes.', A)]),
    1: ('AAS 100 mg', [
        ('ad4', 'AAS', 'Prescrito no almoço, tomado pela manhã.', A),
        ('ad10', 'Metformina', 'Prescrita 1-1-1, tomada 1-1-0: omite a dose da noite.', E),
        ('ad4', 'Atorvastatina', 'Prescrita à noite, tomada pela manhã.', A),
        ('ad13', 'Ibuprofeno', 'Ibuprofeno por automedicação para dor de cabeça.', E),
        ('sp13', 'Ibuprofeno + AAS', 'O ibuprofeno reduz o efeito antiagregante do AAS e soma risco de sangramento.', E),
        ('sp13', 'Ibuprofeno + enalapril', 'Anti-inflamatório reduz o efeito anti-hipertensivo e aumenta risco renal com IECA.', A),
        ('sp9', 'Ibuprofeno', 'Anti-inflamatório aumenta o risco cardiovascular após infarto.', E),
        ('sp2', 'Antiagregação dupla', 'Stent colocado este ano: costuma exigir um segundo antiagregante (inibidor de P2Y12) por 6 a 12 meses. Confirmar com o cardiologista.', A),
        ('re2', 'Hipertensão', 'PA 138/86 mmHg, acima da meta para alto risco cardiovascular (abaixo de 130/80 mmHg).', A)]),
    2: ('Metformina 850 mg 1-1-1, toma', [
        ('re2', 'Diabetes', 'HbA1c 8,3% com metformina em dose plena e tomada corretamente.', E),
        ('sp2', 'Diabetes', 'Precisa de um segundo antidiabético para atingir HbA1c abaixo de 7%.', E),
        ('sp3', 'Estatina', 'Pessoa com diabetes e colesterol total de 280 mg/dL sem estatina.', E),
        ('mo1', 'Perfil lipídico', 'Teste rápido de colesterol total: pedir perfil lipídico completo.', A)]),
    3: ('Metformina XR 500 mg', [
        ('ad6', 'Acarbose', 'Desistiu da acarbose por conta dos efeitos adversos.', E),
        ('re3', 'Acarbose', 'Efeitos gastrointestinais da acarbose são dose-dependentes (tipo A).', E),
        ('sp1', 'Pressão arterial', 'PA 150/100 mmHg sem nenhum anti-hipertensivo: confirmar o diagnóstico de hipertensão.', E),
        ('mo2', 'Pressão arterial', 'Confirmar a PA com novas aferições ou MRPA.', A),
        ('re1', 'Diabetes', 'HbA1c 7,9% com abandono da acarbose.', A),
        ('sp16', 'Glibenclamida', 'Sulfonilureia de longa ação, com risco de hipoglicemia; há opções mais seguras.', A)]),
    4: ('Beclometasona 400', [
        ('sp16', 'Atenolol', 'Betabloqueador em pessoa com asma: há anti-hipertensivos mais seguros.', E),
        ('re2', 'Hipertensão', 'PA 136/95 mmHg, acima da meta.', E),
        ('sp17', 'Beclometasona + formoterol', 'Dois inaladores separados: a associação em um único dispositivo simplifica o uso.', A),
        ('mo2', 'Asma', 'Avaliar o controle da asma (sintomas, uso de resgate) e a técnica inalatória.', A)]),
    5: ('Dipirona 500 mg', [
        ('ad11', 'Dipirona e ibuprofeno', 'Prescritos se necessário, usados de forma contínua.', E),
        ('sp13', 'Ibuprofeno + fluoxetina', 'Anti-inflamatório com inibidor seletivo de recaptação de serotonina aumenta o risco de sangramento.', E),
        ('sp13', 'Ibuprofeno + anlodipino', 'Anti-inflamatório reduz o efeito anti-hipertensivo.', A),
        ('re3', 'Anlodipino', 'Edema de membros inferiores (++/4+) é efeito dose-dependente do anlodipino 10 mg.', E),
        ('re2', 'Depressão', 'PHQ-9 de 16 (moderadamente grave) com fluoxetina 20 mg.', E),
        ('sp10', 'Ibuprofeno', 'Anti-inflamatórios têm pouca eficácia na fibromialgia (dor 7/10).', E),
        ('sp15', 'Fibromialgia', 'Antidepressivos com ação analgésica e exercício têm melhor evidência na fibromialgia.', A),
        ('re2', 'Hipertensão', 'PA 145/99 mmHg, acima da meta.', A)]),
    6: ('Citalopram 10 mg', [
        ('sp2', 'Metformina', 'Diabetes sem metformina, antidiabético de primeira escolha, com HbA1c de 9%.', E),
        ('re2', 'Diabetes', 'HbA1c 9% com vildagliptina e dapagliflozina.', E),
        ('sp4', 'Citalopram', 'Citalopram 10 mg está abaixo da dose usual, com PHQ-9 14 e BAI 16.', E),
        ('sp7', 'Vildagliptina', 'Vildagliptina 100 mg/dia costuma ser dividida em 50 mg duas vezes ao dia.', A)]),
    7: ('Insulina detemir 15 UI', [
        ('ad2', 'Insulina detemir', 'Aplica sempre na mesma região: falta rodízio dos locais de aplicação (risco de lipodistrofia).', E),
        ('ad6', 'Metformina', 'Não toma a metformina por causa da diarreia.', E),
        ('re3', 'Metformina', 'Diarreia é efeito dose-dependente da metformina.', E),
        ('ad6', 'Glimepirida', 'Não toma a glimepirida porque se sente mal, com tontura.', E),
        ('re3', 'Glimepirida', 'Tontura pode indicar hipoglicemia, efeito dose-dependente da sulfonilureia em dose máxima (8 mg).', E),
        ('re1', 'Diabetes', 'HbA1c 8,2% com dois antidiabéticos abandonados.', E),
        ('sp15', 'Metformina', 'Metformina de liberação prolongada costuma causar menos diarreia.', A),
        ('re2', 'Hipertensão', 'PA 146/91 mmHg, acima da meta.', A)]),
    8: ('Clortalidona 12,5 mg', [
        ('mo1', 'Diabetes e risco cardiovascular', 'Sem exames recentes: pedir HbA1c, glicemia, perfil lipídico e função renal.', E),
        ('mo2', 'Pressão arterial', 'Aferir a pressão arterial.', E),
        ('mo3', 'Glicemia', 'Considerar automonitoramento da glicemia capilar.', A),
        ('sp2', 'Metformina', 'Diabetes tratado só com pioglitazona, sem metformina.', A)]),
    9: ('Tenofovir (TDF)', [
        ('sp9', 'Formoterol', 'Broncodilatador de longa ação sem corticoide inalatório é contraindicado na asma.', E),
        ('sp2', 'Corticoide inalatório', 'A asma precisa de corticoide inalatório de manutenção.', E),
        ('sp1', 'Pressão arterial', 'PA 162/112 mmHg sem tratamento.', E),
        ('mo1', 'Tenofovir', 'Monitorar função renal com tenofovir (TDF).', A)]),
    10: ('Varfarina 2,5 mg', [
        ('re2', 'Varfarina', 'RNI 1,5, abaixo da faixa para prótese valvar mecânica (em geral 2,5 a 3,5).', E),
        ('sp4', 'Varfarina', 'Dose insuficiente para atingir o RNI alvo.', E),
        ('mo1', 'RNI', 'Repetir o RNI com mais frequência após o ajuste.', A)]),
    11: ('Succinato de metoprolol 50 mg', [
        ('ad10', 'Captopril', 'Prescrito 1-1-1, tomado 1-0-1: omite a dose do meio-dia.', E),
        ('ad13', 'Vitamina D', 'Vitamina D por automedicação.', E),
        ('sp11', 'Vitamina D', 'Sem indicação documentada para a suplementação.', A),
        ('mo1', 'Potássio e função renal', 'Captopril com espironolactona: monitorar potássio e creatinina.', E),
        ('sp13', 'Captopril + espironolactona', 'Risco de hipercalemia.', A),
        ('sp5', 'Digoxina', 'Digoxina sérica de 1,2 ng/mL, acima da faixa recomendada na insuficiência cardíaca (0,5 a 0,9 ng/mL).', A),
        ('re2', 'Insuficiência cardíaca', 'Muito cansaço: sintomas não controlados.', A)]),
    12: ('Enalapril 10 mg 1-0-1, toma 1-0-1', [
        ('sp12', 'Enalapril + losartana', 'IECA com BRA: duplo bloqueio do sistema renina-angiotensina, contraindicado.', E),
        ('sp9', 'Bupropiona', 'Contraindicada em quem tem história de convulsão.', E),
        ('sp13', 'Bupropiona + amitriptilina', 'A associação reduz o limiar convulsivo e a bupropiona eleva os níveis da amitriptilina.', E),
        ('re2', 'Hipertensão', 'PA 145/93 mmHg com dois anti-hipertensivos.', A),
        ('mo1', 'Glicemia', 'Glicemia pós-prandial de 180 mg/dL sem diagnóstico de diabetes: investigar.', A)]),
    13: ('Enalapril 10 mg 1-0-1, toma 2-0-0', [
        ('ad4', 'Enalapril', 'Prescrito 1-0-1, toma as duas doses juntas pela manhã.', E),
        ('ad6', 'Hidroclorotiazida', 'Parou por conta da diurese aumentada.', E),
        ('ad9', 'Anlodipino', 'Não iniciou o anlodipino.', E),
        ('re3', 'Enalapril', 'PA 94/68 mmHg e mal-estar pela manhã: hipotensão pela dose dobrada de enalapril de uma vez.', E),
        ('sp16', 'Glibenclamida', 'Risco de hipoglicemia (glicemia casual 88 mg/dL).', A)]),
    14: ('Sinvastatina 20 mg', [
        ('ad4', 'Sinvastatina', 'Prescrita à noite, tomada pela manhã: a sinvastatina age melhor à noite.', E),
        ('ad13', 'Nimesulida', 'Nimesulida por automedicação.', E),
        ('ql2', 'Nimesulida', 'Medicamento vencido.', E),
        ('ad11', 'Clonazepam', 'Às vezes toma até 3 comprimidos.', E),
        ('ad12', 'Clonazepam', 'Uso de benzodiazepínico acima do prescrito sugere uso abusivo.', A),
        ('ad13', 'Esomeprazol', 'Esomeprazol por automedicação.', E),
        ('re3', 'Nimesulida', 'A queimação no estômago pode ser efeito do anti-inflamatório.', A),
        ('re1', 'Dislipidemia', 'Colesterol total de 290 mg/dL com sinvastatina tomada no horário errado.', A),
        ('re2', 'Hipertensão', 'MRPA da tarde 142/91 mmHg.', A)]),
    15: ('Insulina NPH 25 UI', [
        ('ad4', 'Insulina regular', 'Deve ser aplicada 30 minutos antes das refeições, aplica logo depois.', E),
        ('sp9', 'Empagliflozina', 'Inibidor de SGLT2 em diabetes tipo 1 aumenta o risco de cetoacidose.', E),
        ('sp10', 'Glibenclamida', 'Sulfonilureia é ineficaz no diabetes tipo 1 (não há produção de insulina).', E),
        ('ad11', 'Enalapril', 'Prescrito 1-0-0, toma 2 comprimidos.', E),
        ('re2', 'Hipertensão', 'PA 160/109 mmHg.', E),
        ('sp3', 'Estatina', 'LDL 148 mg/dL em pessoa com diabetes, sem estatina.', E)]),
    16: ('Captopril 25 mg 1-0-1', [
        ('cm3', 'Captopril e enalapril', 'Dois IECA em prescrições diferentes.', E),
        ('cm3', 'Sinvastatina e atorvastatina', 'Duas estatinas em prescrições diferentes.', E),
        ('cm3', 'Hidroclorotiazida', 'O mesmo diurético nas duas prescrições: risco de tomar em dobro.', E),
        ('re2', 'Hipertensão', 'PA 160/109 mmHg.', A),
        ('ad4', 'Alendronato', 'Orientar o modo de uso: em jejum, com água, sem deitar por 30 minutos.', A)]),
    17: ('Bisoprolol 10 mg', [
        ('ad11', 'Bisoprolol', 'Prescrito 1-0-0, toma 1-0-1.', E),
        ('sp9', 'Pioglitazona', 'Contraindicada na insuficiência cardíaca: causa retenção de líquido.', E),
        ('re3', 'Pioglitazona', 'Dispneia, edema e palpitação: descompensação da insuficiência cardíaca.', E),
        ('sp6', 'Hidroclorotiazida', 'Não existe a apresentação de 15 mg (há 12,5 e 25 mg).', A),
        ('mo2', 'Insuficiência cardíaca', 'Monitorar peso diário e sinais de congestão.', A)]),
    18: ('Metformina 850 mg 1-1-0, toma 1-1-0', [
        ('ad6', 'Acarbose', 'Parou a acarbose por meteorismo.', E),
        ('re3', 'Acarbose', 'Meteorismo é efeito dose-dependente da acarbose.', E),
        ('re1', 'Diabetes', 'HbA1c 8,4% com abandono da acarbose.', E),
        ('mo2', 'Pressão arterial', 'PA 143/82 mmHg sem diagnóstico de hipertensão: confirmar.', A)]),
    19: ('Sinvastatina 10 mg', [
        ('ad11', 'Metformina', 'Prescrita 1-0-0, toma 1-1-0.', E),
        ('ad2', 'Insulina NPH', 'Lipodistrofia no abdome: falta rodízio dos locais de aplicação.', E),
        ('sp13', 'Propranolol + insulina', 'Betabloqueador não seletivo mascara sinais de hipoglicemia.', E),
        ('sp4', 'Sinvastatina', 'Sinvastatina 10 mg é estatina de baixa intensidade para quem tem diabetes e dislipidemia.', A),
        ('sp11', 'Ômega 3', 'Sem benefício comprovado nessa indicação.', A),
        ('sp16', 'Clonidina', 'Não é anti-hipertensivo de primeira linha e tem risco de rebote.', A),
        ('re1', 'Diabetes', 'HbA1c 7,7%.', A)]),
    20: ('Metformina 500 mg 1-1-1', [
        ('re2', 'Diabetes', 'HbA1c 8,1% com três antidiabéticos tomados corretamente.', E),
        ('sp16', 'Glibenclamida', 'Sulfonilureia de longa ação, com risco de hipoglicemia.', A),
        ('sp4', 'Metformina', 'A metformina pode chegar a 2.000 mg/dia ou mais.', A)]),
    21: ('Metformina 850 mg 1-1-1, paciente', [
        ('re2', 'Diabetes', 'Glicemia casual de 354 mg/dL.', E),
        ('sp2', 'Diabetes', 'Glicemia muito elevada: pode precisar de insulina.', A),
        ('mo3', 'Glicemia', 'Automonitoramento da glicemia capilar.', A),
        ('mo1', 'HbA1c', 'Pedir hemoglobina glicada.', A)]),
    22: ('PA aferida no consultório: 167/124', [
        ('re2', 'Hipertensão', 'PA 167/124 mmHg com tontura: elevação importante da PA. Repetir a medida e encaminhar para avaliação médica no mesmo dia, para afastar lesão aguda de órgão-alvo.', E),
        ('sp2', 'Hipertensão', 'Precisa de outro anti-hipertensivo.', E)]),
    23: ('Alfametildopa', [
        ('ad10', 'Alfametildopa', 'Prescrita 1-1-1, tomada 1-0-1.', E),
        ('re1', 'Hipertensão', 'PA 155/109 mmHg com omissão de doses.', E),
        ('mo1', 'Glicemia', 'Glicemia casual de 197 mg/dL sem diagnóstico de diabetes: investigar.', E),
        ('sp16', 'Alfametildopa', 'Fora da gestação, não é anti-hipertensivo de primeira linha.', A)]),
}

EXPERIENCIA = {
    0: [('ad2', 'Manuseio', 'Dificuldade para abrir as embalagens.', E)],
    1: [('ad2', 'Deglutição', 'Dificuldade para engolir comprimidos.', E), ('ad3', 'Forma farmacêutica', 'Triturar comprimidos sem orientação pode alterar o efeito.', A)],
    2: [('ad14', 'Adesão', 'Pensa em parar os medicamentos por desesperança.', E), ('sp1', 'Saúde mental', 'Tristeza profunda: avaliar sintomas depressivos.', A)],
    3: [('ad10', 'Adesão', 'Às vezes não toma os medicamentos de propósito.', E)],
    4: [('ad14', 'Adesão', 'Pretende abandonar os medicamentos por motivo religioso.', E)],
    5: [('re8', 'Medicamento não identificado', 'Diz que um medicamento faz mal: investigar possível reação adversa.', E)],
    6: [('ad14', 'Crença', 'Medo de dependência ameaça a adesão.', A)],
    7: [('ad14', 'Crença', 'Desânimo com o tratamento.', A)],
    9: [('ad14', 'Crença', 'Medo dos eventos adversos lidos na bula.', A)],
    10: [('ad14', 'Crença', 'Expectativa de parar os medicamentos em breve.', A)],
    11: [('re3', 'Medicamento não identificado', 'Dor de estômago e diarreia: possível reação adversa.', E), ('ad14', 'Adesão', 'Não quer tomar os medicamentos.', E)],
    12: [('ad14', 'Crença', 'Acha que deveria tomar mais medicamentos.', A)],
    13: [('ad14', 'Conhecimento', 'Confusão e dificuldade com os medicamentos.', E)],
    14: [('ad10', 'Adesão', 'Esquece de tomar os medicamentos.', E)],
    15: [('sp18', 'Prescrição', 'Prescrição ilegível.', E)],
    16: [('cm8', 'Prescrições', 'Muitas prescrições antigas, sem saber qual vale.', E)],
    17: [('ad14', 'Crença', 'Desconfiança após troca de marca.', A)],
    21: [('ad14', 'Crença', 'Desconfiança dos genéricos.', A)],
    22: [('ad14', 'Crença', 'Acha que recebe medicamentos demais.', A)],
    23: [('ad14', 'Crença', 'Descrença nos medicamentos.', A)],
    24: [('ad10', 'Adesão', 'Evita tomar os medicamentos em público.', A)],
    25: [('ad13', 'Plantas medicinais', 'Pensa em se tratar com plantas medicinais por conta própria.', A)],
    26: [('ad10', 'Adesão', 'Interrompe o tratamento de vez em quando de propósito.', E)],
    29: [('re8', 'Medicamento não identificado', 'Sofre com efeitos adversos todos os dias.', E)],
    30: [('ad14', 'Conhecimento', 'Acha os medicamentos complexos e confusos.', A)],
    31: [('ad14', 'Conhecimento', 'Não sabe para que serve cada medicamento.', E)],
    32: [('ad14', 'Crença', 'Discorda da prescrição.', A)],
    35: [('ql3', 'Armazenamento', 'Leva os comprimidos na necessaire, fora das condições de conservação.', A)],
    36: [('ad1', 'Identificação', 'Diferencia os medicamentos pela aparência: risco de troca quando muda a marca.', A)],
    37: [('ad13', 'Automedicação', 'Compra e toma o que o balconista sugere.', E)],
    38: [('ad14', 'Crença', 'Acha que todos os medicamentos são tóxicos.', A)],
    40: [('ad14', 'Adesão', 'Pensa em suspender os medicamentos quando bebe.', E)],
    46: [('sp14', 'Leite', 'Quer tomar os medicamentos com leite: avaliar interação com alimento.', A)],
    47: [('ad13', 'Estoque em casa', 'Quer montar uma farmacinha caseira.', A)],
    48: [('ad6', 'Adesão', 'Parou os medicamentos por uma semana.', E)],
    49: [('ad14', 'Adesão', 'Quer trocar os medicamentos por terapias alternativas.', E)],
    50: [('ad3', 'Forma farmacêutica', 'Quer amassar os comprimidos e misturar com alimentos.', A)],
    51: [('ad14', 'Forma farmacêutica', 'Dificuldade com gotas.', A)],
    52: [('ad2', 'Deglutição', 'Dificuldade para tomar comprimidos.', A)],
    53: [('ad4', 'Horários', 'Toma todos os medicamentos juntos pela manhã para não esquecer.', E)],
    54: [('ad14', 'Conhecimento', 'Não sabe para que servem os medicamentos.', E)],
    55: [('ad14', 'Conhecimento', 'Não sabe dizer para que toma cada medicamento.', E)],
    56: [('ad14', 'Conhecimento', 'Confunde a finalidade dos medicamentos.', E)],
}

OUTROS = {
    0: [('sp3', 'Prevenção cardiovascular', 'Irmão com infarto aos 50 anos: avaliar risco cardiovascular.', A)],
    1: [('ql3', 'Armazenamento', 'Medicamentos no banheiro (umidade e calor).', E), ('ad13', 'Chá', 'Usa um chá "bom para tudo" sem saber qual planta é.', A)],
    7: [('ad13', 'Homeopatia', 'Usa homeopatia por conta própria.', A)],
    16: [('ql3', 'Armazenamento', 'Medicamentos na cozinha, sob sol.', E)],
    20: [('sp3', 'Vacinação', 'Cartão de vacinas desatualizado.', E)],
    24: [('mo1', 'Função renal', 'Relata problema renal: pedir creatinina e calcular a taxa de filtração glomerular para ajustar doses.', E)],
    35: [('mo1', 'Rastreamento', 'Transfusão há 15 anos: considerar rastreamento de hepatites B e C e de HIV.', A)],
    52: [('ql3', 'Armazenamento', 'Medicamentos na estante, sob sol.', E)],
    53: [('ql3', 'Armazenamento', 'Medicamentos no banheiro, debaixo da pia.', E)],
    54: [('ql3', 'Armazenamento', 'Medicamentos na cesta de frutas.', A)],
    55: [('ql3', 'Armazenamento', 'Medicamentos ao lado do forno (calor).', E)],
    57: [('ql3', 'Armazenamento', 'Medicamentos na geladeira sem indicação.', E)],
    58: [('ql3', 'Armazenamento', 'Comprimidos fora da embalagem, em frasco sobre a mesa.', E), ('ad1', 'Identificação', 'Sem embalagem, há risco de trocar os medicamentos.', A)],
}

# Etiquetas do perfil usadas nas regras cruzadas (conferidas manualmente nos perfis com hábitos descritos)
PERFIL_TAGS = {
    'fumante': [2, 4, 10, 12, 14, 18, 25, 38, 39, 42, 51, 55, 64, 74],
    'alcool': [2, 6, 12, 14, 24, 38, 42, 60, 62],
    'alcool_leve': [0, 4, 5, 10, 11, 39, 49, 58],
    'gestante': [3],
    'visao': [2],
    'motora': [9, 37, 44, 65, 1, 30],
}

# Queixa: conduta esperada (f = manejo na farmácia, e = encaminhar, u = encaminhar com urgência), motivo, cuidado
QUEIXA = {
    0: ('f', 'Insônia sem sinais de alarme: higiene do sono (tirar a TV do quarto, horários regulares) e revisão de medicamentos que tiram o sono.', 'Se persistir por mais de 3 meses apesar das medidas, encaminhar.'),
    1: ('f', 'Tinea pedis: antifúngico tópico, secar bem entre os dedos e trocar meias e calçados.', ''),
    2: ('f', 'Tosse seca alérgica, sem febre: afastar alérgenos do quarto; anti-histamínico se necessário.', 'Investigar se a tosse começou depois de um IECA.'),
    3: ('e', 'Tosse produtiva há 10 dias, escarro purulento, febre e piora: suspeita de infecção bacteriana.', ''),
    4: ('f', 'Acne leve: higiene, sabonete adequado e peróxido de benzoíla tópico.', 'Encaminhar se houver nódulos, cicatrizes ou falha do tratamento.'),
    5: ('f', 'Aftas: anestésico ou protetor tópico, evitar alimentos ácidos.', 'Encaminhar se durarem mais de 2 semanas.'),
    6: ('f', 'Azia após excesso alimentar: antiácido e orientação alimentar.', 'Encaminhar se houver sinais de alarme (perda de peso, disfagia, vômitos).'),
    7: ('f', 'Caspa: xampu com cetoconazol ou piritionato de zinco.', ''),
    8: ('f', 'Cólica após excesso de fibra com pouca água: hidratação e antiespasmódico.', ''),
    9: ('f', 'Congestão nasal após resfriado: lavagem com soro fisiológico; descongestionante tópico por no máximo 3 dias.', 'Evitar descongestionante oral em quem tem hipertensão.'),
    10: ('e', 'Obstrução há 5 dias com dor intensa ao redor dos olhos, inédita: suspeita de sinusite bacteriana.', ''),
    11: ('f', 'Constipação recente: água, fibras, atividade física; laxante formador de bolo se preciso.', ''),
    12: ('e', 'Constipação com dor intensa, sem resposta a fibras e lactulose.', ''),
    13: ('f', 'Corte superficial: limpar com água e sabão, antisséptico e curativo.', 'Conferir a vacina antitetânica.'),
    14: ('f', 'Dermatite atópica leve: hidratação da pele com emolientes e banhos mornos e curtos.', 'Encaminhar se houver infecção ou falha das medidas.'),
    15: ('f', 'Dermatite de contato pelo desodorante: suspender o produto, compressas frias e hidrocortisona tópica.', ''),
    16: ('f', 'Dermatite seborreica leve: xampu ou creme com cetoconazol.', ''),
    17: ('u', 'Diarreia com desidratação grave (olhos fundos, sem urinar, pele seca): atendimento imediato.', 'Suspender temporariamente metformina, diuréticos, IECA, BRA e inibidores de SGLT2 durante a desidratação, conforme orientação médica.'),
    18: ('f', 'Diarreia aguda sem desidratação: soro de reidratação oral e dieta leve.', 'Encaminhar se houver sangue nas fezes, febre alta ou sinais de desidratação.'),
    19: ('e', 'Ardência ao urinar: suspeita de infecção urinária, que exige avaliação e, em geral, antibiótico.', 'Homens, gestantes e pessoas com diabetes exigem avaliação médica.'),
    20: ('f', 'Dor no ombro por esforço repetitivo: repouso relativo, compressa e analgésico.', ''),
    21: ('f', 'Cefaleia com fotofobia e fonofobia desencadeada por alimento, já conhecida: analgésico simples e evitar o gatilho.', 'Encaminhar se a frequência aumentar.'),
    22: ('u', 'Cefaleia súbita, "a pior da vida": sinal de alarme para hemorragia cerebral.', ''),
    23: ('e', 'Dor de dente: encaminhar ao cirurgião-dentista; analgésico só como alívio temporário.', ''),
    24: ('f', 'Dor de garganta sem placas, há 2 dias: pastilhas, gargarejo e analgésico.', 'Encaminhar se houver febre alta, placas ou piora.'),
    25: ('f', 'Lombalgia mecânica sem sinais de alarme: calor local, alongamento e analgésico.', ''),
    26: ('e', 'Febre, dor no corpo e manchas há 5 dias: suspeita de arbovirose (dengue).', 'Não usar AAS nem anti-inflamatórios.'),
    27: ('f', 'Dor muscular por mau jeito: calor local e analgésico.', ''),
    28: ('f', 'Náusea após refeição gordurosa: refeições leves e fracionadas.', ''),
    29: ('f', 'Escabiose: permetrina loção, tratar contactantes e lavar roupas de cama.', ''),
    30: ('f', 'Febre baixa (37,8 °C) com quadro gripal leve: antitérmico, hidratação e observação.', 'Encaminhar se a febre passar de 3 dias ou surgirem sinais de alarme.'),
    31: ('e', 'Febre alta intermitente com calafrios e prostração: precisa de avaliação médica.', ''),
    32: ('f', 'Gases: simeticona e orientação alimentar.', ''),
    33: ('e', 'Fraqueza com perda de peso e falta de apetite: investigar a causa.', ''),
    34: ('f', 'Hematoma pequeno: compressa fria nas primeiras 24 horas; heparinoide tópico.', 'Atenção em quem usa anticoagulante ou antiagregante.'),
    35: ('f', 'Insônia: higiene do sono e revisão dos medicamentos que podem causar insônia.', ''),
    36: ('f', 'Meteorismo: simeticona e orientação alimentar.', ''),
    37: ('f', 'Onicomicose leve (1/4 de uma unha): esmalte antifúngico.', ''),
    38: ('f', 'Pitiríase versicolor: antifúngico tópico (xampu ou loção) no corpo.', ''),
    39: ('f', 'Picadas de mosquito com reação local: compressa fria e anti-histamínico.', ''),
    40: ('f', 'Pediculose: permetrina e pente fino; tratar contactantes.', ''),
    41: ('e', 'Queda de cabelo há 3 meses sem causa local: investigar causas (tireoide, anemia, estresse).', ''),
    42: ('f', 'Queimadura leve e pequena: água corrente fria e cobertura limpa.', ''),
    43: ('u', 'Picada de aranha: identificar a espécie e procurar atendimento (pode exigir soro).', ''),
    44: ('f', 'Resfriado: hidratação, soro nasal, analgésico e antitérmico se necessário.', 'Evitar descongestionante oral em quem tem hipertensão.'),
    45: ('f', 'Síndrome gripal: repouso, hidratação, antitérmico.', 'Encaminhar quem tem fator de risco (60 anos ou mais, gestação, doença crônica) para avaliar antiviral.'),
    46: ('f', 'Rinite alérgica: afastar o alérgeno (tapete), lavagem nasal e anti-histamínico.', ''),
    47: ('e', 'Rosácea: retomar o tratamento com o dermatologista.', ''),
    48: ('f', 'Olho seco: lágrima artificial sem conservantes.', 'Revisar medicamentos que secam os olhos (anticolinérgicos).'),
    49: ('f', 'Hemorroidas: fibras, água, banho de assento e pomada.', 'Sangramento retal em quem tem 50 anos ou mais exige avaliação médica.'),
    50: ('f', 'Insuficiência venosa leve: elevar as pernas, meias de compressão.', 'Revisar medicamentos que causam edema (anlodipino, pioglitazona).'),
    51: ('f', 'Tinea corporis: antifúngico tópico.', ''),
    52: ('f', 'Torcicolo: calor local e analgésico.', ''),
    53: ('e', 'Onicomicose extensa (unha inteira): exige tratamento sistêmico.', ''),
}


def main():
    s = open(os.path.join(RAIZ, 'assets/js/dados.js'), encoding='utf-8').read()
    D = json.loads(s[s.index('{'):s.rindex('}') + 1])
    import blocos_novos as BN
    n_sit = len(D['situacao']) - len(BN.NOVAS_SITUACOES); n_out = len(D['outros']) - len(BN.NOVOS_OUTROS); n_per = len(D['perfil']) - len(BN.NOVOS_PERFIS)
    for j, its in enumerate(BN.NOVAS_SITUACOES_GAB):
        if its: SITUACAO[n_sit + j] = (D['situacao'][n_sit + j]['t'][:20], its)
    for j, its in enumerate(BN.NOVOS_OUTROS_GAB):
        if its: OUTROS[n_out + j] = its
    for j, x in enumerate(BN.NOVOS_PERFIS):
        for tg in x.get('tags', []): PERFIL_TAGS.setdefault(tg, []).append(n_per + j)
    sit = {}
    for i, (chave, itens) in SITUACAO.items():
        assert chave in D['situacao'][i]['t'], (i, chave)
        sit[i] = itens
    assert len(QUEIXA) == len(D['queixa'])
    for i in EXPERIENCIA: assert i < len(D['experiencia'])
    for i in OUTROS: assert i < len(D['outros'])
    cods = {c for _, _, its in GRUPOS for c, _ in its}
    for blk in (sit, EXPERIENCIA, OUTROS):
        for its in blk.values():
            for c, *_ in its: assert c in cods, c
    def comp(its): return [[c, a, e, 1 if ess else 0] for c, a, e, ess in its]
    out = {
        'fonte': 'Ficha "Problemas da farmacoterapia": desenvolvida pela Profa. Dra. Thaís Teles de Souza (UFPB) e adaptada pelo Prof. Dr. Wallace Entringer Bottacin (UFPE).',
        'grupos': [[g, n, [[c, t] for c, t in its]] for g, n, its in GRUPOS],
        'interv': [[c, t] for c, t in INTERV], 'aceitas': ACEITAS,
        'situacao': {str(k): comp(v) for k, v in sit.items()},
        'experiencia': {str(k): comp(v) for k, v in EXPERIENCIA.items()},
        'outros': {str(k): comp(v) for k, v in OUTROS.items()},
        'perfil': PERFIL_TAGS,
        'queixa': {str(k): list(v) for k, v in QUEIXA.items()},
    }
    open(os.path.join(RAIZ, 'assets/js/gabarito.js'), 'w', encoding='utf-8').write(
        '/* Gerado por tools/gen_gabarito.py. Não edite à mão. */\nwindow.GP_GAB = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
    nome = {c: t for _, _, its in GRUPOS for c, t in its}
    L = ['# Gabarito didático dos problemas da farmacoterapia', '', out['fonte'], '',
         'Gerado por `tools/gen_gabarito.py`. **E** = essencial (conta para a nota); **A** = aceito (vale pontos extras). Estas são as anotações próprias de cada trecho. As regras que cruzam blocos (função renal, idade, sexo, gestação, peso, álcool, alergias, interações, metas e reações adversas sugeridas pela queixa) são do motor de regras e estão documentadas em `docs/matriz-de-cruzamentos.md`.', '']
    for tit, bloco, campo in (('Situação clínica', sit, 'situacao'), ('Experiência com a medicação', EXPERIENCIA, 'experiencia'), ('Outras informações', OUTROS, 'outros')):
        L += [f'## {tit}', '', '| Trecho | PF | Alvo | Justificativa | Peso |', '|---|---|---|---|---|']
        for i, its in sorted(bloco.items()):
            trecho = D[campo][i]['t'].split('\n')[0][:60].replace('|', '/')
            for c, a, e, ess in its:
                L.append(f'| {i}: {trecho} | {c} · {nome[c]} | {a} | {e} | {"E" if ess else "A"} |')
        L.append('')
    L += ['## Queixas', '', '| Trecho | Conduta | Motivo | Cuidado |', '|---|---|---|---|']
    rot = {'f': 'manejo na farmácia', 'e': 'encaminhar', 'u': 'encaminhar com urgência'}
    for i, (c, m, cu) in sorted(QUEIXA.items()):
        L.append(f'| {i}: {D["queixa"][i]["t"][:60]} | {rot[c]} | {m} | {cu} |')
    os.makedirs(os.path.join(RAIZ, 'docs'), exist_ok=True)
    open(os.path.join(RAIZ, 'docs/gabarito.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    n = sum(len(v) for v in sit.values()) + sum(len(v) for v in EXPERIENCIA.values()) + sum(len(v) for v in OUTROS.values())
    print('anotações:', n, '· queixas:', len(QUEIXA))


if __name__ == '__main__':
    main()
