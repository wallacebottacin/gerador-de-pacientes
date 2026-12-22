# Matriz de cruzamentos do Gerador de Pacientes

Gerada por `tools/gen_conhecimento.py` a partir de `tools/conhecimento.py`. É o documento para validação clínica das regras do motor.

## Como o motor funciona

Cada bloco do caso publica **fatos**: o perfil publica idade, sexo, peso, altura, hábitos, gestação e fragilidade; a situação clínica publica condições, exames e a lista estruturada de medicamentos (dose, posologia prescrita, o que a pessoa realmente toma, automedicação, liberação prolongada); a queixa publica sintomas; a experiência e as outras informações publicam fatos como alergias, relatos de problema renal, quedas, contracepção, exames trazidos e medicamentos ou fitoterápicos usados por conta própria.

Cada medicamento traz um **contrato**: análises já previstas que só disparam quando algum outro bloco fornece o fato que as ativa. O motor também calcula fatos derivados:

- **TFG estimada** pela equação CKD-EPI 2021 (creatinina da situação ou das outras informações + idade e sexo do perfil). Hemodiálise relatada assume TFG abaixo de 15.
- **Depuração de creatinina** por Cockcroft-Gault (usa também o peso do perfil).
- **Idade fértil** (mulher de 15 a 49 anos não gestante) e **fragilidade** (acamado, quedas, demência ou 80 anos ou mais com limitação motora).
- **Metas individuais**: PA abaixo de 130/80 mmHg para todos os hipertensos, individualizada (até 140/90) em pessoa frágil ou com 80 anos ou mais (HAS 2025); HbA1c abaixo de 7% no adulto, 7,5% na pessoa idosa robusta e 8% na frágil ou com TFG abaixo de 45 (SBD 2025); LDL conforme a categoria de risco da Diretriz de Dislipidemias 2025 (baixo < 115, intermediário < 100, alto < 70, muito alto < 50, extremo < 40 mg/dL).
- **Risco cardiovascular** pelos critérios clínicos da diretriz de 2025 (o motor não calcula o escore PREVENT): doença aterosclerótica = muito alto, e extremo se houver 2 ou mais condições de alto risco; diabetes com doença renal, albuminúria ou LDL ≥ 190 = muito alto; diabetes em homem a partir de 50 ou mulher a partir de 56 anos, DRC ou LDL ≥ 190 = alto; hipertensão, tabagismo ou 55 anos ou mais = intermediário.
- **CHA₂DS₂-VA** na fibrilação atrial, **carga anticolinérgica** (escala ACB), número de sedativos e de medicamentos que prolongam o QT.

**E** = essencial (conta para a nota); **A** = aceito (vale pontos extras). A coluna "Blocos" mostra de onde vêm os fatos que disparam a regra, além da própria situação clínica.

## 1. Contratos dos medicamentos

### AAS

Classes: aas

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sem doença arterial coronariana nem AVC prévio nem doença arterial periférica e idade ≥ 70 | Perfil, Situação | sp11 · Medicamento sem indicação clínica | E | AAS para prevenção primária em pessoa com [idade] anos: risco de sangramento supera o benefício. | Critérios de Beers da AGS, 2023 |
| sem doença arterial coronariana nem AVC prévio nem doença arterial periférica | Situação | sp11 · Medicamento sem indicação clínica | A | AAS sem doença aterosclerótica estabelecida: prevenção primária não é recomendada de rotina. | Diretriz Brasileira de Dislipidemias e Prevenção da Aterosclerose 2025 (SBC) |
| dose diária > 100 e doença arterial coronariana ou AVC prévio | Situação/Outros | sp5 · Medicamento prescrito em sobredose | A | AAS acima de 100 mg/dia não aumenta a proteção e eleva o sangramento. | Bula aprovada pela Anvisa |
| sintoma: sangramento e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Sangramento pode estar relacionado ao AAS. | Bula aprovada pela Anvisa |
| sintoma: dispepsia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A azia pode ser efeito gastrolesivo do AAS. | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo frequente ou excessivo de álcool com AAS: aumenta o risco de sangramento gastrointestinal. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com AAS: aumenta o risco de sangramento gastrointestinal. Orientar. | Bula aprovada pela Anvisa |

### Acarbose

Classes: acarbose

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: flatulencia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Gases e distensão são efeito esperado da Acarbose; começar com dose baixa e aumentar aos poucos. | Bula aprovada pela Anvisa |
| TFG < 25 | Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Acarbose com TFG [tfg]: não recomendada. | Bula aprovada pela Anvisa |

### Alendronato de sódio

Classes: bisfosfonato

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 35 | Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Alendronato de sódio com TFG [tfg]: não recomendado. | Diretrizes brasileiras para osteoporose (ABRASSO, FEBRASGO) |
| alendronato errado | Experiência/Outros/Perfil | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | E | Alendronato de sódio precisa ser tomado em jejum, com um copo cheio de água, e a pessoa deve ficar em pé por 30 minutos. | Diretrizes brasileiras para osteoporose (ABRASSO, FEBRASGO) |
| sintoma: dispepsia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Azia ou dor ao engolir podem ser esofagite pelo Alendronato de sódio. | Bula aprovada pela Anvisa |
| acamado | Experiência/Outros/Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Alendronato de sódio em pessoa acamada: não consegue ficar 30 minutos em pé (risco de esofagite). | Diretrizes brasileiras para osteoporose (ABRASSO, FEBRASGO) |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Alendronato de sódio na gestação: não usar na gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Alfametildopa

Classes: central

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp16 · Alternativa terapêutica mais segura | A | Alfametildopa em pessoa com [idade] anos: evitar como anti-hipertensivo de rotina: sedação, bradicardia e hipotensão ortostática (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| hipertensão e não gestante | Perfil, Situação/Outros | sp15 · Alternativa terapêutica mais efetiva | E | Alfametildopa é reservada à gestação; fora dela, há opções mais efetivas e mais bem toleradas. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo frequente ou excessivo de álcool com Alfametildopa: soma sedação. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Alfametildopa: soma sedação. Orientar. | Bula aprovada pela Anvisa |

### Alopurinol

Classes: hipouricemiante

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 30 e dose diária > 200 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | A | Alopurinol [dose] mg/dia com TFG [tfg]: começar com dose baixa e ajustar devagar (risco de hipersensibilidade). | Recomendações da Sociedade Brasileira de Reumatologia para gota |
| ácido úrico > 6 | Situação/Outros | re2 · Tratamento não efetivo sem causa definida | A | Ácido úrico de [acido_urico] mg/dL acima da meta (abaixo de 6) com Alopurinol: dose pode ser aumentada gradualmente se a função renal permitir. | Recomendações da Sociedade Brasileira de Reumatologia para gota |
| sintoma: rash e medicamento em uso | Queixa/Outros | re4 · Reação alérgica ou idiossincrática (tipo B) | E | Manchas na pele com Alopurinol: suspender e procurar atendimento (risco de reação grave). | Bula aprovada pela Anvisa |

### Amiodarona

Classes: amiodarona

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sem TSH recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | E | Amiodarona exige TSH, enzimas hepáticas e avaliação pulmonar periódicos. | Diretrizes de fibrilação atrial (SBC e ESC 2024) |
| TSH > 4.5 | Situação/Outros | re5 · Reação por exposição crônica (tipo C) | E | TSH elevado em uso de Amiodarona: hipotireoidismo induzido. | Diretrizes de fibrilação atrial (SBC e ESC 2024) |

### Amitriptilina

Classes: tca · ACB 3

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Amitriptilina em pessoa com [idade] anos: tricíclico fortemente anticolinérgico e sedativo (confusão, constipação, hipotensão ortostática e quedas) (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| doença arterial coronariana ou insuficiência cardíaca ou fibrilação atrial | Situação/Outros | sp16 · Alternativa terapêutica mais segura | E | Amitriptilina é cardiotóxica (arritmias) em quem tem doença cardíaca. | Critérios STOPP/START, versão 3 (2023) |
| hiperplasia prostática | Situação/Outros | sp16 · Alternativa terapêutica mais segura | E | Amitriptilina causa retenção urinária na hiperplasia prostática. | Critérios STOPP/START, versão 3 (2023) |
| glaucoma fechado | Experiência/Outros/Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Amitriptilina pode precipitar crise de glaucoma de ângulo fechado. | Bula aprovada pela Anvisa |
| sintoma: boca_seca e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Boca e olhos secos são efeitos anticolinérgicos da Amitriptilina. | Bula aprovada pela Anvisa |
| sintoma: constipacao e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A constipação pode ser efeito anticolinérgico da Amitriptilina. | Bula aprovada pela Anvisa |
| sintoma: tontura e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Tontura ao levantar pode ser hipotensão ortostática pela Amitriptilina. | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Amitriptilina: soma sedação e risco de quedas. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Amitriptilina: soma sedação e risco de quedas. Orientar. | Bula aprovada pela Anvisa |

### Amoxicilina

Classes: betalactamico

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| alergia a betalactamico | Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Alergia a penicilina ou betalactâmico e uso de Amoxicilina. | Bula aprovada pela Anvisa |

### Anlodipino

Classes: bcc_dhp

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: edema e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | O inchaço nos tornozelos é efeito comum do Anlodipino, dose-dependente. Associar IECA/BRA ou reduzir a dose. | Bula aprovada pela Anvisa |
| sintoma: cefaleia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Dor de cabeça e rubor podem ser efeito vasodilatador do Anlodipino. | Bula aprovada pela Anvisa |

### Atenolol

Classes: bb

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| hipertensão e sem doença arterial coronariana nem insuficiência cardíaca nem fibrilação atrial | Situação, Situação/Outros | sp15 · Alternativa terapêutica mais efetiva | A | Atenolol isolado não é primeira linha na hipertensão sem indicação específica (IECA/BRA, BCC ou tiazídico são preferidos). | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| TFG < 30 e dose diária > 50 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | A | Atenolol é eliminado pelos rins: com TFG [tfg], a dose máxima é 50 mg/dia. | Bula aprovada pela Anvisa |
| frequência cardíaca < 55 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Frequência cardíaca de [fc] bpm com Atenolol: bradicardia. | Bula aprovada pela Anvisa |
| sintoma: bradicardia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Cansaço e pulso lento podem ser bradicardia pelo Atenolol. | Bula aprovada pela Anvisa |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Atenolol na gestação: o atenolol está associado a restrição de crescimento fetal; não é a escolha na gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Atorvastatina

Classes: estatina

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Atorvastatina na gestação: estatinas devem ser suspensas na gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp18 · Outros problemas de seleção e prescrição | A | Atorvastatina em mulher em idade fértil sem método contraceptivo informado: estatinas devem ser suspensas se houver gestação; orientar contracepção. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sintoma: mialgia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Dor muscular pode ser miopatia associada à Atorvastatina. Avaliar intensidade e dosar CK se for importante. | Bula aprovada pela Anvisa |
| TFG < 30 e dose diária > 20 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | A | Atorvastatina [dose] mg/dia com TFG [tfg]: rever dose na DRC avançada. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |

### Beclometasona

Classes: ics

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sem enxagua boca | Situação | ad14 · Outros problemas de administração e adesão | A | Orientar enxaguar a boca após o corticoide inalatório (Beclometasona) para evitar candidíase oral. | GINA 2025 (asma) |
| sintoma: rouquidao e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Rouquidão ou sapinho podem ser efeito local do corticoide inalatório. | Bula aprovada pela Anvisa |

### Bisoprolol

Classes: bb

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| dose diária > 10 | Situação | sp5 · Medicamento prescrito em sobredose | E | Bisoprolol [dose] mg/dia ultrapassa a dose máxima de 10 mg/dia. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| frequência cardíaca < 55 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Frequência cardíaca de [fc] bpm com Bisoprolol. | Bula aprovada pela Anvisa |

### Bupropiona

Classes: ndri

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| convulsao | Experiência/Outros/Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Bupropiona reduz o limiar convulsivo e é contraindicada com história de convulsão. | Bula aprovada pela Anvisa |
| epilepsia | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Bupropiona é contraindicada na epilepsia. | Bula aprovada pela Anvisa |
| sintoma: insonia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | A Bupropiona causa insônia; a segunda dose não deve ser tomada à noite. | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Bupropiona: reduz o limiar convulsivo. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Bupropiona: reduz o limiar convulsivo. Orientar. | Bula aprovada pela Anvisa |

### Captopril

Classes: ieca

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Captopril na gestação: IECA e BRA são contraindicados (toxicidade fetal no 2º e 3º trimestres). Substituir. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp18 · Outros problemas de seleção e prescrição | A | Captopril em mulher em idade fértil sem método contraceptivo informado: IECA e BRA são fetotóxicos. Confirmar método contraceptivo e planejar troca se houver desejo de gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| potássio > 5.5 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Potássio de [k] mEq/L com Captopril: hiperpotassemia. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| sem creatinina recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Uso de Captopril sem creatinina e potássio recentes: solicitar. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| hipertensão ou insuficiência cardíaca | Situação/Outros | sp17 · Alternativa terapêutica mais custo-efetiva | A | Captopril precisa de 2 a 3 tomadas por dia; enalapril ou losartana facilitam a adesão. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| sintoma: tosse e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Tosse seca persistente é efeito clássico do Captopril (IECA). Trocar por um BRA. | Bula aprovada pela Anvisa |

### Carbamazepina

Classes: anticonv_indutor

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sódio < 135 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Sódio baixo ([na] mEq/L) com Carbamazepina. | Bula aprovada pela Anvisa |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Carbamazepina na gestação: teratogênica (defeitos do tubo neural); planejar com o neurologista e suplementar ácido fólico. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Carbamazepina em mulher em idade fértil sem método contraceptivo informado: é teratogênica e reduz o efeito dos contraceptivos hormonais. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| idade ≥ 65 | Perfil | mo1 · Necessidade de exame laboratorial | A | Carbamazepina em pessoa idosa: dosar sódio periodicamente. | Critérios de Beers da AGS, 2023 |

### Carbonato de cálcio + colecalciferol

Classes: calcio

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: constipacao e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | O cálcio pode causar constipação. | Bula aprovada pela Anvisa |

### Carbonato de lítio

Classes: litio

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sem litemia recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | E | Carbonato de lítio exige litemia, creatinina e TSH periódicos. | Diretrizes de transtorno bipolar (CANMAT/ISBD) |
| litemia > 1.2 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Litemia de [litemia] mEq/L acima da faixa de manutenção: risco de intoxicação. | Diretrizes de transtorno bipolar (CANMAT/ISBD) |
| TFG < 60 | Situação/Outros + Perfil | mo1 · Necessidade de exame laboratorial | E | Carbonato de lítio com TFG [tfg]: risco de acúmulo e de piora renal; monitorar de perto. | Diretrizes de transtorno bipolar (CANMAT/ISBD) |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Carbonato de lítio na gestação: associado a malformação cardíaca (anomalia de Ebstein); planejamento com o psiquiatra. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sintoma: tremor e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Tremor pode indicar nível alto de Carbonato de lítio. | Bula aprovada pela Anvisa |
| sintoma: diarreia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Diarreia e vômitos com Carbonato de lítio aumentam o risco de intoxicação: dosar a litemia. | Bula aprovada pela Anvisa |

### Carvedilol

Classes: bb_ns

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| asma | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Carvedilol é betabloqueador não seletivo: contraindicado na asma (broncoespasmo). | GINA 2025 (asma) |
| frequência cardíaca < 55 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Frequência cardíaca de [fc] bpm com Carvedilol: bradicardia. | Bula aprovada pela Anvisa |
| sintoma: tontura e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Tontura ao levantar pode ser hipotensão ortostática pelo Carvedilol (bloqueio alfa). | Bula aprovada pela Anvisa |

### Ciprofloxacino

Classes: quinolona

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 60 e em uso de corticoide | Perfil, Situação/Outros | sp16 · Alternativa terapêutica mais segura | E | Ciprofloxacino com corticoide em pessoa idosa: risco de ruptura de tendão. | Critérios de Beers da AGS, 2023 |
| em uso de calcio ou ferro | Situação/Outros | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | E | Ciprofloxacino perde absorção com cálcio ou ferro: separar as tomadas. | Bula aprovada pela Anvisa |

### Citalopram

Classes: isrs

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 60 e dose diária > 20 | Perfil | sp5 · Medicamento prescrito em sobredose | E | Citalopram acima de 20 mg/dia a partir de 60 anos: risco de prolongamento do QT. | Bula aprovada pela Anvisa |
| sódio < 135 e idade ≥ 65 | Perfil, Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Hiponatremia em pessoa idosa com Citalopram. | Critérios de Beers da AGS, 2023 |

### Claritromicina

Classes: macrolideo

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| em uso de sinvastatina ou atorvastatina | Situação/Outros | sp13 · Interação medicamento-medicamento | E | Claritromicina inibe o CYP3A4 e eleva a estatina: risco de rabdomiólise. Suspender a estatina durante o antibiótico. | Bases de interação (Micromedex, Lexicomp) e bula |
| alergia a macrolideo | Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Alergia a macrolídeo e uso de Claritromicina. | Bula aprovada pela Anvisa |

### Clonazepam

Classes: bdz

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Clonazepam em pessoa com [idade] anos: benzodiazepínicos aumentam quedas, fraturas, confusão e acidentes (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| (quedas ou fragilidade) | Experiência/Outros/Perfil, Perfil/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Clonazepam em quem tem quedas ou fragilidade: risco alto de nova queda e fratura. | Critérios STOPP/START, versão 3 (2023) |
| DPOC | Situação/Outros | sp16 · Alternativa terapêutica mais segura | A | Clonazepam na DPOC: depressão respiratória. | Critérios STOPP/START, versão 3 (2023) |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Clonazepam na gestação: benzodiazepínicos no fim da gestação causam síndrome do bebê hipotônico e abstinência neonatal. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sintoma: sonolencia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A sonolência ou o esquecimento podem ser efeito do Clonazepam. | Bula aprovada pela Anvisa |
| sintoma: queda e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | A queda pode ter relação com o Clonazepam (sedação, lentidão de reflexos). | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Clonazepam: soma sedação, risco de queda e depressão respiratória. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Clonazepam: soma sedação, risco de queda e depressão respiratória. Orientar. | Bula aprovada pela Anvisa |

### Clonidina

Classes: central

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp16 · Alternativa terapêutica mais segura | A | Clonidina em pessoa com [idade] anos: evitar como anti-hipertensivo de rotina: sedação, bradicardia e hipotensão ortostática (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| hipertensão | Situação/Outros | sp15 · Alternativa terapêutica mais efetiva | A | Clonidina não é primeira linha; reservar para hipertensão resistente. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| esquece | Experiência/Outros/Perfil | ad8 · Redução abrupta de dose | E | Esquecer doses de Clonidina causa hipertensão de rebote. | Bula aprovada pela Anvisa |
| sintoma: constipacao e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A constipação e a boca seca podem ser efeito da Clonidina. | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo frequente ou excessivo de álcool com Clonidina: soma sedação. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Clonidina: soma sedação. Orientar. | Bula aprovada pela Anvisa |

### Clopidogrel

Classes: antiplaq

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: sangramento e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Sangramento pode estar relacionado ao Clopidogrel. | Bula aprovada pela Anvisa |

### Clortalidona

Classes: tiazidico

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gota | Situação/Outros | sp16 · Alternativa terapêutica mais segura | E | Clortalidona aumenta o ácido úrico e precipita crises de gota. | Recomendações da Sociedade Brasileira de Reumatologia para gota |
| sódio < 135 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Sódio baixo ([na] mEq/L) com Clortalidona. | Bula aprovada pela Anvisa |
| sem potássio recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Uso de Clortalidona sem potássio e sódio recentes: solicitar. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Clortalidona na gestação: diuréticos não são usados para tratar hipertensão na gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Codeína

Classes: opioide

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: constipacao e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A constipação é efeito esperado do opioide (Codeína). | Bula aprovada pela Anvisa |

### Colchicina

Classes: colchicina

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 30 e dose diária > 0.5 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | E | Colchicina com TFG [tfg]: reduzir a dose (toxicidade neuromuscular). | Recomendações da Sociedade Brasileira de Reumatologia para gota |
| dose diária > 1.5 | Situação | sp5 · Medicamento prescrito em sobredose | E | Colchicina acima de 1,5 mg/dia em uso contínuo. | Recomendações da Sociedade Brasileira de Reumatologia para gota |
| sintoma: diarreia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | A diarreia é o primeiro sinal de toxicidade da Colchicina. | Bula aprovada pela Anvisa |

### Contraceptivo oral combinado

Classes: contraceptivo

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| fumante e idade ≥ 35 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Contraceptivo oral combinado em fumante com 35 anos ou mais: risco alto de trombose e infarto (critério 4 da OMS). | Critérios médicos de elegibilidade para uso de contraceptivos (OMS) |
| enxaqueca aura | Experiência/Outros/Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Contraceptivo oral combinado com enxaqueca com aura: risco de AVC. | Critérios médicos de elegibilidade para uso de contraceptivos (OMS) |
| PA sistólica > 159 | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Contraceptivo oral combinado com PA de [pas] mmHg ou mais: contraindicado. | Critérios médicos de elegibilidade para uso de contraceptivos (OMS) |

### Dapagliflozina

Classes: isglt2

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 20 e medicamento em uso | Situação/Outros + Perfil | mo1 · Necessidade de exame laboratorial | A | Dapagliflozina com TFG [tfg]: não iniciar abaixo de 20, mas pode ser mantido até a diálise se já estava em uso. Acompanhar com o nefrologista. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| TFG < 45 e TFG ≥ 20 e diabetes tipo 2 e sem insuficiência cardíaca | Situação, Situação/Outros, Situação/Outros + Perfil | mo2 · Necessidade de monitoramento não laboratorial | A | Dapagliflozina com TFG [tfg]: o efeito sobre a glicemia diminui, mas a proteção renal e cardíaca continua. Pode ser preciso outro antidiabético para a HbA1c. | Diretriz da SBD 2026: doença renal do diabetes |
| diabetes tipo 1 | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Dapagliflozina no diabetes tipo 1 (fora de indicação aprovada no SUS): risco de cetoacidose euglicêmica. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| idade ≥ 75 e sem hidratacao ok | Perfil | mo2 · Necessidade de monitoramento não laboratorial | A | Dapagliflozina em pessoa com [idade] anos: orientar hidratação e ficar atento a tontura e infecção urinária. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| sintoma: itu e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A infecção urinária pode estar relacionada ao Dapagliflozina (glicosúria). | Bula aprovada pela Anvisa |
| sintoma: candidiase e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A candidíase genital é efeito conhecido do Dapagliflozina. | Bula aprovada pela Anvisa |
| sintoma: desidratacao e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Com desidratação, o Dapagliflozina deve ser suspenso temporariamente (risco de cetoacidose e de lesão renal). | Bula aprovada pela Anvisa |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Dapagliflozina na gestação: não recomendado na gestação; a insulina é a escolha. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Dexclorfeniramina

Classes: antihist1 · ACB 3

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Dexclorfeniramina em pessoa com [idade] anos: anti-histamínico de primeira geração, fortemente anticolinérgico (confusão, constipação, retenção urinária, quedas) (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| glaucoma fechado | Experiência/Outros/Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Dexclorfeniramina pode precipitar crise de glaucoma de ângulo fechado. | Bula aprovada pela Anvisa |
| hiperplasia prostática | Situação/Outros | sp16 · Alternativa terapêutica mais segura | E | Dexclorfeniramina pode causar retenção urinária na hiperplasia prostática. | Critérios de Beers da AGS, 2023 |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Dexclorfeniramina: soma sedação. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Dexclorfeniramina: soma sedação. Orientar. | Bula aprovada pela Anvisa |

### Diazepam

Classes: bdz

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Diazepam em pessoa com [idade] anos: benzodiazepínicos aumentam quedas, fraturas, confusão e acidentes (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| (quedas ou fragilidade) | Experiência/Outros/Perfil, Perfil/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Diazepam em quem tem quedas ou fragilidade: risco alto de nova queda e fratura. | Critérios STOPP/START, versão 3 (2023) |
| DPOC | Situação/Outros | sp16 · Alternativa terapêutica mais segura | A | Diazepam na DPOC: depressão respiratória. | Critérios STOPP/START, versão 3 (2023) |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Diazepam na gestação: benzodiazepínicos no fim da gestação causam síndrome do bebê hipotônico e abstinência neonatal. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sintoma: sonolencia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A sonolência ou o esquecimento podem ser efeito do Diazepam. | Bula aprovada pela Anvisa |
| sintoma: queda e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | A queda pode ter relação com o Diazepam (sedação, lentidão de reflexos). | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Diazepam: soma sedação, risco de queda e depressão respiratória. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Diazepam: soma sedação, risco de queda e depressão respiratória. Orientar. | Bula aprovada pela Anvisa |
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Diazepam em pessoa com [idade] anos: benzodiazepínico de meia-vida longa, que se acumula na pessoa idosa (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |

### Diclofenaco

Classes: aine

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| (TFG < 30 ou drc relato) | Experiência/Outros/Perfil, Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Diclofenaco com função renal reduzida (TFG [tfg]) ou problema renal relatado: risco de lesão renal aguda. Evitar. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| TFG < 60 e TFG ≥ 30 | Situação/Outros + Perfil | sp16 · Alternativa terapêutica mais segura | A | Diclofenaco com TFG [tfg]: usar o menor tempo possível ou preferir alternativa (paracetamol, dipirona, tópico). | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| insuficiência cardíaca | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Diclofenaco na insuficiência cardíaca: retém sódio e água e descompensa a IC. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| alergia a aine | Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Alergia relatada a anti-inflamatórios e uso de Diclofenaco. | Bula aprovada pela Anvisa |
| asma e alergia a aine | Outros, Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Asma com reação a anti-inflamatório: risco de broncoespasmo grave com Diclofenaco. | GINA 2025 (asma) |
| doença arterial coronariana | Situação/Outros | sp16 · Alternativa terapêutica mais segura | A | Diclofenaco aumenta o risco cardiovascular em quem já teve infarto. | Critérios de Beers da AGS, 2023 |
| hipertensão e PA sistólica > 129 | Situação/Outros | sp16 · Alternativa terapêutica mais segura | A | Diclofenaco eleva a pressão e reduz o efeito dos anti-hipertensivos; a PA está acima da meta. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| idade ≥ 65 e sem ibp | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Diclofenaco de uso contínuo em pessoa com [idade] anos, sem gastroproteção: risco de sangramento digestivo e de lesão renal. | Critérios de Beers da AGS, 2023 |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Diclofenaco na gestação: evitar, sobretudo a partir de 20 semanas (oligoâmnio, fechamento do ducto arterial). | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sintoma: dispepsia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A azia ou a dor no estômago pode ser efeito do Diclofenaco. | Bula aprovada pela Anvisa |
| sintoma: edema e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | O inchaço pode ser retenção de sódio e água causada pelo Diclofenaco. | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Diclofenaco: aumenta o risco de sangramento gastrointestinal. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Diclofenaco: aumenta o risco de sangramento gastrointestinal. Orientar. | Bula aprovada pela Anvisa |
| doença arterial coronariana ou AVC prévio ou insuficiência cardíaca | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Diclofenaco é contraindicado em doença cardiovascular estabelecida. | Bula aprovada pela Anvisa |

### Digoxina

Classes: digitalico

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| digoxina sérica > 0.9 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Digoxina sérica de [digoxina] ng/mL acima da faixa recomendada na IC (0,5 a 0,9). | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| TFG < 50 e dose diária > 0.125 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | E | Digoxina [dose] mg/dia com TFG [tfg]: reduzir a dose (eliminação renal). | Bula aprovada pela Anvisa |
| potássio < 3.5 | Situação/Outros | sp13 · Interação medicamento-medicamento | E | Potássio baixo ([k] mEq/L) aumenta a toxicidade da Digoxina. | Bula aprovada pela Anvisa |
| idade ≥ 65 | Perfil | sp16 · Alternativa terapêutica mais segura | A | Digoxina em pessoa com [idade] anos: evitar como primeira linha na FA e na IC; se usada, não passar de 0,125 mg/dia (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| sintoma: nausea e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Náusea, falta de apetite e alterações visuais podem ser intoxicação por Digoxina. | Bula aprovada pela Anvisa |

### Dipirona

Classes: analgesico

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| alergia a dipirona | Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Alergia a dipirona e uso de Dipirona. | Bula aprovada pela Anvisa |
| alergia a aine | Outros | sp16 · Alternativa terapêutica mais segura | A | Alergia a anti-inflamatórios: avaliar reatividade cruzada com a Dipirona. | Bula aprovada pela Anvisa |

### Donepezila

Classes: iache

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| frequência cardíaca < 55 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Bradicardia ([fc] bpm) com Donepezila. | Critérios de Beers da AGS, 2023 |
| sintoma: incontinencia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Incontinência urinária pode ser efeito colinérgico da Donepezila. Tratá-la com anticolinérgico gera cascata de prescrição. | Bula aprovada pela Anvisa |
| sintoma: nausea e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Náusea e perda de apetite são efeitos comuns da Donepezila. | Bula aprovada pela Anvisa |

### Doxazosina

Classes: alfa_bloq

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp16 · Alternativa terapêutica mais segura | A | Doxazosina em pessoa com [idade] anos: hipotensão ortostática e quedas; não usar como anti-hipertensivo de rotina (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| sintoma: tontura e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Tontura ao levantar pode ser hipotensão ortostática pela Doxazosina. | Bula aprovada pela Anvisa |

### Empagliflozina

Classes: isglt2

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 20 e medicamento em uso | Situação/Outros + Perfil | mo1 · Necessidade de exame laboratorial | A | Empagliflozina com TFG [tfg]: não iniciar abaixo de 20, mas pode ser mantido até a diálise se já estava em uso. Acompanhar com o nefrologista. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| TFG < 45 e TFG ≥ 20 e diabetes tipo 2 e sem insuficiência cardíaca | Situação, Situação/Outros, Situação/Outros + Perfil | mo2 · Necessidade de monitoramento não laboratorial | A | Empagliflozina com TFG [tfg]: o efeito sobre a glicemia diminui, mas a proteção renal e cardíaca continua. Pode ser preciso outro antidiabético para a HbA1c. | Diretriz da SBD 2026: doença renal do diabetes |
| diabetes tipo 1 | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Empagliflozina no diabetes tipo 1 (fora de indicação aprovada no SUS): risco de cetoacidose euglicêmica. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| idade ≥ 75 e sem hidratacao ok | Perfil | mo2 · Necessidade de monitoramento não laboratorial | A | Empagliflozina em pessoa com [idade] anos: orientar hidratação e ficar atento a tontura e infecção urinária. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| sintoma: itu e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A infecção urinária pode estar relacionada ao Empagliflozina (glicosúria). | Bula aprovada pela Anvisa |
| sintoma: candidiase e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A candidíase genital é efeito conhecido do Empagliflozina. | Bula aprovada pela Anvisa |
| sintoma: desidratacao e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Com desidratação, o Empagliflozina deve ser suspenso temporariamente (risco de cetoacidose e de lesão renal). | Bula aprovada pela Anvisa |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Empagliflozina na gestação: não recomendado na gestação; a insulina é a escolha. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Enalapril

Classes: ieca

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Enalapril na gestação: IECA e BRA são contraindicados (toxicidade fetal no 2º e 3º trimestres). Substituir. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp18 · Outros problemas de seleção e prescrição | A | Enalapril em mulher em idade fértil sem método contraceptivo informado: IECA e BRA são fetotóxicos. Confirmar método contraceptivo e planejar troca se houver desejo de gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| potássio > 5.5 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Potássio de [k] mEq/L com Enalapril: hiperpotassemia. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| sem creatinina recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Uso de Enalapril sem creatinina e potássio recentes: solicitar. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| TFG < 30 e dose diária > 20 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | A | Enalapril [dose] mg/dia com TFG [tfg]: rever dose e monitorar potássio. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| sintoma: tosse e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Tosse seca persistente é efeito clássico do Enalapril (IECA). Trocar por um BRA. | Bula aprovada pela Anvisa |
| sintoma: angioedema e medicamento em uso | Queixa/Outros | re4 · Reação alérgica ou idiossincrática (tipo B) | E | Inchaço de lábios, língua ou face com Enalapril: angioedema. Suspender e encaminhar com urgência. | Bula aprovada pela Anvisa |

### Esomeprazol

Classes: ibp

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp16 · Alternativa terapêutica mais segura | A | Esomeprazol em pessoa com [idade] anos: inibidor de bomba de prótons por mais de 8 semanas sem indicação clara (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| em uso de clopidogrel | Situação/Outros | sp13 · Interação medicamento-medicamento | A | Esomeprazol reduz a ativação do clopidogrel; preferir pantoprazol. | Bases de interação (Micromedex, Lexicomp) e bula |

### Espironolactona

Classes: poupador_k

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 30 | Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Espironolactona com TFG [tfg]: risco alto de hiperpotassemia. Evitar. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| potássio > 5.0 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Potássio de [k] mEq/L com Espironolactona: hiperpotassemia. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| sem potássio recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | E | Uso de Espironolactona sem potássio e creatinina recentes: obrigatório monitorar. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| sal light | Experiência/Outros/Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Sal light (cloreto de potássio) com Espironolactona: risco de hiperpotassemia. | Bases de interação (Micromedex, Lexicomp) e bula |
| sintoma: ginecomastia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Ginecomastia ou dor mamária é efeito conhecido da Espironolactona; a eplerenona é alternativa. | Bula aprovada pela Anvisa |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Espironolactona na gestação: antiandrogênico; evitar na gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Fenitoína

Classes: anticonv_indutor

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Fenitoína na gestação: teratogênica (síndrome da hidantoína fetal). | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Fenitoína em mulher em idade fértil sem método contraceptivo informado: é teratogênica e reduz o efeito dos contraceptivos hormonais. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Fluoxetina

Classes: isrs

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: insonia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A Fluoxetina pode causar insônia; tomar pela manhã. | Bula aprovada pela Anvisa |
| sódio < 135 e idade ≥ 65 | Perfil, Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Hiponatremia em pessoa idosa com Fluoxetina (secreção inapropriada de ADH). | Critérios de Beers da AGS, 2023 |

### Formoterol

Classes: laba

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| asma e sem ics e sem associacao ics | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Formoterol (LABA) sem corticoide inalatório na asma: aumenta o risco de crise grave e morte. | GINA 2025 (asma) |

### Furosemida

Classes: diur_alca

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| potássio < 3.5 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Potássio baixo ([k] mEq/L) com Furosemida. | Bula aprovada pela Anvisa |
| sem potássio recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Uso de Furosemida sem potássio, sódio e creatinina recentes: solicitar. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| sem insuficiência cardíaca nem doença renal crônica e hipertensão | Situação, Situação/Outros | sp15 · Alternativa terapêutica mais efetiva | A | Furosemida não é a melhor escolha para hipertensão sem IC ou DRC avançada; preferir tiazídico. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| sintoma: tontura e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A tontura pode ser hipotensão ou desidratação pelo Furosemida. | Bula aprovada pela Anvisa |

### Genfibrozila

Classes: fibrato

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 30 | Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Genfibrozila com TFG [tfg]: contraindicada. | Bula aprovada pela Anvisa |

### Glibenclamida

Classes: sulfonilureia

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: hipoglicemia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Os sintomas sugerem hipoglicemia causada pelo Glibenclamida. | Bula aprovada pela Anvisa |
| menor glicemia < 70 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Glicemia de [glic_min] mg/dL com Glibenclamida: hipoglicemia. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Glibenclamida na gestação: sulfonilureias não são a escolha na gestação; a insulina é preferida. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Glibenclamida: risco de hipoglicemia, inclusive tardia. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Glibenclamida: risco de hipoglicemia, inclusive tardia. Orientar. | Bula aprovada pela Anvisa |
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Glibenclamida em pessoa com [idade] anos: sulfonilureia de longa ação, com hipoglicemia prolongada; preferir gliclazida ou outra classe (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| TFG < 60 | Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Glibenclamida com TFG [tfg]: metabólitos ativos se acumulam e causam hipoglicemia grave. Evitar. | Diretriz da SBD 2026: doença renal do diabetes |
| drc relato | Experiência/Outros/Perfil | sp16 · Alternativa terapêutica mais segura | E | Glibenclamida com relato de problema renal: risco de hipoglicemia grave. Investigar a função renal. | Diretriz da SBD 2026: doença renal do diabetes |
| doença arterial coronariana ou insuficiência cardíaca | Situação/Outros | sp15 · Alternativa terapêutica mais efetiva | A | Em quem tem doença cardiovascular, iSGLT2 ou agonista de GLP-1 são preferidos à Glibenclamida. | Diretriz da Sociedade Brasileira de Diabetes 2025 |

### Gliclazida

Classes: sulfonilureia

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: hipoglicemia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Os sintomas sugerem hipoglicemia causada pelo Gliclazida. | Bula aprovada pela Anvisa |
| menor glicemia < 70 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Glicemia de [glic_min] mg/dL com Gliclazida: hipoglicemia. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Gliclazida na gestação: sulfonilureias não são a escolha na gestação; a insulina é preferida. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Gliclazida: risco de hipoglicemia, inclusive tardia. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Gliclazida: risco de hipoglicemia, inclusive tardia. Orientar. | Bula aprovada pela Anvisa |
| TFG < 30 | Situação/Outros + Perfil | sp16 · Alternativa terapêutica mais segura | A | Gliclazida com TFG [tfg]: usar com cautela e dose baixa. | Diretriz da SBD 2026: doença renal do diabetes |

### Glimepirida

Classes: sulfonilureia

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: hipoglicemia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Os sintomas sugerem hipoglicemia causada pelo Glimepirida. | Bula aprovada pela Anvisa |
| menor glicemia < 70 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Glicemia de [glic_min] mg/dL com Glimepirida: hipoglicemia. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Glimepirida na gestação: sulfonilureias não são a escolha na gestação; a insulina é preferida. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Glimepirida: risco de hipoglicemia, inclusive tardia. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Glimepirida: risco de hipoglicemia, inclusive tardia. Orientar. | Bula aprovada pela Anvisa |
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Glimepirida em pessoa com [idade] anos: sulfonilureia de longa ação, com risco de hipoglicemia prolongada (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| TFG < 30 | Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Glimepirida com TFG [tfg]: evitar (hipoglicemia). | Diretriz da SBD 2026: doença renal do diabetes |
| dose diária > 8 | Situação | sp5 · Medicamento prescrito em sobredose | E | Glimepirida acima de 8 mg/dia. | Bula aprovada pela Anvisa |

### Haloperidol

Classes: antipsic · ACB 1

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| demência | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Antipsicótico na demência: aumenta AVC e mortalidade; só para sintomas graves e pelo menor tempo. | Critérios de Beers da AGS, 2023 |
| Parkinson | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Haloperidol piora o Parkinson. | Critérios de Beers da AGS, 2023 |

### Hidroclorotiazida

Classes: tiazidico

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 30 | Situação/Outros + Perfil | sp10 · Medicamento ineficaz para o caso | A | Hidroclorotiazida perde efeito com TFG [tfg]; a clortalidona ou um diurético de alça funcionam melhor. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| gota | Situação/Outros | sp16 · Alternativa terapêutica mais segura | E | Hidroclorotiazida aumenta o ácido úrico e precipita crises de gota. | Recomendações da Sociedade Brasileira de Reumatologia para gota |
| sódio < 135 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Sódio baixo ([na] mEq/L) com Hidroclorotiazida: hiponatremia por tiazídico. | Bula aprovada pela Anvisa |
| potássio < 3.5 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Potássio baixo ([k] mEq/L) com Hidroclorotiazida. | Bula aprovada pela Anvisa |
| sem potássio recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Uso de Hidroclorotiazida sem potássio e sódio recentes: solicitar. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| idade ≥ 65 e sódio < 135 | Perfil, Situação/Outros | sp16 · Alternativa terapêutica mais segura | E | Pessoa idosa com hiponatremia em uso de Hidroclorotiazida. | Critérios de Beers da AGS, 2023 |
| sintoma: caibra e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Cãibras podem indicar potássio ou magnésio baixos pelo Hidroclorotiazida. | Bula aprovada pela Anvisa |
| sintoma: tontura e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A tontura pode ser queda da pressão ou desidratação pelo Hidroclorotiazida. | Bula aprovada pela Anvisa |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Hidroclorotiazida na gestação: diuréticos não são usados para tratar hipertensão na gestação (reduzem o volume plasmático). | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Ibuprofeno

Classes: aine

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| (TFG < 30 ou drc relato) | Experiência/Outros/Perfil, Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Ibuprofeno com função renal reduzida (TFG [tfg]) ou problema renal relatado: risco de lesão renal aguda. Evitar. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| TFG < 60 e TFG ≥ 30 | Situação/Outros + Perfil | sp16 · Alternativa terapêutica mais segura | A | Ibuprofeno com TFG [tfg]: usar o menor tempo possível ou preferir alternativa (paracetamol, dipirona, tópico). | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| insuficiência cardíaca | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Ibuprofeno na insuficiência cardíaca: retém sódio e água e descompensa a IC. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| alergia a aine | Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Alergia relatada a anti-inflamatórios e uso de Ibuprofeno. | Bula aprovada pela Anvisa |
| asma e alergia a aine | Outros, Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Asma com reação a anti-inflamatório: risco de broncoespasmo grave com Ibuprofeno. | GINA 2025 (asma) |
| doença arterial coronariana | Situação/Outros | sp16 · Alternativa terapêutica mais segura | A | Ibuprofeno aumenta o risco cardiovascular em quem já teve infarto. | Critérios de Beers da AGS, 2023 |
| hipertensão e PA sistólica > 129 | Situação/Outros | sp16 · Alternativa terapêutica mais segura | A | Ibuprofeno eleva a pressão e reduz o efeito dos anti-hipertensivos; a PA está acima da meta. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| idade ≥ 65 e sem ibp | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Ibuprofeno de uso contínuo em pessoa com [idade] anos, sem gastroproteção: risco de sangramento digestivo e de lesão renal. | Critérios de Beers da AGS, 2023 |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Ibuprofeno na gestação: evitar, sobretudo a partir de 20 semanas (oligoâmnio, fechamento do ducto arterial). | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sintoma: dispepsia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A azia ou a dor no estômago pode ser efeito do Ibuprofeno. | Bula aprovada pela Anvisa |
| sintoma: edema e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | O inchaço pode ser retenção de sódio e água causada pelo Ibuprofeno. | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Ibuprofeno: aumenta o risco de sangramento gastrointestinal. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Ibuprofeno: aumenta o risco de sangramento gastrointestinal. Orientar. | Bula aprovada pela Anvisa |

### Insulina NPH

Classes: insulina

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: hipoglicemia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Os sintomas sugerem hipoglicemia pela insulina. | Bula aprovada pela Anvisa |
| (visao ou motora) | Experiência/Outros/Perfil | ad2 · Dificuldade na técnica de administração | E | Limitação visual ou motora dificulta a aplicação de insulina: avaliar caneta, apoio do cuidador ou do serviço. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| sem automonitora | Situação | mo3 · Necessidade de automonitoramento | A | Quem usa insulina precisa fazer automonitoramento da glicemia capilar. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Insulina NPH: risco de hipoglicemia, inclusive tardia. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Insulina NPH: risco de hipoglicemia, inclusive tardia. Orientar. | Bula aprovada pela Anvisa |

### Insulina detemir

Classes: insulina

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: hipoglicemia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Os sintomas sugerem hipoglicemia pela insulina. | Bula aprovada pela Anvisa |
| (visao ou motora) | Experiência/Outros/Perfil | ad2 · Dificuldade na técnica de administração | E | Limitação visual ou motora dificulta a aplicação de insulina. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Insulina detemir: risco de hipoglicemia, inclusive tardia. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Insulina detemir: risco de hipoglicemia, inclusive tardia. Orientar. | Bula aprovada pela Anvisa |

### Insulina regular

Classes: insulina

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: hipoglicemia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Os sintomas sugerem hipoglicemia pela insulina. | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Insulina regular: risco de hipoglicemia, inclusive tardia. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Insulina regular: risco de hipoglicemia, inclusive tardia. Orientar. | Bula aprovada pela Anvisa |

### Levotiroxina

Classes: levotiroxina

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TSH > 4.5 | Situação/Outros | re2 · Tratamento não efetivo sem causa definida | E | TSH de [tsh] mUI/L acima do normal em uso de Levotiroxina: verificar adesão e a forma de tomar antes de aumentar a dose. | Consenso brasileiro de hipotireoidismo (SBEM) |
| TSH < 0.4 | Situação/Outros | sp5 · Medicamento prescrito em sobredose | E | TSH de [tsh] mUI/L suprimido em uso de Levotiroxina: dose excessiva (risco de FA e osteoporose). | Consenso brasileiro de hipotireoidismo (SBEM) |
| sem TSH recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Uso de Levotiroxina sem TSH recente. | Consenso brasileiro de hipotireoidismo (SBEM) |
| levo com cafe | Experiência/Outros/Perfil | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | E | Levotiroxina tomada com café ou alimento: tomar em jejum, 30 a 60 minutos antes do café da manhã. | Consenso brasileiro de hipotireoidismo (SBEM) |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | A | Levotiroxina na gestação: na gestação a necessidade de dose aumenta cerca de 30%: avisar o médico e dosar TSH. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Lisinopril

Classes: ieca

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Lisinopril na gestação: IECA e BRA são contraindicados (toxicidade fetal no 2º e 3º trimestres). Substituir. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp18 · Outros problemas de seleção e prescrição | A | Lisinopril em mulher em idade fértil sem método contraceptivo informado: IECA e BRA são fetotóxicos. Confirmar método contraceptivo e planejar troca se houver desejo de gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| potássio > 5.5 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Potássio de [k] mEq/L com Lisinopril: hiperpotassemia. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| sem creatinina recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Uso de Lisinopril sem creatinina e potássio recentes: solicitar. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| sintoma: tosse e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Tosse seca persistente é efeito clássico do Lisinopril (IECA). Trocar por um BRA. | Bula aprovada pela Anvisa |

### Losartana

Classes: bra

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Losartana na gestação: IECA e BRA são contraindicados (toxicidade fetal no 2º e 3º trimestres). Substituir. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp18 · Outros problemas de seleção e prescrição | A | Losartana em mulher em idade fértil sem método contraceptivo informado: IECA e BRA são fetotóxicos. Confirmar método contraceptivo e planejar troca se houver desejo de gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| potássio > 5.5 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Potássio de [k] mEq/L com Losartana: hiperpotassemia. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| sem creatinina recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Uso de Losartana sem creatinina e potássio recentes: solicitar. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| dose diária < 100 e hipertensão e PA sistólica > 129 | Situação/Outros | sp4 · Medicamento prescrito em subdose | A | Losartana [dose] mg/dia com PA fora da meta: há espaço para otimizar a dose (até 100 mg/dia) ou associar. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |

### Metformina

Classes: biguanida

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 30 | Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Metformina com TFG [tfg] mL/min/1,73 m²: contraindicada (risco de acidose lática). Suspender. | Diretriz da SBD 2026: doença renal do diabetes |
| TFG < 45 e TFG ≥ 30 e dose diária > 1000 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | E | Metformina [dose] mg/dia com TFG [tfg]: a dose máxima é 1.000 mg/dia nessa faixa. | Diretriz da SBD 2026: doença renal do diabetes |
| TFG < 45 e TFG ≥ 30 e dose diária < 1001 | Situação/Outros + Perfil | mo1 · Necessidade de exame laboratorial | A | Metformina com TFG [tfg]: dose adequada, mas reavaliar a função renal a cada 3 a 6 meses. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| sem creatinina para estimar a TFG e (drc relato ou idade ≥ 80) | Experiência/Outros/Perfil, Perfil, Situação/Outros + Perfil | mo1 · Necessidade de exame laboratorial | E | Metformina sem creatinina para estimar a TFG, em quem tem relato de problema renal ou 80 anos ou mais: solicitar antes de decidir a dose. | Diretriz da SBD 2026: doença renal do diabetes |
| sem vitamina B12 recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Uso prolongado de Metformina: dosar vitamina B12 periodicamente (deficiência e neuropatia). | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| insuficiência cardíaca e sintoma: dispneia | Queixa/Outros, Situação/Outros | mo2 · Necessidade de monitoramento não laboratorial | A | Metformina na IC descompensada: risco de hipóxia e acidose; reavaliar com o médico. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| tritura e forma de liberação prolongada | Experiência/Outros/Perfil | ad3 · Forma farmacêutica, apresentação ou via incorreta (uso) | E | Metformina XR não pode ser triturada. | Bula aprovada pela Anvisa |
| dose diária > 2550 | Situação | sp5 · Medicamento prescrito em sobredose | E | Metformina [dose] mg/dia acima da dose máxima (2.550 mg/dia). | Bula aprovada pela Anvisa |
| sintoma: diarreia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A diarreia pode ser efeito da Metformina; tomar junto com as refeições, aumentar a dose aos poucos ou usar a forma XR. | Bula aprovada pela Anvisa |
| sintoma: desidratacao e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Na desidratação, a Metformina deve ser suspensa temporariamente (risco de acidose lática e lesão renal). | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Metformina: risco de acidose lática e de hipoglicemia. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Metformina: risco de acidose lática e de hipoglicemia. Orientar. | Bula aprovada pela Anvisa |

### Metoclopramida

Classes: antidopa · ACB 1

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Metoclopramida em pessoa com [idade] anos: sintomas extrapiramidais e discinesia tardia (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| Parkinson | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Metoclopramida piora o Parkinson. | Critérios de Beers da AGS, 2023 |

### Mononitrato de isossorbida

Classes: nitrato

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: cefaleia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Dor de cabeça é efeito comum dos nitratos como a Mononitrato de isossorbida. | Bula aprovada pela Anvisa |

### Nifedipino

Classes: bcc_dhp

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| forma de liberação prolongada e hipertensão | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Nifedipino de liberação imediata para hipertensão crônica: queda brusca da pressão e taquicardia reflexa. | Critérios de Beers da AGS, 2023 |
| tritura | Experiência/Outros/Perfil | ad3 · Forma farmacêutica, apresentação ou via incorreta (uso) | E | Nifedipino retard não pode ser triturado ou partido. | Bula aprovada pela Anvisa |
| sintoma: edema e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | O inchaço nos tornozelos é efeito comum do Nifedipino. | Bula aprovada pela Anvisa |

### Nimesulida

Classes: aine

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| (TFG < 30 ou drc relato) | Experiência/Outros/Perfil, Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Nimesulida com função renal reduzida (TFG [tfg]) ou problema renal relatado: risco de lesão renal aguda. Evitar. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| TFG < 60 e TFG ≥ 30 | Situação/Outros + Perfil | sp16 · Alternativa terapêutica mais segura | A | Nimesulida com TFG [tfg]: usar o menor tempo possível ou preferir alternativa (paracetamol, dipirona, tópico). | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| insuficiência cardíaca | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Nimesulida na insuficiência cardíaca: retém sódio e água e descompensa a IC. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| alergia a aine | Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Alergia relatada a anti-inflamatórios e uso de Nimesulida. | Bula aprovada pela Anvisa |
| asma e alergia a aine | Outros, Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Asma com reação a anti-inflamatório: risco de broncoespasmo grave com Nimesulida. | GINA 2025 (asma) |
| doença arterial coronariana | Situação/Outros | sp16 · Alternativa terapêutica mais segura | A | Nimesulida aumenta o risco cardiovascular em quem já teve infarto. | Critérios de Beers da AGS, 2023 |
| hipertensão e PA sistólica > 129 | Situação/Outros | sp16 · Alternativa terapêutica mais segura | A | Nimesulida eleva a pressão e reduz o efeito dos anti-hipertensivos; a PA está acima da meta. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| idade ≥ 65 e sem ibp | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Nimesulida de uso contínuo em pessoa com [idade] anos, sem gastroproteção: risco de sangramento digestivo e de lesão renal. | Critérios de Beers da AGS, 2023 |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Nimesulida na gestação: evitar, sobretudo a partir de 20 semanas (oligoâmnio, fechamento do ducto arterial). | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sintoma: dispepsia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A azia ou a dor no estômago pode ser efeito do Nimesulida. | Bula aprovada pela Anvisa |
| sintoma: edema e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | O inchaço pode ser retenção de sódio e água causada pelo Nimesulida. | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Nimesulida: aumenta o risco de sangramento gastrointestinal. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Nimesulida: aumenta o risco de sangramento gastrointestinal. Orientar. | Bula aprovada pela Anvisa |
| medicamento em uso | Situação | sp16 · Alternativa terapêutica mais segura | A | Nimesulida tem risco de hepatotoxicidade e não deve passar de 15 dias. | Bula aprovada pela Anvisa |

### Omeprazol

Classes: ibp

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| ibp sem indicacao | Experiência/Outros/Perfil | sp11 · Medicamento sem indicação clínica | A | Omeprazol por mais de 8 semanas sem indicação definida: risco de deficiência de B12, magnésio, fraturas e infecção. | Critérios de Beers da AGS, 2023 |
| em uso de clopidogrel | Situação/Outros | sp13 · Interação medicamento-medicamento | A | Omeprazol reduz a ativação do clopidogrel; preferir pantoprazol. | Bases de interação (Micromedex, Lexicomp) e bula |

### Oxibutinina

Classes: antimuscarinico · ACB 3

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Oxibutinina em pessoa com [idade] anos: fortemente anticolinérgica (confusão, piora cognitiva, constipação) (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| demência | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Oxibutinina piora a cognição na demência. | Critérios de Beers da AGS, 2023 |

### Paracetamol

Classes: analgesico

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| dose diária > 4000 | Situação | sp5 · Medicamento prescrito em sobredose | E | Paracetamol acima de 4 g/dia: hepatotoxicidade. | Bula aprovada pela Anvisa |
| álcool frequente/excessivo e dose diária > 2000 | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Paracetamol acima de 2 g/dia em quem bebe muito: risco de lesão hepática. | Bula aprovada pela Anvisa |
| alergia a paracetamol | Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Alergia relatada ao Paracetamol. | Bula aprovada pela Anvisa |

### Paroxetina

Classes: isrs · ACB 3

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Paroxetina em pessoa com [idade] anos: é o ISRS mais anticolinérgico; preferir sertralina ou escitalopram (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Paroxetina na gestação: associada a malformações cardíacas no 1º trimestre. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| esquece | Experiência/Outros/Perfil | ad8 · Redução abrupta de dose | A | Falhas de dose de Paroxetina causam síndrome de descontinuação (tontura, irritabilidade). | Bula aprovada pela Anvisa |

### Pioglitazona

Classes: tzd

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| insuficiência cardíaca | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Pioglitazona retém líquido e é contraindicada na insuficiência cardíaca. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| osteoporose | Situação/Outros | sp16 · Alternativa terapêutica mais segura | E | Pioglitazona aumenta o risco de fratura; há osteoporose. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Pioglitazona na gestação: não recomendada na gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sintoma: edema e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Inchaço e ganho de peso são efeitos da Pioglitazona (retenção hídrica). | Bula aprovada pela Anvisa |

### Prednisona

Classes: corticoide

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| diabetes tipo 2 ou diabetes tipo 1 e medicamento em uso | Situação/Outros | mo3 · Necessidade de automonitoramento | E | Prednisona eleva a glicemia: intensificar o automonitoramento no diabetes. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| dose diária > 7.5 e uso contínuo e sem bisfosfonato nem calcio | Situação | sp3 · Necessidade de tratamento preventivo | A | Prednisona acima de 7,5 mg/dia por mais de 3 meses: prevenir osteoporose (cálcio, vitamina D e avaliar bisfosfonato). | Diretrizes brasileiras para osteoporose (ABRASSO, FEBRASGO) |

### Propranolol

Classes: bb_ns

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| asma ou DPOC | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Propranolol é betabloqueador não seletivo: contraindicado na asma e evitado na DPOC. | GINA 2025 (asma) e GOLD 2025 (DPOC) |
| diabetes tipo 1 ou diabetes tipo 2 e em uso de insulina | Situação/Outros | sp16 · Alternativa terapêutica mais segura | E | Propranolol mascara os sinais de hipoglicemia em quem usa insulina. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| hipertensão e sem doença arterial coronariana nem fibrilação atrial | Situação, Situação/Outros | sp15 · Alternativa terapêutica mais efetiva | A | Propranolol não é primeira linha na hipertensão. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |

### RHZE (esquema básico da tuberculose)

Classes: rifamicina, tuberculostatico

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| peso ≥ 50 kg e dose diária < 4 | Perfil | sp4 · Medicamento prescrito em subdose | E | RHZE: com [peso] kg, a dose é de 4 comprimidos por dia (50 kg ou mais). A subdose favorece falha e resistência. | Manual de Recomendações para o Controle da Tuberculose no Brasil (Ministério da Saúde) |
| peso < 50 kg e peso ≥ 36 kg e dose diária > 3 | Perfil | sp5 · Medicamento prescrito em sobredose | E | RHZE: com [peso] kg, a dose é de 3 comprimidos por dia (36 a 50 kg). | Manual de Recomendações para o Controle da Tuberculose no Brasil (Ministério da Saúde) |
| peso < 36 kg e peso ≥ 20 kg e dose diária > 2 | Perfil | sp5 · Medicamento prescrito em sobredose | E | RHZE: com [peso] kg, a dose é de 2 comprimidos por dia (20 a 35 kg). | Manual de Recomendações para o Controle da Tuberculose no Brasil (Ministério da Saúde) |
| qualquer consumo de álcool | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Álcool durante o tratamento da tuberculose aumenta a hepatotoxicidade e o abandono. | Manual de Recomendações para o Controle da Tuberculose no Brasil (Ministério da Saúde) |
| sem enzimas hepáticas recente e medicamento em uso e (idade ≥ 60 ou qualquer consumo de álcool ou HIV) | Perfil, Situação/Outros | mo1 · Necessidade de exame laboratorial | E | RHZE em pessoa com risco de hepatotoxicidade: monitorar enzimas hepáticas. | Manual de Recomendações para o Controle da Tuberculose no Brasil (Ministério da Saúde) |
| sem piridoxina e (álcool frequente/excessivo ou diabetes tipo 2 ou HIV ou gestante) | Perfil, Situação/Outros | sp3 · Necessidade de tratamento preventivo | A | Isoniazida em quem tem risco de neuropatia: associar piridoxina. | Manual de Recomendações para o Controle da Tuberculose no Brasil (Ministério da Saúde) |
| sintoma: urina_laranja e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Urina, suor e lágrimas alaranjados são esperados com rifampicina: orientar, não é motivo para parar. | Bula aprovada pela Anvisa |
| sintoma: nausea e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Náusea com RHZE: tomar após uma refeição leve; se houver icterícia, procurar o serviço. | Bula aprovada pela Anvisa |

### Risperidona

Classes: antipsic · ACB 1

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| demência | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Antipsicótico na demência: aumenta AVC e mortalidade. | Critérios de Beers da AGS, 2023 |

### Rosuvastatina

Classes: estatina

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Rosuvastatina na gestação: estatinas devem ser suspensas na gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp18 · Outros problemas de seleção e prescrição | A | Rosuvastatina em mulher em idade fértil sem método contraceptivo informado: estatinas devem ser suspensas se houver gestação; orientar contracepção. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sintoma: mialgia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Dor muscular pode ser miopatia associada à Rosuvastatina. Avaliar intensidade e dosar CK se for importante. | Bula aprovada pela Anvisa |
| TFG < 30 e dose diária > 20 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | A | Rosuvastatina [dose] mg/dia com TFG [tfg]: rever dose na DRC avançada. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| TFG < 30 e dose diária > 10 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | E | Rosuvastatina [dose] mg/dia com TFG [tfg]: máximo de 10 mg/dia. | Bula aprovada pela Anvisa |

### Salbutamol

Classes: saba

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| tecnica inalatoria ruim | Experiência/Outros/Perfil | ad2 · Dificuldade na técnica de administração | E | Técnica inalatória inadequada com Salbutamol. | GINA 2025 (asma) |

### Saxagliptina

Classes: idpp4

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 45 e dose diária > 2.5 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | E | Saxagliptina [dose] mg/dia com TFG [tfg]: a dose máxima é 2,5 mg/dia. | Bula aprovada pela Anvisa |
| insuficiência cardíaca | Situação/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Saxagliptina aumentou internação por insuficiência cardíaca (SAVOR-TIMI 53). Evitar na IC. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Saxagliptina na gestação: inibidores de DPP-4 não são recomendados na gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Sertralina

Classes: isrs

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sódio < 135 e idade ≥ 65 | Perfil, Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Hiponatremia em pessoa idosa com Sertralina. | Critérios de Beers da AGS, 2023 |

### Sinvastatina

Classes: estatina

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Sinvastatina na gestação: estatinas devem ser suspensas na gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp18 · Outros problemas de seleção e prescrição | A | Sinvastatina em mulher em idade fértil sem método contraceptivo informado: estatinas devem ser suspensas se houver gestação; orientar contracepção. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sintoma: mialgia e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Dor muscular pode ser miopatia associada à Sinvastatina. Avaliar intensidade e dosar CK se for importante. | Bula aprovada pela Anvisa |
| TFG < 30 e dose diária > 20 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | A | Sinvastatina [dose] mg/dia com TFG [tfg]: rever dose na DRC avançada. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| em uso de amiodarona e dose diária > 20 | Situação/Outros | sp13 · Interação medicamento-medicamento | E | Sinvastatina acima de 20 mg/dia com amiodarona: risco de miopatia e rabdomiólise. | Bases de interação (Micromedex, Lexicomp) e bula |
| doença arterial coronariana | Situação/Outros | sp15 · Alternativa terapêutica mais efetiva | E | Sinvastatina não é estatina de alta intensidade; após infarto, preferir atorvastatina 40-80 mg ou rosuvastatina 20-40 mg. | Diretriz Brasileira de Dislipidemias e Prevenção da Aterosclerose 2025 (SBC) |

### Sitagliptina

Classes: idpp4

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 45 e TFG ≥ 30 e dose diária > 50 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | E | Sitagliptina [dose] mg/dia com TFG [tfg]: máximo de 50 mg/dia. | Bula aprovada pela Anvisa |
| TFG < 30 e dose diária > 25 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | E | Sitagliptina [dose] mg/dia com TFG [tfg]: máximo de 25 mg/dia. | Bula aprovada pela Anvisa |

### Succinato de metoprolol

Classes: bb

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| tritura | Experiência/Outros/Perfil | ad3 · Forma farmacêutica, apresentação ou via incorreta (uso) | E | Succinato de metoprolol é de liberação prolongada e não pode ser triturado. | Bula aprovada pela Anvisa |
| frequência cardíaca < 55 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Frequência cardíaca de [fc] bpm com Succinato de metoprolol. | Bula aprovada pela Anvisa |

### Sulfametoxazol + trimetoprima

Classes: sulfa, k_supl

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| alergia a sulfa | Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Alergia a sulfa e uso de Sulfametoxazol + trimetoprima. | Bula aprovada pela Anvisa |
| TFG < 30 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | E | Sulfametoxazol + trimetoprima com TFG [tfg]: reduzir a dose pela metade. | Bula aprovada pela Anvisa |

### Sulfato ferroso

Classes: ferro

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| ferro com leite | Experiência/Outros/Perfil | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | E | Sulfato ferroso com leite ou com as refeições perde absorção: tomar 1 hora antes, com suco de fruta cítrica. | Bula aprovada pela Anvisa |
| sintoma: constipacao e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Constipação e fezes escuras são efeitos do Sulfato ferroso. | Bula aprovada pela Anvisa |

### Tansulosina

Classes: alfa_bloq

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| sintoma: tontura e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | Tontura ao levantar pode ser hipotensão ortostática pela Tansulosina. | Bula aprovada pela Anvisa |
| tritura | Experiência/Outros/Perfil | ad3 · Forma farmacêutica, apresentação ou via incorreta (uso) | E | Tansulosina é cápsula de liberação modificada: não abrir nem triturar. | Bula aprovada pela Anvisa |

### Tenofovir + lamivudina + dolutegravir

Classes: tarv

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 50 | Situação/Outros + Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Tenofovir (TDF) com TFG [tfg]: nefrotóxico; o esquema precisa ser revisto pelo infectologista. | PCDT para Manejo da Infecção pelo HIV em Adultos (Ministério da Saúde) |
| sem creatinina recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Tenofovir exige creatinina e exame de urina periódicos. | PCDT para Manejo da Infecção pelo HIV em Adultos (Ministério da Saúde) |
| em uso de calcio ou ferro | Situação/Outros | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | E | Dolutegravir deve ser tomado 2 horas antes ou 6 horas depois de cálcio, ferro ou antiácidos. | PCDT para Manejo da Infecção pelo HIV em Adultos (Ministério da Saúde) |
| em uso de rifamicina | Situação/Outros | sp13 · Interação medicamento-medicamento | E | Rifampicina reduz o dolutegravir: a dose de dolutegravir precisa ser dobrada (50 mg 2 vezes ao dia). | PCDT para Manejo da Infecção pelo HIV em Adultos (Ministério da Saúde) |
| em uso de metformina | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Dolutegravir aumenta a metformina: limitar a 1.000 mg/dia e monitorar. | PCDT para Manejo da Infecção pelo HIV em Adultos (Ministério da Saúde) |

### Tiotrópio

Classes: lama · ACB 1

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| glaucoma fechado | Experiência/Outros/Perfil | sp16 · Alternativa terapêutica mais segura | A | Tiotrópio pode piorar glaucoma de ângulo fechado. | Bula aprovada pela Anvisa |

### Tramadol

Classes: tramadol

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| convulsao | Experiência/Outros/Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Tramadol reduz o limiar convulsivo. | Bula aprovada pela Anvisa |
| idade ≥ 65 | Perfil | sp16 · Alternativa terapêutica mais segura | A | Tramadol em pessoa com [idade] anos: risco de hiponatremia, quedas e síndrome serotoninérgica (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| sintoma: constipacao e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | A | A constipação é efeito esperado do opioide (Tramadol): prescrever laxante junto. | Bula aprovada pela Anvisa |

### Valsartana

Classes: bra

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Valsartana na gestação: IECA e BRA são contraindicados (toxicidade fetal no 2º e 3º trimestres). Substituir. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp18 · Outros problemas de seleção e prescrição | A | Valsartana em mulher em idade fértil sem método contraceptivo informado: IECA e BRA são fetotóxicos. Confirmar método contraceptivo e planejar troca se houver desejo de gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| potássio > 5.5 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Potássio de [k] mEq/L com Valsartana: hiperpotassemia. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| sem creatinina recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Uso de Valsartana sem creatinina e potássio recentes: solicitar. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |

### Varfarina

Classes: anticoag

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Varfarina na gestação: teratogênica (embriopatia varfarínica). Trocar por heparina. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| mulher em idade fértil e sem contracepção informada | Perfil, Perfil/Outros | sp9 · Medicamento inapropriado ou contraindicado | E | Varfarina em mulher em idade fértil sem método contraceptivo informado: é teratogênica; orientar contracepção e planejar gestação com o médico. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sem RNI recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | E | Uso de Varfarina sem RNI recente. | Diretrizes de fibrilação atrial (SBC e ESC 2024) |
| RNI > 3.5 | Situação/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | RNI de [rni] acima da faixa: risco de sangramento. | Diretrizes de fibrilação atrial (SBC e ESC 2024) |
| idade ≥ 65 e fibrilação atrial e sem protese | Perfil, Situação/Outros | sp15 · Alternativa terapêutica mais efetiva | A | Na FA não valvar, os anticoagulantes orais diretos têm menor risco de sangramento intracraniano que a Varfarina (quando disponíveis). | Diretrizes de fibrilação atrial (SBC e ESC 2024) |
| fitoterapico desconhecido | Experiência/Outros/Perfil | sp13 · Interação medicamento-medicamento | E | Chá ou planta de composição desconhecida com Varfarina: muitas plantas alteram o RNI. | Bases de interação (Micromedex, Lexicomp) e bula |
| sintoma: sangramento e medicamento em uso | Queixa/Outros | re3 · Reação adversa dose-dependente (tipo A) | E | Sangramento com Varfarina: verificar o RNI. | Bula aprovada pela Anvisa |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Varfarina: altera o RNI e aumenta o risco de sangramento. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Varfarina: altera o RNI e aumenta o risco de sangramento. Orientar. | Bula aprovada pela Anvisa |

### Vildagliptina

Classes: idpp4

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| TFG < 50 e dose diária > 50 | Situação/Outros + Perfil | sp5 · Medicamento prescrito em sobredose | E | Vildagliptina [dose] mg/dia com TFG [tfg]: a dose máxima é 50 mg/dia. | Bula aprovada pela Anvisa |
| sem enzimas hepáticas recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Vildagliptina: acompanhar enzimas hepáticas. | Bula aprovada pela Anvisa |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Vildagliptina na gestação: inibidores de DPP-4 não são recomendados na gestação. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |

### Zolpidem

Classes: z

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| idade ≥ 65 | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Zolpidem em pessoa com [idade] anos: hipnótico "Z": quedas, fraturas, sonambulismo e acidentes (potencialmente inapropriado). | Critérios de Beers da AGS, 2023 |
| álcool frequente/excessivo | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | E | Consumo frequente ou excessivo de álcool com Zolpidem: soma sedação e comportamentos complexos do sono. | Bula aprovada pela Anvisa |
| álcool moderado regular | Perfil | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | A | Consumo regular, ainda que moderado, de álcool com Zolpidem: soma sedação e comportamentos complexos do sono. Orientar. | Bula aprovada pela Anvisa |

### Ácido valproico

Classes: anticonv

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| mulher em idade fértil | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Ácido valproico em mulher em idade fértil: alto risco de malformações e de prejuízo ao neurodesenvolvimento. Só com programa de prevenção da gravidez, contracepção eficaz e revisão com o neurologista. | Alerta da Anvisa e da EMA sobre valproato em mulheres em idade fértil |
| gestante | Perfil | sp9 · Medicamento inapropriado ou contraindicado | E | Ácido valproico na gestação: teratogênico (defeitos do tubo neural, autismo). Encaminhar com urgência ao especialista; não suspender por conta própria. | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| sem enzimas hepáticas recente e medicamento em uso | Situação/Outros | mo1 · Necessidade de exame laboratorial | A | Ácido valproico: acompanhar enzimas hepáticas e plaquetas. | Bula aprovada pela Anvisa |

### Ômega 3

Classes: suplemento

| Gatilho | Blocos | PF | Peso | Texto do gabarito | Fonte |
|---|---|---|---|---|---|
| triglicerídeos < 500 | Situação/Outros | sp11 · Medicamento sem indicação clínica | A | Ômega 3 em cápsulas comuns não reduz eventos cardiovasculares; não substitui a estatina. | Diretriz Brasileira de Dislipidemias e Prevenção da Aterosclerose 2025 (SBC) |

## 2. Interações entre medicamentos

A e B podem ser um medicamento ou uma classe. Os dois precisam estar em uso; podem vir de blocos diferentes (por exemplo, a situação traz a varfarina e as outras informações trazem o ginkgo).

| A | B | Condição extra | PF | Peso | Texto | Fonte |
|---|---|---|---|---|---|---|
| sraa | aine |  | sp13 | A | [a] com [b]: o anti-inflamatório reduz o efeito anti-hipertensivo e aumenta o risco de lesão renal. | Bases de interação (Micromedex, Lexicomp) e bula |
| sraa | aine | em uso de diuretico | sp13 | E | "Tripla ameaça": [a] + diurético + [b] aumentam muito o risco de lesão renal aguda. | Bases de interação (Micromedex, Lexicomp) e bula |
| ieca | bra |  | sp12 | E | IECA ([a]) com BRA ([b]): duplo bloqueio do SRAA, sem benefício e com risco de hiperpotassemia e lesão renal. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| sraa | poupador_k |  | sp13 | A | [a] com [b]: risco de hiperpotassemia. Monitorar potássio e creatinina. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| sraa | poupador_k | (potássio > 5.0 ou TFG < 45) | sp13 | E | [a] com [b] e potássio já alto ou TFG abaixo de 45: risco elevado de hiperpotassemia. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| sraa | k_supl |  | sp13 | E | [a] com [b]: risco de hiperpotassemia. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| anticoag | aine |  | sp13 | E | [a] com [b]: risco alto de sangramento. | Bases de interação (Micromedex, Lexicomp) e bula |
| anticoag | aas |  | sp13 | E | [a] com [b]: risco alto de sangramento; só com indicação formal do cardiologista. | Bases de interação (Micromedex, Lexicomp) e bula |
| antiplaq | aine |  | sp13 | E | [a] com [b]: risco de sangramento digestivo. | Bases de interação (Micromedex, Lexicomp) e bula |
| aas | ibuprofeno |  | sp13 | E | [b] ocupa a COX-1 e bloqueia o efeito antiplaquetário do [a] em quem precisa dele para prevenção cardiovascular. | Bases de interação (Micromedex, Lexicomp) e bula |
| aas | aine |  | sp13 | A | [a] com [b]: risco de sangramento digestivo. | Bases de interação (Micromedex, Lexicomp) e bula |
| isrs | aine |  | sp13 | A | [a] com [b]: risco de sangramento digestivo; considerar gastroproteção. | Bases de interação (Micromedex, Lexicomp) e bula |
| isrs | anticoag |  | sp13 | A | [a] com [b]: risco aumentado de sangramento. | Bases de interação (Micromedex, Lexicomp) e bula |
| varfarina | amiodarona |  | sp13 | E | Amiodarona inibe o metabolismo da varfarina e eleva o RNI: a dose de varfarina costuma precisar de redução. | Bases de interação (Micromedex, Lexicomp) e bula |
| varfarina | azolico |  | sp13 | E | [b] eleva o RNI com varfarina. | Bases de interação (Micromedex, Lexicomp) e bula |
| varfarina | sulfa |  | sp13 | E | [b] eleva muito o RNI com varfarina. | Bases de interação (Micromedex, Lexicomp) e bula |
| varfarina | macrolideo |  | sp13 | A | [b] pode elevar o RNI com varfarina: controlar o RNI. | Bases de interação (Micromedex, Lexicomp) e bula |
| varfarina | quinolona |  | sp13 | A | [b] pode elevar o RNI com varfarina: controlar o RNI. | Bases de interação (Micromedex, Lexicomp) e bula |
| varfarina | indutor |  | sp13 | E | [b] induz o metabolismo e reduz o RNI com varfarina. | Bases de interação (Micromedex, Lexicomp) e bula |
| varfarina | ginkgo |  | sp13 | E | Ginkgo com varfarina: risco de sangramento. | Bases de interação (Micromedex, Lexicomp) e bula |
| varfarina | erva_sao_joao |  | sp13 | E | Erva-de-são-joão reduz o efeito da varfarina. | Bases de interação (Micromedex, Lexicomp) e bula |
| sinvastatina | amiodarona | dose_a>=20 | sp13 | E | Amiodarona eleva a sinvastatina: não passar de 20 mg/dia. | Bases de interação (Micromedex, Lexicomp) e bula |
| estatina | genfibrozila |  | sp13 | E | [a] com genfibrozila: risco alto de miopatia e rabdomiólise; se precisar de fibrato, usar fenofibrato. | Bases de interação (Micromedex, Lexicomp) e bula |
| clopidogrel | omeprazol |  | sp13 | A | Omeprazol reduz a ativação do clopidogrel; preferir pantoprazol. | Bases de interação (Micromedex, Lexicomp) e bula |
| clopidogrel | esomeprazol |  | sp13 | A | Esomeprazol reduz a ativação do clopidogrel; preferir pantoprazol. | Bases de interação (Micromedex, Lexicomp) e bula |
| sedativo | opioide |  | sp13 | E | [a] com opioide ([b]): risco de depressão respiratória e morte. | Bases de interação (Micromedex, Lexicomp) e bula |
| isrs | tramadol |  | sp13 | E | [a] com tramadol: risco de síndrome serotoninérgica e de convulsão. | Bases de interação (Micromedex, Lexicomp) e bula |
| isrs | tca |  | sp13 | A | [a] com [b]: risco de síndrome serotoninérgica; a fluoxetina e a paroxetina também elevam o tricíclico. | Bases de interação (Micromedex, Lexicomp) e bula |
| isrs | erva_sao_joao |  | sp13 | E | Erva-de-são-joão com [a]: risco de síndrome serotoninérgica. | Bases de interação (Micromedex, Lexicomp) e bula |
| litio | tiazidico |  | sp13 | E | Tiazídico com lítio: eleva a litemia em até 40%. | Diretrizes de transtorno bipolar (CANMAT/ISBD) |
| litio | sraa |  | sp13 | E | [b] com lítio: eleva a litemia. | Diretrizes de transtorno bipolar (CANMAT/ISBD) |
| litio | aine |  | sp13 | E | [b] com lítio: eleva a litemia. | Diretrizes de transtorno bipolar (CANMAT/ISBD) |
| digoxina | amiodarona |  | sp13 | E | Amiodarona eleva a digoxina: reduzir a dose de digoxina pela metade. | Bases de interação (Micromedex, Lexicomp) e bula |
| digoxina | k_down |  | sp13 | A | [b] pode baixar o potássio e aumentar a toxicidade da digoxina. | Bases de interação (Micromedex, Lexicomp) e bula |
| bb | bcc_ndhp |  | sp13 | E | Betabloqueador com verapamil ou diltiazem: bradicardia e bloqueio. | Bases de interação (Micromedex, Lexicomp) e bula |
| bb_ns | bcc_ndhp |  | sp13 | E | Betabloqueador com verapamil ou diltiazem: bradicardia e bloqueio. | Bases de interação (Micromedex, Lexicomp) e bula |
| bb | central |  | sp13 | A | [a] com [b]: bradicardia; a suspensão da clonidina com betabloqueador causa rebote hipertensivo grave. | Bases de interação (Micromedex, Lexicomp) e bula |
| bb_ns | central |  | sp13 | A | [a] com [b]: bradicardia e rebote hipertensivo na suspensão. | Bases de interação (Micromedex, Lexicomp) e bula |
| nitrato | ipde5 |  | sp13 | E | Nitrato com sildenafila ou tadalafila: hipotensão grave. Contraindicado. | Bases de interação (Micromedex, Lexicomp) e bula |
| alfa_bloq | alfa_bloq |  | sp12 | E | Dois alfabloqueadores ([a] e [b]): duplicidade com hipotensão ortostática. | Bases de interação (Micromedex, Lexicomp) e bula |
| iache | antimuscarinico |  | sp13 | E | [a] com [b]: efeitos opostos. Em geral é cascata de prescrição (incontinência pela donepezila tratada com anticolinérgico). | Critérios de Beers da AGS, 2023 |
| anticonv_indutor | contraceptivo |  | sp13 | E | [a] reduz o efeito do contraceptivo hormonal: risco de gestação. Usar DIU ou outro método. | Bases de interação (Micromedex, Lexicomp) e bula |
| rifamicina | contraceptivo |  | sp13 | E | Rifampicina reduz o efeito do contraceptivo hormonal: usar método de barreira ou DIU. | Manual de Recomendações para o Controle da Tuberculose no Brasil (Ministério da Saúde) |
| rifamicina | estatina |  | sp13 | A | Rifampicina reduz o efeito da estatina. | Manual de Recomendações para o Controle da Tuberculose no Brasil (Ministério da Saúde) |
| sulfonilureia | azolico |  | sp13 | E | [b] eleva a sulfonilureia: risco de hipoglicemia. | Bases de interação (Micromedex, Lexicomp) e bula |
| sulfonilureia | sulfa |  | sp13 | E | [b] eleva a sulfonilureia: risco de hipoglicemia. | Bases de interação (Micromedex, Lexicomp) e bula |
| sulfonilureia | sulfonilureia |  | sp12 | E | Duas sulfonilureias ([a] e [b]): duplicidade. | Bases de interação (Micromedex, Lexicomp) e bula |
| sulfonilureia | insulina |  | sp13 | A | [a] com insulina: risco somado de hipoglicemia; revisar a necessidade da sulfonilureia. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| levotiroxina | calcio |  | ad4 | E | Cálcio reduz a absorção da levotiroxina: separar por 4 horas. | Consenso brasileiro de hipotireoidismo (SBEM) |
| levotiroxina | ferro |  | ad4 | E | Ferro reduz a absorção da levotiroxina: separar por 4 horas. | Consenso brasileiro de hipotireoidismo (SBEM) |
| levotiroxina | ibp |  | sp13 | A | [b] reduz a absorção da levotiroxina; considerar ao interpretar o TSH. | Consenso brasileiro de hipotireoidismo (SBEM) |
| bisfosfonato | calcio |  | ad4 | E | Cálcio no mesmo horário anula a absorção do alendronato: tomar o cálcio em outro momento do dia. | Diretrizes brasileiras para osteoporose (ABRASSO, FEBRASGO) |
| ibp | ibp |  | sp12 | E | Dois inibidores de bomba de prótons: duplicidade. | Bases de interação (Micromedex, Lexicomp) e bula |
| estatina | estatina |  | sp12 | E | Duas estatinas ([a] e [b]): duplicidade. | Bases de interação (Micromedex, Lexicomp) e bula |
| isrs | isrs |  | sp12 | E | Dois ISRS: duplicidade e risco serotoninérgico. | Bases de interação (Micromedex, Lexicomp) e bula |
| tdf_3tc_dtg | aine |  | sp13 | A | Tenofovir com [b]: risco somado de lesão renal. | PCDT para Manejo da Infecção pelo HIV em Adultos (Ministério da Saúde) |

## 3. Regras por condição clínica, metas e necessidades

| Gatilho | Blocos | Alvo | PF | Peso | Texto | Fonte |
|---|---|---|---|---|---|---|
| sal light e em uso de sraa | Experiência/Outros/Perfil, Situação/Outros | Sal light | sp14 | E | O sal light é rico em cloreto de potássio: com IECA, BRA ou outro medicamento que retém potássio, há risco de hiperpotassemia. Trocar por redução de sal e temperos naturais. | Bases de interação (Micromedex, Lexicomp) e bula |
| sal light e doença renal crônica e sem sraa | Experiência/Outros/Perfil, Situação/Outros | Sal light | sp14 | E | O sal light é rico em cloreto de potássio: evitar na doença renal crônica pelo risco de hiperpotassemia. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| deseja gestar e sem folato | Experiência/Outros/Perfil | Planejamento da gravidez | sp3 | E | Quer engravidar e não usa ácido fólico: começar antes da concepção para prevenir defeitos do tubo neural, com dose definida pelo médico (maior em quem usa anticonvulsivante). | Recomendações da FEBRASGO e do Ministério da Saúde para o planejamento da gravidez |
| hipertensão e PA fora da meta individual | Situação/Outros | Hipertensão | re2 | E | PA [pas]/[pad] mmHg acima da meta ([meta_pa]). | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| hipertensão e PA sistólica < 100 | Situação/Outros | Hipotensão | re3 | E | PA [pas]/[pad] mmHg: hipotensão; rever os anti-hipertensivos. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| hipertensão e sem PA sistólica recente | Situação/Outros | Hipertensão | mo2 | A | Hipertensão sem PA aferida recentemente. | Diretriz Brasileira de Hipertensão Arterial 2025 (SBC, SBH, SBN) |
| diabetes tipo 2 ou diabetes tipo 1 e HbA1c fora da meta individual | Situação/Outros | Diabetes | re2 | E | HbA1c de [hba1c]% acima da meta individual ([meta_hba1c]). | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| diabetes tipo 2 ou diabetes tipo 1 e sem HbA1c recente | Situação/Outros | Diabetes | mo1 | A | Sem hemoglobina glicada recente para avaliar o controle. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| diabetes tipo 2 e HbA1c muito abaixo da meta com hipoglicemiante | Situação/Outros | Diabetes | sp5 | E | HbA1c de [hba1c]% muito baixa para a meta desta pessoa, com medicamento que causa hipoglicemia: risco de supertratamento. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| diabetes tipo 2 e doença cardiovascular, IC ou doença renal e sem isglt2 | Situação/Outros | Diabetes | sp2 | E | Diabetes com doença cardiovascular, insuficiência cardíaca ou doença renal: iSGLT2 indicado independentemente da HbA1c (dapagliflozina no SUS). | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| (diabetes tipo 2 ou diabetes tipo 1 ou hipertensão ou doença renal crônica) e RAC > 29 e sem sraa | Situação/Outros | Albuminúria | sp2 | E | Albuminúria (RAC [rac] mg/g) sem IECA ou BRA. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| (TFG < 60 ou RAC > 29) e sem doença renal crônica | Situação, Situação/Outros, Situação/Outros + Perfil | Doença renal crônica | sp1 | A | TFG [tfg] ou albuminúria sugerem doença renal crônica ainda não registrada: confirmar e acompanhar. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| diabetes tipo 2 ou diabetes tipo 1 e sem creatinina recente | Situação/Outros | Função renal | mo1 | A | Diabetes sem creatinina (TFG) e albuminúria do último ano. | Diretriz da SBD 2026: doença renal do diabetes |
| LDL acima da meta do risco cardiovascular e sem estatina | Situação | Dislipidemia | sp1 | E | LDL de [ldl] mg/dL acima da meta para risco [risco_cv] ([meta_ldl]) e sem estatina. | Diretriz Brasileira de Dislipidemias e Prevenção da Aterosclerose 2025 (SBC) |
| LDL acima da meta do risco cardiovascular e em uso de estatina | Situação/Outros | Dislipidemia | re2 | E | LDL de [ldl] mg/dL acima da meta para risco [risco_cv] ([meta_ldl]) apesar da estatina: verificar adesão e intensificar (estatina de alta intensidade, ezetimiba). | Diretriz Brasileira de Dislipidemias e Prevenção da Aterosclerose 2025 (SBC) |
| (doença arterial coronariana ou AVC prévio ou (diabetes tipo 2 e idade ≥ 40)) e sem estatina e sem LDL recente | Perfil, Situação/Outros | Prevenção cardiovascular | sp2 | E | Indicação de estatina pelo risco cardiovascular ([risco_cv]), mesmo sem LDL disponível. | Diretriz Brasileira de Dislipidemias e Prevenção da Aterosclerose 2025 (SBC) |
| doença arterial coronariana ou AVC prévio ou doença arterial periférica e sem antiplaq nem aas nem anticoag | Situação/Outros | Doença aterosclerótica | sp2 | E | Doença aterosclerótica sem antiagregante plaquetário. | Diretriz Brasileira de Dislipidemias e Prevenção da Aterosclerose 2025 (SBC) |
| insuficiência cardíaca e sem isglt2 | Situação/Outros | Insuficiência cardíaca | sp2 | A | IC sem iSGLT2 (um dos 4 pilares do tratamento da IC com fração reduzida). | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| insuficiência cardíaca e sem bb nem bb_ns | Situação/Outros | Insuficiência cardíaca | sp2 | A | IC sem betabloqueador com evidência (carvedilol, bisoprolol ou succinato de metoprolol). | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| insuficiência cardíaca e sem poupador_k e TFG ≥ 30 | Situação/Outros, Situação/Outros + Perfil | Insuficiência cardíaca | sp2 | A | IC sem antagonista mineralocorticoide (espironolactona). | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| insuficiência cardíaca e sem sraa | Situação/Outros | Insuficiência cardíaca | sp2 | A | IC sem IECA, BRA ou sacubitril-valsartana. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| insuficiência cardíaca e fração de ejeção < 41 e sem isglt2 | Situação/Outros | Insuficiência cardíaca | sp2 | E | IC com fração de ejeção de [fe]% sem iSGLT2. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| insuficiência cardíaca e fração de ejeção < 41 e sem poupador_k e TFG ≥ 30 | Situação/Outros, Situação/Outros + Perfil | Insuficiência cardíaca | sp2 | E | IC com fração de ejeção de [fe]% sem espironolactona. | Diretriz Brasileira de Insuficiência Cardíaca e atualizações da SBC |
| fibrilação atrial e sem anticoag | Situação/Outros | Fibrilação atrial | sp1 | E | Fibrilação atrial sem anticoagulação (CHA₂DS₂-VA [chads]). | Diretrizes de fibrilação atrial (SBC e ESC 2024) |
| asma e sem ics | Situação/Outros | Asma | sp2 | E | Asma sem corticoide inalatório: todo asmático precisa de ICS (no SUS, budesonida + formoterol ou beclometasona). | GINA 2025 (asma) |
| DPOC e sem lama nem laba | Situação/Outros | DPOC | sp2 | E | DPOC sintomática sem broncodilatador de longa ação (LAMA ou LABA). | GOLD 2025 (DPOC) |
| DPOC e fumante | Perfil, Situação/Outros | Tabagismo | sp1 | E | DPOC em fumante: cessar o tabagismo é a intervenção que mais muda o prognóstico. | GOLD 2025 (DPOC) |
| fumante e sem DPOC | Perfil, Situação | Tabagismo | sp1 | A | Tabagismo ativo sem abordagem: oferecer apoio para parar de fumar. | PCDT do Tabagismo (Ministério da Saúde) |
| osteoporose e sem bisfosfonato | Situação/Outros | Osteoporose | sp2 | A | Osteoporose sem tratamento antirreabsortivo. | Diretrizes brasileiras para osteoporose (ABRASSO, FEBRASGO) |
| osteoporose e sem calcio nem vitd | Situação/Outros | Osteoporose | sp2 | A | Osteoporose sem cálcio e vitamina D. | Diretrizes brasileiras para osteoporose (ABRASSO, FEBRASGO) |
| hipotireoidismo e sem levotiroxina | Situação/Outros | Hipotireoidismo | sp1 | E | Hipotireoidismo sem levotiroxina. | Consenso brasileiro de hipotireoidismo (SBEM) |
| gota e ácido úrico > 6 e sem hipouricemiante | Situação/Outros | Gota | sp1 | A | Gota com ácido úrico de [acido_urico] mg/dL sem hipouricemiante. | Recomendações da Sociedade Brasileira de Reumatologia para gota |
| gestante e sem folato | Perfil | Gestação | sp3 | A | Gestante: suplementação de ácido fólico (e de ferro a partir da 20ª semana). | Manual de Gestação de Alto Risco e Pré-natal (Ministério da Saúde) |
| carga anticolinérgica ≥ 3 e idade ≥ 65 | Perfil | Carga anticolinérgica | sp16 | E | Carga anticolinérgica total de [acb] (escala ACB) em pessoa idosa: risco de confusão, quedas e declínio cognitivo. | Escala de carga anticolinérgica (Anticholinergic Cognitive Burden) |
| 3 ou mais sedativos e idade ≥ 65 | Perfil | Sedativos | sp13 | E | [sedativos] medicamentos que agem no sistema nervoso central em pessoa idosa: risco alto de quedas e fraturas. | Critérios de Beers da AGS, 2023 |
| (quedas ou sintoma: queda) e em uso de sedativo ou ortostat | Experiência/Outros/Perfil, Queixa/Outros, Situação/Outros | Quedas | sp16 | E | Quedas recentes em uso de medicamento que causa sedação ou hipotensão ortostática: revisar a farmacoterapia. | Critérios STOPP/START, versão 3 (2023) |
| menor glicemia < 70 e em uso de hipoglic | Situação/Outros | Hipoglicemia | re3 | E | Glicemia de [glic_min] mg/dL em uso de medicamento que causa hipoglicemia. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| maior glicemia > 299 | Situação/Outros | Hiperglicemia | re2 | E | Glicemia de [glic_max] mg/dL: hiperglicemia importante. Encaminhar para avaliação no mesmo dia se houver sintomas. | Diretriz da Sociedade Brasileira de Diabetes 2025 |
| frequência cardíaca < 55 e em uso de bradi | Situação/Outros | Bradicardia | re3 | E | Frequência cardíaca de [fc] bpm em uso de medicamento que reduz a frequência. | Bula aprovada pela Anvisa |
| asma e ACT < 20 | Situação/Outros | Asma | re2 | E | Asma não controlada (ACT [act]). | GINA 2025 (asma) |
| potássio > 5.5 | Situação/Outros | Hiperpotassemia | re3 | E | Potássio de [k] mEq/L: hiperpotassemia; revisar medicamentos que retêm potássio. | KDIGO 2024 (DRC) e KDIGO diabetes na DRC |
| 2 ou mais medicamentos que prolongam o QT | Situação | Intervalo QT | sp13 | E | Dois ou mais medicamentos que prolongam o QT ([lista_qt]). | Bases de interação (Micromedex, Lexicomp) e bula |

## 4. Fatos publicados pelos blocos

### Situações clínicas (medicamentos reconhecidos e exames)

- **Situação 0** · condições: diabetes tipo 2, dislipidemia, hipertensão · medicamentos: Hidroclorotiazida (25.0/dia), Metformina (500.0/dia) · exames: creatinina 0.9, potássio 4.2, LDL 192.0, ct 260.0, hdl 40.0, triglicerídeos 140.0, PA sistólica 150, pad 90, menor glicemia 150, maior glicemia 150
- **Situação 1** · condições: doença arterial coronariana, diabetes tipo 2, hipertensão · medicamentos: AAS (100.0/dia), Metformina (1700.0/dia), Enalapril (20.0/dia), Atorvastatina (80.0/dia), Carvedilol (12.5/dia), Ibuprofeno (1800.0/dia) [automedicação] · exames: creatinina 1.3, potássio 4.8, LDL 21.0, ct 98.0, hdl 53.0, triglicerídeos 120.0, PA sistólica 138, pad 86, menor glicemia 110, maior glicemia 110
- **Situação 2** · condições: diabetes tipo 2 · medicamentos: Metformina (2550.0/dia) · exames: creatinina 1.1, HbA1c 8.3, ct 280.0, PA sistólica 122, pad 83, menor glicemia 150, maior glicemia 150
- **Situação 3** · condições: cancer, diabetes tipo 2 · medicamentos: Metformina (1000.0/dia), Glibenclamida (5.0/dia), Acarbose (150.0/dia) [não toma] · exames: creatinina 1.0, HbA1c 7.9, ct 210.0, PA sistólica 150, pad 100, menor glicemia 140, maior glicemia 140
- **Situação 4** · condições: asma, hipertensão · medicamentos: Beclometasona (800.0/dia), Formoterol (48.0/dia), Hidroclorotiazida (25.0/dia), Atenolol (25.0/dia) · exames: PA sistólica 136, pad 95, menor glicemia 99, maior glicemia 99
- **Situação 5** · condições: ansiedade, depressão, fibromialgia, hipertensão · medicamentos: Dipirona (2000.0/dia), Ibuprofeno (1800.0/dia), Fluoxetina (20.0/dia), Anlodipino (10.0/dia) · exames: creatinina 0.8, PA sistólica 145, pad 99, menor glicemia 70, maior glicemia 70
- **Situação 6** · condições: ansiedade, diabetes tipo 2 · medicamentos: Citalopram (10.0/dia), Vildagliptina (100.0/dia), Dapagliflozina (10.0/dia) · exames: creatinina 1.2, HbA1c 9.0, PA sistólica 107, pad 73, menor glicemia 146, maior glicemia 146
- **Situação 7** · condições: diabetes tipo 2, hipertensão · medicamentos: Insulina detemir (15.0/dia), Metformina (2550.0/dia) [não toma], Glimepirida (8.0/dia) [não toma], Nifedipino (20.0/dia) · exames: creatinina 1.4, HbA1c 8.2, ct 180.0, PA sistólica 146, pad 91, menor glicemia 138, maior glicemia 138
- **Situação 8** · condições: diabetes tipo 2, hipertensão · medicamentos: Clortalidona (12.5/dia), Pioglitazona (30.0/dia) · exames: nenhum
- **Situação 9** · condições: asma, HIV · medicamentos: Tenofovir + lamivudina + dolutegravir (300.0/dia), Formoterol (48.0/dia) · exames: PA sistólica 162, pad 112, menor glicemia 110, maior glicemia 110
- **Situação 10** · condições: valvar · medicamentos: Varfarina (2.5/dia) · exames: RNI 1.5
- **Situação 11** · condições: ansiedade, insuficiência cardíaca · medicamentos: Succinato de metoprolol (50.0/dia), Captopril (50.0/dia), Espironolactona (25.0/dia), Digoxina (0.125/dia), Vitamina D (200.0/dia) [automedicação] · exames: creatinina 1.4, potássio 5.4, frequência cardíaca 54.0, digoxina sérica 1.2, PA sistólica 132, pad 85
- **Situação 12** · condições: depressão, hipertensão · medicamentos: Enalapril (20.0/dia), Losartana (50.0/dia), Bupropiona (150.0/dia), Amitriptilina (25.0/dia) · exames: creatinina 1.0, potássio 4.6, PA sistólica 145, pad 93, menor glicemia 180, maior glicemia 180
- **Situação 13** · condições: diabetes tipo 2, hipertensão · medicamentos: Enalapril (20.0/dia), Hidroclorotiazida (25.0/dia) [não toma], Anlodipino (10.0/dia) [não toma], Glibenclamida (5.0/dia) · exames: creatinina 1.6, potássio 5.2, PA sistólica 94, pad 68, menor glicemia 88, maior glicemia 88
- **Situação 14** · condições: dislipidemia, hipertensão, insonia · medicamentos: Sinvastatina (20.0/dia), Valsartana (160.0/dia), Nimesulida (200.0/dia) [automedicação], Clonazepam (0.25/dia), Esomeprazol (20.0/dia) [automedicação] · exames: ct 290.0, PA sistólica 139, pad 85, menor glicemia 91, maior glicemia 91
- **Situação 15** · condições: diabetes tipo 1, hipertensão · medicamentos: Insulina NPH (25.0/dia), Insulina regular (10.0/dia), Empagliflozina (10.0/dia), Enalapril (20.0/dia), Glibenclamida (10.0/dia) · exames: creatinina 1.5, RAC 280.0, LDL 148.0, ct 238.0, hdl 50.0, triglicerídeos 200.0, PA sistólica 160, pad 109, menor glicemia 137, maior glicemia 137
- **Situação 16** · condições: dislipidemia, hipertensão, osteoporose · medicamentos: Captopril (50.0/dia), Hidroclorotiazida (25.0/dia), Sinvastatina (20.0/dia), Enalapril (20.0/dia), Hidroclorotiazida (25.0/dia), Atorvastatina (10.0/dia), Carbonato de cálcio + colecalciferol (1000.0/dia), Alendronato de sódio (10.0/dia) · exames: creatinina 1.1, LDL 148.0, ct 238.0, hdl 50.0, triglicerídeos 200.0, PA sistólica 160, pad 109, menor glicemia 137, maior glicemia 137
- **Situação 17** · condições: diabetes tipo 2, insuficiência cardíaca · medicamentos: Bisoprolol (20.0/dia), Lisinopril (20.0/dia), Hidroclorotiazida (15.0/dia), Metformina (1700.0/dia), Pioglitazona (30.0/dia) · exames: creatinina 1.8, potássio 5.0, PA sistólica 122, pad 76, menor glicemia 140, maior glicemia 140
- **Situação 18** · condições: diabetes tipo 2 · medicamentos: Metformina (1700.0/dia), Acarbose (450.0/dia) [não toma] · exames: creatinina 1.2, HbA1c 8.4, PA sistólica 143, pad 82, menor glicemia 170, maior glicemia 170
- **Situação 19** · condições: diabetes tipo 2, dislipidemia, hipertensão · medicamentos: Sinvastatina (10.0/dia), Ômega 3, Propranolol (80.0/dia), Clonidina (0.6/dia), Metformina (1000.0/dia), Insulina NPH (26.0/dia) · exames: creatinina 1.3, HbA1c 7.7, PA sistólica 125, pad 83, menor glicemia 146, maior glicemia 180
- **Situação 20** · condições: diabetes tipo 2 · medicamentos: Metformina (1500.0/dia), Glibenclamida (5.0/dia), Saxagliptina (5.0/dia) · exames: HbA1c 8.1, PA sistólica 134, pad 93, menor glicemia 148, maior glicemia 193
- **Situação 21** · condições: diabetes tipo 2 · medicamentos: Metformina (2550.0/dia), Gliclazida (30.0/dia) · exames: menor glicemia 354, maior glicemia 354
- **Situação 22** · condições: hipertensão · medicamentos: Anlodipino (10.0/dia) · exames: PA sistólica 167, pad 124
- **Situação 23** · condições: hipertensão · medicamentos: Anlodipino (10.0/dia), Alfametildopa (1000.0/dia) · exames: creatinina 1.0, PA sistólica 155, pad 109, menor glicemia 197, maior glicemia 197
- **Situação 24** · condições: diabetes tipo 2, doença renal crônica, hipertensão · medicamentos: Metformina (2550.0/dia), Glibenclamida (10.0/dia), Losartana (100.0/dia), Hidroclorotiazida (25.0/dia) · exames: creatinina 1.9, potássio 5.1, RAC 320.0, HbA1c 7.8, LDL 118.0, PA sistólica 142, pad 88
- **Situação 25** · condições: fibrilação atrial, hipertensão, insuficiência cardíaca · medicamentos: Varfarina (5.0/dia), Amiodarona (200.0/dia), Sinvastatina (40.0/dia), Digoxina (0.25/dia), Furosemida (40.0/dia) · exames: creatinina 1.2, potássio 3.3, frequência cardíaca 52.0, RNI 4.2, PA sistólica 118, pad 72
- **Situação 26** · condições: DPOC, hipertensão · medicamentos: Salbutamol (100.0/dia), Propranolol (80.0/dia), Prednisona (20.0/dia) [automedicação] · exames: PA sistólica 134, pad 84
- **Situação 27** · condições: drge, hipotireoidismo · medicamentos: Levotiroxina (75.0/dia), Omeprazol (20.0/dia), Carbonato de cálcio + colecalciferol (500.0/dia) · exames: TSH 9.4
- **Situação 28** · condições: gota, hipertensão, obesidade · medicamentos: Alopurinol (300.0/dia), Colchicina (1.5/dia), Hidroclorotiazida (25.0/dia), Diclofenaco (150.0/dia) [automedicação] · exames: creatinina 1.5, ácido úrico 9.1, PA sistólica 146, pad 92
- **Situação 29** · condições: epilepsia · medicamentos: Ácido valproico (500.0/dia) · exames: enzimas hepáticas 24.0
- **Situação 30** · condições: depressão, hipertensão, insonia · medicamentos: Paroxetina (20.0/dia), Diazepam (10.0/dia), Dexclorfeniramina (6.0/dia) [automedicação], Losartana (50.0/dia) · exames: creatinina 0.9, potássio 4.3, sódio 133.0, PA sistólica 128, pad 78
- **Situação 31** · condições: drge, hipertensão, oa · medicamentos: Diclofenaco (150.0/dia), Losartana (100.0/dia), Hidroclorotiazida (25.0/dia), Omeprazol (20.0/dia), Paracetamol (1500.0/dia) · exames: creatinina 1.3, potássio 4.9, PA sistólica 148, pad 90
- **Situação 32** · condições: asma · medicamentos: Salbutamol · exames: ACT 14.0
- **Situação 33** · condições: doença arterial coronariana, diabetes tipo 2, hipertensão, obesidade · medicamentos: Metformina (2000.0/dia), Sinvastatina (20.0/dia), AAS (100.0/dia), Enalapril (40.0/dia), Carvedilol (50.0/dia) · exames: creatinina 1.0, potássio 4.6, HbA1c 8.1, LDL 98.0, PA sistólica 128, pad 78
- **Situação 34** · condições: hipertensão, insuficiência cardíaca · medicamentos: Furosemida (40.0/dia), Enalapril (20.0/dia), Carvedilol (50.0/dia), Ibuprofeno [automedicação] · exames: creatinina 1.1, potássio 4.4, fração de ejeção 32.0, PA sistólica 112, pad 70
- **Situação 35** · condições: demência, hipertensão · medicamentos: Donepezila (10.0/dia), Oxibutinina (15.0/dia), Anlodipino (5.0/dia), Risperidona (1.0/dia) · exames: frequência cardíaca 58.0, PA sistólica 126, pad 76
- **Situação 36** · condições: hipertensão, hiperplasia prostática · medicamentos: Doxazosina (4.0/dia), Tansulosina (0.4/dia), Finasterida (5.0/dia), Anlodipino (10.0/dia) · exames: PA sistólica 96, pad 60
- **Situação 37** · condições: diabetes tipo 2, tuberculose · medicamentos: RHZE (esquema básico da tuberculose) (3/dia), Metformina (1700.0/dia) · exames: HbA1c 7.4
- **Situação 38** · condições: transtorno bipolar, hipertensão · medicamentos: Carbonato de lítio (900.0/dia), Hidroclorotiazida (25.0/dia), Ibuprofeno (1200.0/dia) [automedicação] · exames: creatinina 1.0, TSH 3.1, litemia 1.4, PA sistólica 132, pad 84
- **Situação 39** · condições: AVC prévio, dislipidemia, hipertensão · medicamentos: Clopidogrel (75.0/dia), Omeprazol (20.0/dia), Atorvastatina (20.0/dia), Losartana (100.0/dia) · exames: creatinina 1.0, potássio 4.5, LDL 88.0, PA sistólica 136, pad 82
- **Situação 40** · condições: anemia, hipotireoidismo · medicamentos: Sulfato ferroso (80.0/dia), Levotiroxina (50.0/dia) · exames: TSH 6.2, hb 9.8, ferritina 8.0
- **Situação 41** · condições: enxaqueca, epilepsia · medicamentos: Carbamazepina (400.0/dia), Contraceptivo oral combinado (0.03/dia) · exames: sódio 137.0

### Outras informações que publicam fatos

- **Outros 1**: Armazena os medicamentos no banheiro. Gosta de utilizar o chá de uma planta que não se lem → `{"fitoterapico_desconhecido": true}`
- **Outros 8**: Tem alergia a penicilinas. → `{"alergia": ["betalactamico"]}`
- **Outros 9**: Tem alergia a betalactâmicos. → `{"alergia": ["betalactamico"]}`
- **Outros 24**: Relata que "um dos rins não está funcionando direito" (SIC). → `{"drc_relato": true}`
- **Outros 36**: Diz que tem alergia a anti-inflamatórios. → `{"alergia": ["aine"]}`
- **Outros 37**: Tem alergia ao paracetamol. → `{"alergia": ["paracetamol"]}`
- **Outros 41**: Tem alergia a eritromicina. → `{"alergia": ["macrolideo"]}`
- **Outros 59**: Trouxe exames recentes: creatinina 1,7 mg/dL e potássio 5,3 mEq/L. → `{"labs": {"creat": 1.7, "k": 5.3}}`
- **Outros 60**: Diz que o nefrologista falou que "os rins estão funcionando pela metade" (SIC). → `{"drc_relato": true}`
- **Outros 61**: Caiu duas vezes nos últimos 6 meses, uma delas no banheiro à noite. → `{"quedas": true}`
- **Outros 62**: Está tentando engravidar há 4 meses. → `{"contracepcao": false, "deseja_gestar": true}`
- **Outros 63**: Usa anticoncepcional oral há 5 anos. → `{"contracepcao": true, "meds": ["contraceptivo_oral"]}`
- **Outros 64**: Toma chá de erva-de-são-joão para ansiedade, comprado na feira. → `{"meds": ["erva_sao_joao"], "automed": ["erva_sao_joao"]}`
- **Outros 65**: Toma ginkgo biloba por conta própria "para a memória" (SIC). → `{"meds": ["ginkgo"], "automed": ["ginkgo"]}`
- **Outros 66**: Usa sal light em casa "para cuidar da pressão" (SIC). → `{"sal_light": true}`
- **Outros 67**: Toma omeprazol por conta própria há 3 anos, sem receita, "para proteger o estômago" (SIC). → `{"meds": ["omeprazol"], "automed": ["omeprazol"], "ibp_sem_indicacao": true}`
- **Outros 68**: Usa diclofenaco por conta própria quase todos os dias para dor nas costas. → `{"meds": ["diclofenaco"], "automed": ["diclofenaco"]}`
- **Outros 69**: Tem alergia a sulfa. → `{"alergia": ["sulfa"]}`
- **Outros 70**: Tem glaucoma de ângulo fechado, acompanhado pelo oftalmologista. → `{"glaucoma_fechado": true}`
- **Outros 71**: Teve crises convulsivas na adolescência. → `{"convulsao": true}`
- **Outros 72**: Tem enxaqueca com aura. → `{"enxaqueca_aura": true}`
- **Outros 73**: Mede a glicemia em casa todos os dias e anota em um caderno. → `{"automonitora": true}`
- **Outros 74**: Esquece de tomar os medicamentos com frequência, principalmente à noite. → `{"esquece": true}`
- **Outros 75**: Faz hemodiálise três vezes por semana. → `{"drc_relato": true, "dialise": true, "cond": ["drc"]}`
- **Outros 76**: Recebeu ontem uma prescrição de claritromicina do dentista, para uma infecção. → `{"meds": ["claritromicina"]}`
- **Outros 77**: Toma um suplemento de potássio indicado por um amigo. → `{"meds": ["cloreto_potassio"], "automed": ["cloreto_potassio"]}`
- **Outros 78**: Tem hiperplasia prostática e às vezes tem dificuldade para urinar. → `{"cond": ["hpb"]}`
- **Outros 79**: Trouxe exame recente: hemoglobina glicada de 6,1%. → `{"labs": {"hba1c": 6.1}}`
- **Outros 80**: Trouxe exame com TFG estimada pelo laboratório: 38 mL/min/1,73 m². → `{"labs": {"tfg": 38}}`
- **Outros 81**: Diz que fica com tontura ao se levantar da cama. → `{"sint": ["tontura"]}`
- **Outros 82**: Tem gota e já teve duas crises este ano. → `{"cond": ["gota"]}`

### Queixas que publicam sintomas

- **Queixa 0** (Insônia): insonia
- **Queixa 2** (Tosse, resfriado e gripe): tosse
- **Queixa 3** (Tosse, resfriado e gripe): tosse, febre
- **Queixa 5** (Aftas): dor
- **Queixa 6** (Azia e má digestão): dispepsia
- **Queixa 8** (Cólica, gases e constipação): constipacao, dor
- **Queixa 9** (Tosse, resfriado e gripe): congestao
- **Queixa 10** (Congestão nasal e rinite): congestao, dor
- **Queixa 11** (Cólica, gases e constipação): constipacao
- **Queixa 12** (Cólica, gases e constipação): constipacao, dor
- **Queixa 17** (Diarreia e desidratação): diarreia, desidratacao
- **Queixa 18** (Diarreia e desidratação): diarreia
- **Queixa 19** (Disúria): itu
- **Queixa 20** (Dores): dor
- **Queixa 21** (Dores): dor, cefaleia
- **Queixa 22** (Dores): dor, cefaleia
- **Queixa 23** (Dores): dor
- **Queixa 24** (Dores): dor
- **Queixa 25** (Dores): dor
- **Queixa 26** (Febre): dor, febre, mialgia
- **Queixa 27** (Dores): dor, mialgia
- **Queixa 28** (Enjoo): nausea
- **Queixa 30** (Febre): febre
- **Queixa 31** (Febre): febre
- **Queixa 32** (Cólica, gases e constipação): flatulencia
- **Queixa 33** (Fraqueza): fraqueza
- **Queixa 34** (Ferimentos, queimaduras e picadas): sangramento
- **Queixa 35** (Insônia): insonia
- **Queixa 36** (Cólica, gases e constipação): flatulencia, dor
- **Queixa 44** (Tosse, resfriado e gripe): tosse, congestao
- **Queixa 45** (Tosse, resfriado e gripe): tosse, febre, dor, congestao
- **Queixa 46** (Congestão nasal e rinite): congestao
- **Queixa 48** (Olhos secos): boca_seca
- **Queixa 49** (Hemorroidas): sangramento, dor
- **Queixa 50** (Varizes): edema
- **Queixa 52** (Dores): dor

## 5. Limites conhecidos

- O motor não calcula o escore PREVENT nem o risco de sangramento (HAS-BLED); usa critérios clínicos simplificados.
- A fração de ejeção só é conhecida quando a situação informa; sem ela, os 4 pilares da IC contam como aceitos, não essenciais.
- A dose diária é lida do texto (dose × número de tomadas). Esquemas complexos (doses diferentes em dias diferentes) podem não ser lidos.
- Fitoterápicos de composição desconhecida geram alerta genérico; o motor não identifica a planta.
- O gabarito é didático e não substitui o julgamento clínico nem a consulta às diretrizes completas.
