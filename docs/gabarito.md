# Gabarito didático dos problemas da farmacoterapia

Ficha "Problemas da farmacoterapia": desenvolvida pela Profa. Dra. Thaís Teles de Souza (UFPB) e adaptada pelo Prof. Dr. Wallace Entringer Bottacin (UFPE).

Gerado por `tools/gen_gabarito.py`. **E** = essencial (conta para a nota); **A** = aceito (vale pontos extras). Estas são as anotações próprias de cada trecho. As regras que cruzam blocos (função renal, idade, sexo, gestação, peso, álcool, alergias, interações, metas e reações adversas sugeridas pela queixa) são do motor de regras e estão documentadas em `docs/matriz-de-cruzamentos.md`.

## Situação clínica

| Trecho | PF | Alvo | Justificativa | Peso |
|---|---|---|---|---|
| 0: HMP: HAS, DM, DSLP | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | Hidroclorotiazida | Prescrita pela manhã, tomada à noite: o diurético à noite causa noctúria e atrapalha o sono. | E |
| 0: HMP: HAS, DM, DSLP | sp1 · Condição clínica sem tratamento | Dislipidemia | LDL 192 mg/dL em pessoa com diabetes e sem estatina. | E |
| 0: HMP: HAS, DM, DSLP | re2 · Tratamento não efetivo sem causa definida | Hipertensão | PA 150/90 mmHg, acima da meta para quem tem diabetes (abaixo de 130/80 mmHg). | E |
| 0: HMP: HAS, DM, DSLP | sp4 · Medicamento prescrito em subdose | Metformina | Metformina 500 mg/dia está abaixo da dose usual eficaz, com glicemia de jejum de 150 mg/dL. | E |
| 0: HMP: HAS, DM, DSLP | mo1 · Necessidade de exame laboratorial | Diabetes | Não há hemoglobina glicada para avaliar o controle do diabetes. | A |
| 1: HMP: HAS, DM, IAM (colocou 1 stent esse ano) | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | AAS | Prescrito no almoço, tomado pela manhã. | A |
| 1: HMP: HAS, DM, IAM (colocou 1 stent esse ano) | ad10 · Omissão de doses | Metformina | Prescrita 1-1-1, tomada 1-1-0: omite a dose da noite. | E |
| 1: HMP: HAS, DM, IAM (colocou 1 stent esse ano) | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | Atorvastatina | Prescrita à noite, tomada pela manhã. | A |
| 1: HMP: HAS, DM, IAM (colocou 1 stent esse ano) | ad13 · Automedicação indevida | Ibuprofeno | Ibuprofeno por automedicação para dor de cabeça. | E |
| 1: HMP: HAS, DM, IAM (colocou 1 stent esse ano) | sp13 · Interação medicamento-medicamento | Ibuprofeno + AAS | O ibuprofeno reduz o efeito antiagregante do AAS e soma risco de sangramento. | E |
| 1: HMP: HAS, DM, IAM (colocou 1 stent esse ano) | sp13 · Interação medicamento-medicamento | Ibuprofeno + enalapril | Anti-inflamatório reduz o efeito anti-hipertensivo e aumenta risco renal com IECA. | A |
| 1: HMP: HAS, DM, IAM (colocou 1 stent esse ano) | sp9 · Medicamento inapropriado ou contraindicado | Ibuprofeno | Anti-inflamatório aumenta o risco cardiovascular após infarto. | E |
| 1: HMP: HAS, DM, IAM (colocou 1 stent esse ano) | sp2 · Necessidade de medicamento adicional | Antiagregação dupla | Stent colocado este ano: costuma exigir um segundo antiagregante (inibidor de P2Y12) por 6 a 12 meses. Confirmar com o cardiologista. | A |
| 1: HMP: HAS, DM, IAM (colocou 1 stent esse ano) | re2 · Tratamento não efetivo sem causa definida | Hipertensão | PA 138/86 mmHg, acima da meta para alto risco cardiovascular (abaixo de 130/80 mmHg). | A |
| 2: HMP: DM | re2 · Tratamento não efetivo sem causa definida | Diabetes | HbA1c 8,3% com metformina em dose plena e tomada corretamente. | E |
| 2: HMP: DM | sp2 · Necessidade de medicamento adicional | Diabetes | Precisa de um segundo antidiabético para atingir HbA1c abaixo de 7%. | E |
| 2: HMP: DM | sp3 · Necessidade de tratamento preventivo | Estatina | Pessoa com diabetes e colesterol total de 280 mg/dL sem estatina. | E |
| 2: HMP: DM | mo1 · Necessidade de exame laboratorial | Perfil lipídico | Teste rápido de colesterol total: pedir perfil lipídico completo. | A |
| 3: HMP: DM, Câncer no fêmur em remissão há 4 anos. | ad6 · Descontinuação indevida | Acarbose | Desistiu da acarbose por conta dos efeitos adversos. | E |
| 3: HMP: DM, Câncer no fêmur em remissão há 4 anos. | re3 · Reação adversa dose-dependente (tipo A) | Acarbose | Efeitos gastrointestinais da acarbose são dose-dependentes (tipo A). | E |
| 3: HMP: DM, Câncer no fêmur em remissão há 4 anos. | sp1 · Condição clínica sem tratamento | Pressão arterial | PA 150/100 mmHg sem nenhum anti-hipertensivo: confirmar o diagnóstico de hipertensão. | E |
| 3: HMP: DM, Câncer no fêmur em remissão há 4 anos. | mo2 · Necessidade de monitoramento não laboratorial | Pressão arterial | Confirmar a PA com novas aferições ou MRPA. | A |
| 3: HMP: DM, Câncer no fêmur em remissão há 4 anos. | re1 · Tratamento não efetivo por problema no processo de uso | Diabetes | HbA1c 7,9% com abandono da acarbose. | A |
| 3: HMP: DM, Câncer no fêmur em remissão há 4 anos. | sp16 · Alternativa terapêutica mais segura | Glibenclamida | Sulfonilureia de longa ação, com risco de hipoglicemia; há opções mais seguras. | A |
| 4: HMP: Asma, HAS | sp16 · Alternativa terapêutica mais segura | Atenolol | Betabloqueador em pessoa com asma: há anti-hipertensivos mais seguros. | E |
| 4: HMP: Asma, HAS | re2 · Tratamento não efetivo sem causa definida | Hipertensão | PA 136/95 mmHg, acima da meta. | E |
| 4: HMP: Asma, HAS | sp17 · Alternativa terapêutica mais custo-efetiva | Beclometasona + formoterol | Dois inaladores separados: a associação em um único dispositivo simplifica o uso. | A |
| 4: HMP: Asma, HAS | mo2 · Necessidade de monitoramento não laboratorial | Asma | Avaliar o controle da asma (sintomas, uso de resgate) e a técnica inalatória. | A |
| 5: HMP: Fibromialgia, Depressão, Ansiedade, HAS | ad11 · Adição de doses | Dipirona e ibuprofeno | Prescritos se necessário, usados de forma contínua. | E |
| 5: HMP: Fibromialgia, Depressão, Ansiedade, HAS | sp13 · Interação medicamento-medicamento | Ibuprofeno + fluoxetina | Anti-inflamatório com inibidor seletivo de recaptação de serotonina aumenta o risco de sangramento. | E |
| 5: HMP: Fibromialgia, Depressão, Ansiedade, HAS | sp13 · Interação medicamento-medicamento | Ibuprofeno + anlodipino | Anti-inflamatório reduz o efeito anti-hipertensivo. | A |
| 5: HMP: Fibromialgia, Depressão, Ansiedade, HAS | re3 · Reação adversa dose-dependente (tipo A) | Anlodipino | Edema de membros inferiores (++/4+) é efeito dose-dependente do anlodipino 10 mg. | E |
| 5: HMP: Fibromialgia, Depressão, Ansiedade, HAS | re2 · Tratamento não efetivo sem causa definida | Depressão | PHQ-9 de 16 (moderadamente grave) com fluoxetina 20 mg. | E |
| 5: HMP: Fibromialgia, Depressão, Ansiedade, HAS | sp10 · Medicamento ineficaz para o caso | Ibuprofeno | Anti-inflamatórios têm pouca eficácia na fibromialgia (dor 7/10). | E |
| 5: HMP: Fibromialgia, Depressão, Ansiedade, HAS | sp15 · Alternativa terapêutica mais efetiva | Fibromialgia | Antidepressivos com ação analgésica e exercício têm melhor evidência na fibromialgia. | A |
| 5: HMP: Fibromialgia, Depressão, Ansiedade, HAS | re2 · Tratamento não efetivo sem causa definida | Hipertensão | PA 145/99 mmHg, acima da meta. | A |
| 6: HMP: Ansiedade, DM | sp2 · Necessidade de medicamento adicional | Metformina | Diabetes sem metformina, antidiabético de primeira escolha, com HbA1c de 9%. | E |
| 6: HMP: Ansiedade, DM | re2 · Tratamento não efetivo sem causa definida | Diabetes | HbA1c 9% com vildagliptina e dapagliflozina. | E |
| 6: HMP: Ansiedade, DM | sp4 · Medicamento prescrito em subdose | Citalopram | Citalopram 10 mg está abaixo da dose usual, com PHQ-9 14 e BAI 16. | E |
| 6: HMP: Ansiedade, DM | sp7 · Frequência ou horário incorreto na prescrição, sem alterar a dose diária | Vildagliptina | Vildagliptina 100 mg/dia costuma ser dividida em 50 mg duas vezes ao dia. | A |
| 7: HMP: DM, HAS | ad2 · Dificuldade na técnica de administração | Insulina detemir | Aplica sempre na mesma região: falta rodízio dos locais de aplicação (risco de lipodistrofia). | E |
| 7: HMP: DM, HAS | ad6 · Descontinuação indevida | Metformina | Não toma a metformina por causa da diarreia. | E |
| 7: HMP: DM, HAS | re3 · Reação adversa dose-dependente (tipo A) | Metformina | Diarreia é efeito dose-dependente da metformina. | E |
| 7: HMP: DM, HAS | ad6 · Descontinuação indevida | Glimepirida | Não toma a glimepirida porque se sente mal, com tontura. | E |
| 7: HMP: DM, HAS | re3 · Reação adversa dose-dependente (tipo A) | Glimepirida | Tontura pode indicar hipoglicemia, efeito dose-dependente da sulfonilureia em dose máxima (8 mg). | E |
| 7: HMP: DM, HAS | re1 · Tratamento não efetivo por problema no processo de uso | Diabetes | HbA1c 8,2% com dois antidiabéticos abandonados. | E |
| 7: HMP: DM, HAS | sp15 · Alternativa terapêutica mais efetiva | Metformina | Metformina de liberação prolongada costuma causar menos diarreia. | A |
| 7: HMP: DM, HAS | re2 · Tratamento não efetivo sem causa definida | Hipertensão | PA 146/91 mmHg, acima da meta. | A |
| 8: HMP: DM, HAS | mo1 · Necessidade de exame laboratorial | Diabetes e risco cardiovascular | Sem exames recentes: pedir HbA1c, glicemia, perfil lipídico e função renal. | E |
| 8: HMP: DM, HAS | mo2 · Necessidade de monitoramento não laboratorial | Pressão arterial | Aferir a pressão arterial. | E |
| 8: HMP: DM, HAS | mo3 · Necessidade de automonitoramento | Glicemia | Considerar automonitoramento da glicemia capilar. | A |
| 8: HMP: DM, HAS | sp2 · Necessidade de medicamento adicional | Metformina | Diabetes tratado só com pioglitazona, sem metformina. | A |
| 9: HMP: HIV (há 10 anos), Asma | sp9 · Medicamento inapropriado ou contraindicado | Formoterol | Broncodilatador de longa ação sem corticoide inalatório é contraindicado na asma. | E |
| 9: HMP: HIV (há 10 anos), Asma | sp2 · Necessidade de medicamento adicional | Corticoide inalatório | A asma precisa de corticoide inalatório de manutenção. | E |
| 9: HMP: HIV (há 10 anos), Asma | sp1 · Condição clínica sem tratamento | Pressão arterial | PA 162/112 mmHg sem tratamento. | E |
| 9: HMP: HIV (há 10 anos), Asma | mo1 · Necessidade de exame laboratorial | Tenofovir | Monitorar função renal com tenofovir (TDF). | A |
| 10: HMP: Válvula cardíaca prostética (há 3 anos) | re2 · Tratamento não efetivo sem causa definida | Varfarina | RNI 1,5, abaixo da faixa para prótese valvar mecânica (em geral 2,5 a 3,5). | E |
| 10: HMP: Válvula cardíaca prostética (há 3 anos) | sp4 · Medicamento prescrito em subdose | Varfarina | Dose insuficiente para atingir o RNI alvo. | E |
| 10: HMP: Válvula cardíaca prostética (há 3 anos) | mo1 · Necessidade de exame laboratorial | RNI | Repetir o RNI com mais frequência após o ajuste. | A |
| 11: HMP: ICC, Ansiedade | ad10 · Omissão de doses | Captopril | Prescrito 1-1-1, tomado 1-0-1: omite a dose do meio-dia. | E |
| 11: HMP: ICC, Ansiedade | ad13 · Automedicação indevida | Vitamina D | Vitamina D por automedicação. | E |
| 11: HMP: ICC, Ansiedade | sp11 · Medicamento sem indicação clínica | Vitamina D | Sem indicação documentada para a suplementação. | A |
| 11: HMP: ICC, Ansiedade | mo1 · Necessidade de exame laboratorial | Potássio e função renal | Captopril com espironolactona: monitorar potássio e creatinina. | E |
| 11: HMP: ICC, Ansiedade | sp13 · Interação medicamento-medicamento | Captopril + espironolactona | Risco de hipercalemia. | A |
| 11: HMP: ICC, Ansiedade | sp5 · Medicamento prescrito em sobredose | Digoxina | Digoxina sérica de 1,2 ng/mL, acima da faixa recomendada na insuficiência cardíaca (0,5 a 0,9 ng/mL). | A |
| 11: HMP: ICC, Ansiedade | re2 · Tratamento não efetivo sem causa definida | Insuficiência cardíaca | Muito cansaço: sintomas não controlados. | A |
| 12: HMP: HAS, Depressão | sp12 · Duplicidade terapêutica na mesma prescrição | Enalapril + losartana | IECA com BRA: duplo bloqueio do sistema renina-angiotensina, contraindicado. | E |
| 12: HMP: HAS, Depressão | sp9 · Medicamento inapropriado ou contraindicado | Bupropiona | Contraindicada em quem tem história de convulsão. | E |
| 12: HMP: HAS, Depressão | sp13 · Interação medicamento-medicamento | Bupropiona + amitriptilina | A associação reduz o limiar convulsivo e a bupropiona eleva os níveis da amitriptilina. | E |
| 12: HMP: HAS, Depressão | re2 · Tratamento não efetivo sem causa definida | Hipertensão | PA 145/93 mmHg com dois anti-hipertensivos. | A |
| 12: HMP: HAS, Depressão | mo1 · Necessidade de exame laboratorial | Glicemia | Glicemia pós-prandial de 180 mg/dL sem diagnóstico de diabetes: investigar. | A |
| 13: HMP: HAS, DM | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | Enalapril | Prescrito 1-0-1, toma as duas doses juntas pela manhã. | E |
| 13: HMP: HAS, DM | ad6 · Descontinuação indevida | Hidroclorotiazida | Parou por conta da diurese aumentada. | E |
| 13: HMP: HAS, DM | ad9 · Não iniciou o tratamento | Anlodipino | Não iniciou o anlodipino. | E |
| 13: HMP: HAS, DM | re3 · Reação adversa dose-dependente (tipo A) | Enalapril | PA 94/68 mmHg e mal-estar pela manhã: hipotensão pela dose dobrada de enalapril de uma vez. | E |
| 13: HMP: HAS, DM | sp16 · Alternativa terapêutica mais segura | Glibenclamida | Risco de hipoglicemia (glicemia casual 88 mg/dL). | A |
| 14: HMP: HAS, DSLP, Insônia | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | Sinvastatina | Prescrita à noite, tomada pela manhã: a sinvastatina age melhor à noite. | E |
| 14: HMP: HAS, DSLP, Insônia | ad13 · Automedicação indevida | Nimesulida | Nimesulida por automedicação. | E |
| 14: HMP: HAS, DSLP, Insônia | ql2 · Medicamento vencido | Nimesulida | Medicamento vencido. | E |
| 14: HMP: HAS, DSLP, Insônia | ad11 · Adição de doses | Clonazepam | Às vezes toma até 3 comprimidos. | E |
| 14: HMP: HAS, DSLP, Insônia | ad12 · Uso abusivo de medicamento | Clonazepam | Uso de benzodiazepínico acima do prescrito sugere uso abusivo. | A |
| 14: HMP: HAS, DSLP, Insônia | ad13 · Automedicação indevida | Esomeprazol | Esomeprazol por automedicação. | E |
| 14: HMP: HAS, DSLP, Insônia | re3 · Reação adversa dose-dependente (tipo A) | Nimesulida | A queimação no estômago pode ser efeito do anti-inflamatório. | A |
| 14: HMP: HAS, DSLP, Insônia | re1 · Tratamento não efetivo por problema no processo de uso | Dislipidemia | Colesterol total de 290 mg/dL com sinvastatina tomada no horário errado. | A |
| 14: HMP: HAS, DSLP, Insônia | re2 · Tratamento não efetivo sem causa definida | Hipertensão | MRPA da tarde 142/91 mmHg. | A |
| 15: HMP: DM1, HAS | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | Insulina regular | Deve ser aplicada 30 minutos antes das refeições, aplica logo depois. | E |
| 15: HMP: DM1, HAS | sp9 · Medicamento inapropriado ou contraindicado | Empagliflozina | Inibidor de SGLT2 em diabetes tipo 1 aumenta o risco de cetoacidose. | E |
| 15: HMP: DM1, HAS | sp10 · Medicamento ineficaz para o caso | Glibenclamida | Sulfonilureia é ineficaz no diabetes tipo 1 (não há produção de insulina). | E |
| 15: HMP: DM1, HAS | ad11 · Adição de doses | Enalapril | Prescrito 1-0-0, toma 2 comprimidos. | E |
| 15: HMP: DM1, HAS | re2 · Tratamento não efetivo sem causa definida | Hipertensão | PA 160/109 mmHg. | E |
| 15: HMP: DM1, HAS | sp3 · Necessidade de tratamento preventivo | Estatina | LDL 148 mg/dL em pessoa com diabetes, sem estatina. | E |
| 16: HMP: HAS, DSLP, Osteoporose | cm3 · Duplicidade terapêutica entre prescrições | Captopril e enalapril | Dois IECA em prescrições diferentes. | E |
| 16: HMP: HAS, DSLP, Osteoporose | cm3 · Duplicidade terapêutica entre prescrições | Sinvastatina e atorvastatina | Duas estatinas em prescrições diferentes. | E |
| 16: HMP: HAS, DSLP, Osteoporose | cm3 · Duplicidade terapêutica entre prescrições | Hidroclorotiazida | O mesmo diurético nas duas prescrições: risco de tomar em dobro. | E |
| 16: HMP: HAS, DSLP, Osteoporose | re2 · Tratamento não efetivo sem causa definida | Hipertensão | PA 160/109 mmHg. | A |
| 16: HMP: HAS, DSLP, Osteoporose | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | Alendronato | Orientar o modo de uso: em jejum, com água, sem deitar por 30 minutos. | A |
| 17: HMP: DM, ICC | ad11 · Adição de doses | Bisoprolol | Prescrito 1-0-0, toma 1-0-1. | E |
| 17: HMP: DM, ICC | sp9 · Medicamento inapropriado ou contraindicado | Pioglitazona | Contraindicada na insuficiência cardíaca: causa retenção de líquido. | E |
| 17: HMP: DM, ICC | re3 · Reação adversa dose-dependente (tipo A) | Pioglitazona | Dispneia, edema e palpitação: descompensação da insuficiência cardíaca. | E |
| 17: HMP: DM, ICC | sp6 · Forma farmacêutica, apresentação ou via incorreta (prescrição) | Hidroclorotiazida | Não existe a apresentação de 15 mg (há 12,5 e 25 mg). | A |
| 17: HMP: DM, ICC | mo2 · Necessidade de monitoramento não laboratorial | Insuficiência cardíaca | Monitorar peso diário e sinais de congestão. | A |
| 18: HMP: DM | ad6 · Descontinuação indevida | Acarbose | Parou a acarbose por meteorismo. | E |
| 18: HMP: DM | re3 · Reação adversa dose-dependente (tipo A) | Acarbose | Meteorismo é efeito dose-dependente da acarbose. | E |
| 18: HMP: DM | re1 · Tratamento não efetivo por problema no processo de uso | Diabetes | HbA1c 8,4% com abandono da acarbose. | E |
| 18: HMP: DM | mo2 · Necessidade de monitoramento não laboratorial | Pressão arterial | PA 143/82 mmHg sem diagnóstico de hipertensão: confirmar. | A |
| 19: HMP: DSLP, DM, HAS | ad11 · Adição de doses | Metformina | Prescrita 1-0-0, toma 1-1-0. | E |
| 19: HMP: DSLP, DM, HAS | ad2 · Dificuldade na técnica de administração | Insulina NPH | Lipodistrofia no abdome: falta rodízio dos locais de aplicação. | E |
| 19: HMP: DSLP, DM, HAS | sp13 · Interação medicamento-medicamento | Propranolol + insulina | Betabloqueador não seletivo mascara sinais de hipoglicemia. | E |
| 19: HMP: DSLP, DM, HAS | sp4 · Medicamento prescrito em subdose | Sinvastatina | Sinvastatina 10 mg é estatina de baixa intensidade para quem tem diabetes e dislipidemia. | A |
| 19: HMP: DSLP, DM, HAS | sp11 · Medicamento sem indicação clínica | Ômega 3 | Sem benefício comprovado nessa indicação. | A |
| 19: HMP: DSLP, DM, HAS | sp16 · Alternativa terapêutica mais segura | Clonidina | Não é anti-hipertensivo de primeira linha e tem risco de rebote. | A |
| 19: HMP: DSLP, DM, HAS | re1 · Tratamento não efetivo por problema no processo de uso | Diabetes | HbA1c 7,7%. | A |
| 20: HMP: DM2 | re2 · Tratamento não efetivo sem causa definida | Diabetes | HbA1c 8,1% com três antidiabéticos tomados corretamente. | E |
| 20: HMP: DM2 | sp16 · Alternativa terapêutica mais segura | Glibenclamida | Sulfonilureia de longa ação, com risco de hipoglicemia. | A |
| 20: HMP: DM2 | sp4 · Medicamento prescrito em subdose | Metformina | A metformina pode chegar a 2.000 mg/dia ou mais. | A |
| 21: HMP: DM2 | re2 · Tratamento não efetivo sem causa definida | Diabetes | Glicemia casual de 354 mg/dL. | E |
| 21: HMP: DM2 | sp2 · Necessidade de medicamento adicional | Diabetes | Glicemia muito elevada: pode precisar de insulina. | A |
| 21: HMP: DM2 | mo3 · Necessidade de automonitoramento | Glicemia | Automonitoramento da glicemia capilar. | A |
| 21: HMP: DM2 | mo1 · Necessidade de exame laboratorial | HbA1c | Pedir hemoglobina glicada. | A |
| 22: HMP: HAS | re2 · Tratamento não efetivo sem causa definida | Hipertensão | PA 167/124 mmHg com tontura: elevação importante da PA. Repetir a medida e encaminhar para avaliação médica no mesmo dia, para afastar lesão aguda de órgão-alvo. | E |
| 22: HMP: HAS | sp2 · Necessidade de medicamento adicional | Hipertensão | Precisa de outro anti-hipertensivo. | E |
| 23: HMP: HAS | ad10 · Omissão de doses | Alfametildopa | Prescrita 1-1-1, tomada 1-0-1. | E |
| 23: HMP: HAS | re1 · Tratamento não efetivo por problema no processo de uso | Hipertensão | PA 155/109 mmHg com omissão de doses. | E |
| 23: HMP: HAS | mo1 · Necessidade de exame laboratorial | Glicemia | Glicemia casual de 197 mg/dL sem diagnóstico de diabetes: investigar. | E |
| 23: HMP: HAS | sp16 · Alternativa terapêutica mais segura | Alfametildopa | Fora da gestação, não é anti-hipertensivo de primeira linha. | A |
| 26: HMP: DPOC, HAS | ad13 · Automedicação indevida | Prednisona | Corticoide oral por conta própria nas crises: precisa de avaliação médica e de plano de ação por escrito. | E |
| 28: HMP: Gota, HAS, obesidade | ad10 · Omissão de doses | Alopurinol | Alopurinol só nas crises: é tratamento contínuo; iniciar ou interromper na crise piora o quadro. | E |
| 29: HMP: Epilepsia generalizada | ad10 · Omissão de doses | Ácido valproico | Omite a dose da noite: na epilepsia, a falha de doses é a principal causa de crise. Organizar horários e lembretes. | E |
| 30: HMP: Depressão, insônia, HAS | sp8 · Duração do tratamento incorreta (prescrição) | Diazepam | Benzodiazepínico há 8 anos para insônia: uso prolongado causa dependência e tolerância; planejar desmame gradual e terapia cognitivo-comportamental para insônia. | E |
| 31: HMP: Osteoartrite de joelhos, HAS, doença do refluxo gastroe | sp12 · Duplicidade terapêutica na mesma prescrição | Paracetamol e diclofenaco | Dois analgésicos de uso diário: com dor de 6/10, revisar o plano de analgesia (paracetamol regular, AINE tópico, exercício). | A |
| 32: HMP: Asma | re2 · Tratamento não efetivo sem causa definida | Asma | Asma não controlada (ACT 14, sintomas noturnos e uso frequente de broncodilatador de alívio). | E |
| 34: HMP: Insuficiência cardíaca com fração de ejeção reduzida, H | mo2 · Necessidade de monitoramento não laboratorial | Insuficiência cardíaca | Ganho de 2 kg em 3 dias e edema: sinal de congestão. Encaminhar para ajuste do diurético. | E |
| 35: HMP: Doença de Alzheimer, HAS, incontinência urinária | sp11 · Medicamento sem indicação clínica | Oxibutinina | Cascata de prescrição: a incontinência apareceu depois da donepezila e foi tratada com um anticolinérgico. | E |
| 36: HMP: Hiperplasia prostática benigna, HAS | cm3 · Duplicidade terapêutica entre prescrições | Doxazosina e tansulosina | Duas prescrições (clínico e urologista) com alfabloqueadores: conciliar. | E |

## Experiência com a medicação

| Trecho | PF | Alvo | Justificativa | Peso |
|---|---|---|---|---|
| 0: Tem dificuldade para abrir as embalagens, acha um incômodo e | ad2 · Dificuldade na técnica de administração | Manuseio | Dificuldade para abrir as embalagens. | E |
| 1: Tem dificuldade para tomar os comprimidos, pois não consegue | ad2 · Dificuldade na técnica de administração | Deglutição | Dificuldade para engolir comprimidos. | E |
| 1: Tem dificuldade para tomar os comprimidos, pois não consegue | ad3 · Forma farmacêutica, apresentação ou via incorreta (uso) | Forma farmacêutica | Triturar comprimidos sem orientação pode alterar o efeito. | A |
| 2: Relata uma tristeza profunda, acredita que os medicamentos n | ad14 · Outros problemas de administração e adesão | Adesão | Pensa em parar os medicamentos por desesperança. | E |
| 2: Relata uma tristeza profunda, acredita que os medicamentos n | sp1 · Condição clínica sem tratamento | Saúde mental | Tristeza profunda: avaliar sintomas depressivos. | A |
| 3: Acha que os medicamentos estão fazendo ficar pior e não melh | ad10 · Omissão de doses | Adesão | Às vezes não toma os medicamentos de propósito. | E |
| 4: Foi na igreja e o ministrante disse que algumas pessoas seri | ad14 · Outros problemas de administração e adesão | Adesão | Pretende abandonar os medicamentos por motivo religioso. | E |
| 5: Diz que tem um medicamento que está lhe causando mal, pois d | re8 · Reação adversa não especificada | Medicamento não identificado | Diz que um medicamento faz mal: investigar possível reação adversa. | E |
| 6: Tem medo de se tornar dependente dos medicamentos, por isso  | ad14 · Outros problemas de administração e adesão | Crença | Medo de dependência ameaça a adesão. | A |
| 7: Acha que nunca mais vai se curar e apresenta muito desânimo  | ad14 · Outros problemas de administração e adesão | Crença | Desânimo com o tratamento. | A |
| 9: Abriu as bulas dos medicamentos na sua frente e ficou pergun | ad14 · Outros problemas de administração e adesão | Crença | Medo dos eventos adversos lidos na bula. | A |
| 10: Tem esperança que ele irá se curar em breve e que poderá par | ad14 · Outros problemas de administração e adesão | Crença | Expectativa de parar os medicamentos em breve. | A |
| 11: Não quer tomar os medicamentos, pois diz que sente dor de es | re3 · Reação adversa dose-dependente (tipo A) | Medicamento não identificado | Dor de estômago e diarreia: possível reação adversa. | E |
| 11: Não quer tomar os medicamentos, pois diz que sente dor de es | ad14 · Outros problemas de administração e adesão | Adesão | Não quer tomar os medicamentos. | E |
| 12: Diz que está tomando poucos medicamentos e que deveria estar | ad14 · Outros problemas de administração e adesão | Crença | Acha que deveria tomar mais medicamentos. | A |
| 13: Diz que os medicamentos são um mistério, que está confuso e  | ad14 · Outros problemas de administração e adesão | Conhecimento | Confusão e dificuldade com os medicamentos. | E |
| 14: Ultimamente, não consegue se lembrar de jeito nenhum dos med | ad10 · Omissão de doses | Adesão | Esquece de tomar os medicamentos. | E |
| 15: Não entende a letra do médico nas prescrições. | sp18 · Outros problemas de seleção e prescrição | Prescrição | Prescrição ilegível. | E |
| 16: Se sente numa grande confusão, pois tem muitas prescrições a | cm8 · Outras discrepâncias | Prescrições | Muitas prescrições antigas, sem saber qual vale. | E |
| 17: Recentemente trocou a marca dos medicamentos e acha que não  | ad14 · Outros problemas de administração e adesão | Crença | Desconfiança após troca de marca. | A |
| 21: Acredita que os medicamentos genéricos não são tão bons assi | ad14 · Outros problemas de administração e adesão | Crença | Desconfiança dos genéricos. | A |
| 22: Tem certeza que os médicos estão passando mais medicamentos  | ad14 · Outros problemas de administração e adesão | Crença | Acha que recebe medicamentos demais. | A |
| 23: Diz que você e o médico confiam demais nos medicamentos e qu | ad14 · Outros problemas de administração e adesão | Crença | Descrença nos medicamentos. | A |
| 24: Acredita que os medicamentos estão dificultando a vida pesso | ad10 · Omissão de doses | Adesão | Evita tomar os medicamentos em público. | A |
| 25: Acha que os produtos naturais são mais seguros que os medica | ad13 · Automedicação indevida | Plantas medicinais | Pensa em se tratar com plantas medicinais por conta própria. | A |
| 26: Acredita que deve parar o seu tratamento de vez em quando pa | ad10 · Omissão de doses | Adesão | Interrompe o tratamento de vez em quando de propósito. | E |
| 29: Diz que está cansado dos efeitos adversos do medicamento, qu | re8 · Reação adversa não especificada | Medicamento não identificado | Sofre com efeitos adversos todos os dias. | E |
| 30: Relata que os medicamentos são complexos e que causam confus | ad14 · Outros problemas de administração e adesão | Conhecimento | Acha os medicamentos complexos e confusos. | A |
| 31: Não sabe o porquê tem que tomar os medicamentos, nem para qu | ad14 · Outros problemas de administração e adesão | Conhecimento | Não sabe para que serve cada medicamento. | E |
| 32: Não concorda com a prescrição do médico, pois acha que seu p | ad14 · Outros problemas de administração e adesão | Crença | Discorda da prescrição. | A |
| 35: Diz que leva os comprimidos sempre na necessaire. | ql3 · Armazenamento incorreto | Armazenamento | Leva os comprimidos na necessaire, fora das condições de conservação. | A |
| 36: Diz que fica mais fácil diferenciar os medicamentos por cor, | ad1 · Toma um medicamento incorreto | Identificação | Diferencia os medicamentos pela aparência: risco de troca quando muda a marca. | A |
| 37: Diz que ama tomar os medicamentos, que para qualquer coisa q | ad13 · Automedicação indevida | Automedicação | Compra e toma o que o balconista sugere. | E |
| 38: Acha que todos os medicamentos são tóxicos. | ad14 · Outros problemas de administração e adesão | Crença | Acha que todos os medicamentos são tóxicos. | A |
| 40: Quer saber se quando bebe álcool, deve parar de tomar os med | ad14 · Outros problemas de administração e adesão | Adesão | Pensa em suspender os medicamentos quando bebe. | E |
| 46: Quer saber se pode tomar os medicamentos com leite, pois a v | sp14 · Interação medicamento-alimento (inclui bebida alcoólica) | Leite | Quer tomar os medicamentos com leite: avaliar interação com alimento. | A |
| 47: Quer saber como conseguir mais desses medicamentos, pois que | ad13 · Automedicação indevida | Estoque em casa | Quer montar uma farmacinha caseira. | A |
| 48: Diz que parou de tomar os medicamentos por 1 semana para ver | ad6 · Descontinuação indevida | Adesão | Parou os medicamentos por uma semana. | E |
| 49: Quer trocar os medicamentos por terapias alternativas, citan | ad14 · Outros problemas de administração e adesão | Adesão | Quer trocar os medicamentos por terapias alternativas. | E |
| 50: Acha o gosto dos medicamentos ruim e quer saber se pode amas | ad3 · Forma farmacêutica, apresentação ou via incorreta (uso) | Forma farmacêutica | Quer amassar os comprimidos e misturar com alimentos. | A |
| 51: Tem dificuldade de tomar medicamento em gotas e pede, por fa | ad14 · Outros problemas de administração e adesão | Forma farmacêutica | Dificuldade com gotas. | A |
| 52: Tem dificuldade de tomar comprimidos e pede que substitua tu | ad2 · Dificuldade na técnica de administração | Deglutição | Dificuldade para tomar comprimidos. | A |
| 53: Diz que em alguns dias, toma todos os medicamentos pela manh | ad4 · Frequência ou horário de administração incorreto, sem alterar a dose diária | Horários | Toma todos os medicamentos juntos pela manhã para não esquecer. | E |
| 54: Não sabe para que serve os medicamentos que toma. | ad14 · Outros problemas de administração e adesão | Conhecimento | Não sabe para que servem os medicamentos. | E |
| 55: Não sabe falar para que toma cada um dos medicamentos. | ad14 · Outros problemas de administração e adesão | Conhecimento | Não sabe dizer para que toma cada medicamento. | E |
| 56: Confunde o porquê toma cada um dos medicamentos. | ad14 · Outros problemas de administração e adesão | Conhecimento | Confunde a finalidade dos medicamentos. | E |

## Outras informações

| Trecho | PF | Alvo | Justificativa | Peso |
|---|---|---|---|---|
| 0: História Familiar: pai - câncer de próstata; mãe - diabetes; | sp3 · Necessidade de tratamento preventivo | Prevenção cardiovascular | Irmão com infarto aos 50 anos: avaliar risco cardiovascular. | A |
| 1: Armazena os medicamentos no banheiro. Gosta de utilizar o ch | ql3 · Armazenamento incorreto | Armazenamento | Medicamentos no banheiro (umidade e calor). | E |
| 1: Armazena os medicamentos no banheiro. Gosta de utilizar o ch | ad13 · Automedicação indevida | Chá | Usa um chá "bom para tudo" sem saber qual planta é. | A |
| 7: Gosta de usar homeopatia para tratar algumas coisas. | ad13 · Automedicação indevida | Homeopatia | Usa homeopatia por conta própria. | A |
| 16: Armazena os medicamentos na cozinha, em um lugar que pega so | ql3 · Armazenamento incorreto | Armazenamento | Medicamentos na cozinha, sob sol. | E |
| 20: Está com o cartão de vacinas desatualizado. | sp3 · Necessidade de tratamento preventivo | Vacinação | Cartão de vacinas desatualizado. | E |
| 24: Relata que "um dos rins não está funcionando direito" (SIC). | mo1 · Necessidade de exame laboratorial | Função renal | Relata problema renal: pedir creatinina e calcular a taxa de filtração glomerular para ajustar doses. | E |
| 35: História médica pregressa complementar: recebeu sangue em um | mo1 · Necessidade de exame laboratorial | Rastreamento | Transfusão há 15 anos: considerar rastreamento de hepatites B e C e de HIV. | A |
| 52: Armazena os medicamentos na estante da sala, ao lado da tele | ql3 · Armazenamento incorreto | Armazenamento | Medicamentos na estante, sob sol. | E |
| 53: Armazena os medicamentos no banheiro, debaixo da pia. | ql3 · Armazenamento incorreto | Armazenamento | Medicamentos no banheiro, debaixo da pia. | E |
| 54: Armazena os medicamentos em uma das divisórias da cesta de f | ql3 · Armazenamento incorreto | Armazenamento | Medicamentos na cesta de frutas. | A |
| 55: Armazena os medicamentos na cozinha, ao lado do forno. | ql3 · Armazenamento incorreto | Armazenamento | Medicamentos ao lado do forno (calor). | E |
| 57: Armazena os medicamentos dentro da geladeira, pois diz que a | ql3 · Armazenamento incorreto | Armazenamento | Medicamentos na geladeira sem indicação. | E |
| 58: Para facilitar, já tira todos os comprimidos das embalagens  | ql3 · Armazenamento incorreto | Armazenamento | Comprimidos fora da embalagem, em frasco sobre a mesa. | E |
| 58: Para facilitar, já tira todos os comprimidos das embalagens  | ad1 · Toma um medicamento incorreto | Identificação | Sem embalagem, há risco de trocar os medicamentos. | A |
| 67: Toma omeprazol por conta própria há 3 anos, sem receita, "pa | ad13 · Automedicação indevida | Omeprazol | Automedicação prolongada com omeprazol. | A |
| 68: Usa diclofenaco por conta própria quase todos os dias para d | ad13 · Automedicação indevida | Diclofenaco | Automedicação contínua com anti-inflamatório. | E |
| 74: Esquece de tomar os medicamentos com frequência, principalme | ad10 · Omissão de doses | Adesão | Esquece doses com frequência: organizar horários, usar lembretes e simplificar o esquema. | E |
| 77: Toma um suplemento de potássio indicado por um amigo. | ad13 · Automedicação indevida | Potássio | Suplemento de potássio sem indicação. | E |

## Queixas

| Trecho | Conduta | Motivo | Cuidado |
|---|---|---|---|
| 0: Não consegue dormir, diz que "fica fritando na cama" (SIC).  | manejo na farmácia | Insônia sem sinais de alarme: higiene do sono (tirar a TV do quarto, horários regulares) e revisão de medicamentos que tiram o sono. | Se persistir por mais de 3 meses apesar das medidas, encaminhar. |
| 1: Reclama que está com uma mancha na pele que incomoda bastant | manejo na farmácia | Tinea pedis: antifúngico tópico, secar bem entre os dedos e trocar meias e calçados. |  |
| 2: Diz que está com tosse seca há 3 dias. A tosse piora sempre  | manejo na farmácia | Tosse seca alérgica, sem febre: afastar alérgenos do quarto; anti-histamínico se necessário. | Investigar se a tosse começou depois de um IECA. |
| 3: Está com tosse produtiva há 10 dias, diz que o muco é esverd | encaminhar | Tosse produtiva há 10 dias, escarro purulento, febre e piora: suspeita de infecção bacteriana. |  |
| 4: Relata o aparecimento de acne no rosto. Diz que não sabe o m | manejo na farmácia | Acne leve: higiene, sabonete adequado e peróxido de benzoíla tópico. | Encaminhar se houver nódulos, cicatrizes ou falha do tratamento. |
| 5: Relata o aparecimento de 3 aftas depois de consumir um suco  | manejo na farmácia | Aftas: anestésico ou protetor tópico, evitar alimentos ácidos. | Encaminhar se durarem mais de 2 semanas. |
| 6: Conta que ontem foi a uma festa de aniversário e que aprovei | manejo na farmácia | Azia após excesso alimentar: antiácido e orientação alimentar. | Encaminhar se houver sinais de alarme (perda de peso, disfagia, vômitos). |
| 7: Reclama que tem caspa e que não sabe mais o que fazer para d | manejo na farmácia | Caspa: xampu com cetoconazol ou piritionato de zinco. |  |
| 8: Paciente relata que comeu muita pipoca na noite anterior. Ho | manejo na farmácia | Cólica após excesso de fibra com pouca água: hidratação e antiespasmódico. |  |
| 9: Paciente relata congestão nasal, há 3 dias, que começou após | manejo na farmácia | Congestão nasal após resfriado: lavagem com soro fisiológico; descongestionante tópico por no máximo 3 dias. | Evitar descongestionante oral em quem tem hipertensão. |
| 10: Paciente diz estar com "o nariz entupido" (SIC) há 5 dias. E | encaminhar | Obstrução há 5 dias com dor intensa ao redor dos olhos, inédita: suspeita de sinusite bacteriana. |  |
| 11: Paciente relata que está com constipação há 3 dias. Diz que  | manejo na farmácia | Constipação recente: água, fibras, atividade física; laxante formador de bolo se preciso. |  |
| 12: Paciente relata "prisão de ventre" (SIC) já há 5 dias, norma | encaminhar | Constipação com dor intensa, sem resposta a fibras e lactulose. |  |
| 13: Paciente mostra um corte superficial na mão. Se machucou ao  | manejo na farmácia | Corte superficial: limpar com água e sabão, antisséptico e curativo. | Conferir a vacina antitetânica. |
| 14: Paciente apresenta dermatite atópica, gostaria de saber o qu | manejo na farmácia | Dermatite atópica leve: hidratação da pele com emolientes e banhos mornos e curtos. | Encaminhar se houver infecção ou falha das medidas. |
| 15: Paciente diz que trocou o desodorante recentemente, porém as | manejo na farmácia | Dermatite de contato pelo desodorante: suspender o produto, compressas frias e hidrocortisona tópica. |  |
| 16: Paciente apresenta branda dermatite seborreica. Gostaria de  | manejo na farmácia | Dermatite seborreica leve: xampu ou creme com cetoconazol. |  |
| 17: Paciente relata que há 3 dias tem tido diarreia por conta de | encaminhar com urgência | Diarreia com desidratação grave (olhos fundos, sem urinar, pele seca): atendimento imediato. | Suspender temporariamente metformina, diuréticos, IECA, BRA e inibidores de SGLT2 durante a desidratação, conforme orientação médica. |
| 18: Paciente apresenta diarreia, começou ontem à noite. Ainda es | manejo na farmácia | Diarreia aguda sem desidratação: soro de reidratação oral e dieta leve. | Encaminhar se houver sangue nas fezes, febre alta ou sinais de desidratação. |
| 19: Paciente levantou hoje com ardência ao urinar. Não apresenta | encaminhar | Ardência ao urinar: suspeita de infecção urinária, que exige avaliação e, em geral, antibiótico. | Homens, gestantes e pessoas com diabetes exigem avaliação médica. |
| 20: Diz estar sentindo uma dor no ombro, que aparece quando faz  | manejo na farmácia | Dor no ombro por esforço repetitivo: repouso relativo, compressa e analgésico. |  |
| 21: Paciente refere dor de cabeça, diz que já teve igual após co | manejo na farmácia | Cefaleia com fotofobia e fonofobia desencadeada por alimento, já conhecida: analgésico simples e evitar o gatilho. | Encaminhar se a frequência aumentar. |
| 22: Diz estar com uma dor de cabeça "muito forte, como nunca tev | encaminhar com urgência | Cefaleia súbita, "a pior da vida": sinal de alarme para hemorragia cerebral. |  |
| 23: Paciente conta que está com muita dor de dente e pede um med | encaminhar | Dor de dente: encaminhar ao cirurgião-dentista; analgésico só como alívio temporário. |  |
| 24: Diz estar com dor de garganta há 2 dias. Está atrapalhando a | manejo na farmácia | Dor de garganta sem placas, há 2 dias: pastilhas, gargarejo e analgésico. | Encaminhar se houver febre alta, placas ou piora. |
| 25: Relata que há 4 dias está sentindo uma dor na região lombar. | manejo na farmácia | Lombalgia mecânica sem sinais de alarme: calor local, alongamento e analgésico. |  |
| 26: Paciente relata dor muscular por todo o corpo, de início há  | encaminhar | Febre, dor no corpo e manchas há 5 dias: suspeita de arbovirose (dengue). | Não usar AAS nem anti-inflamatórios. |
| 27: Paciente está com dor nos músculos do braço direito, disse q | manejo na farmácia | Dor muscular por mau jeito: calor local e analgésico. |  |
| 28: Paciente relata que o almoço estava muito gorduroso e que ag | manejo na farmácia | Náusea após refeição gordurosa: refeições leves e fracionadas. |  |
| 29: Paciente relata prurido intenso com presença de pápulas. As  | manejo na farmácia | Escabiose: permetrina loção, tratar contactantes e lavar roupas de cama. |  |
| 30: Paciente relata que está com febre desde a manhã do dia de h | manejo na farmácia | Febre baixa (37,8 °C) com quadro gripal leve: antitérmico, hidratação e observação. | Encaminhar se a febre passar de 3 dias ou surgirem sinais de alarme. |
| 31: Paciente relata que teve vários episódios de febre nos últim | encaminhar | Febre alta intermitente com calafrios e prostração: precisa de avaliação médica. |  |
| 32: Paciente diz que está "sentindo a barriga inchada, com muito | manejo na farmácia | Gases: simeticona e orientação alimentar. |  |
| 33: Paciente relata estar com "muita fraqueza, sem forças para n | encaminhar | Fraqueza com perda de peso e falta de apetite: investigar a causa. |  |
| 34: Paciente estava brincando com um cachorro doméstico que acab | manejo na farmácia | Hematoma pequeno: compressa fria nas primeiras 24 horas; heparinoide tópico. | Atenção em quem usa anticoagulante ou antiagregante. |
| 35: Paciente relata que sofre muito de insônia. Diz que só conse | manejo na farmácia | Insônia: higiene do sono e revisão dos medicamentos que podem causar insônia. |  |
| 36: Reclama que a barriga fica fazendo "barulhos estranhos duran | manejo na farmácia | Meteorismo: simeticona e orientação alimentar. |  |
| 37: Paciente diz que está com uma micose na unha que incomoda. A | manejo na farmácia | Onicomicose leve (1/4 de uma unha): esmalte antifúngico. |  |
| 38: Paciente reclama que "pegou pano branco" (SIC) e que não sab | manejo na farmácia | Pitiríase versicolor: antifúngico tópico (xampu ou loção) no corpo. |  |
| 39: Relata que foi picado por mosquitos na noite anterior e que  | manejo na farmácia | Picadas de mosquito com reação local: compressa fria e anti-histamínico. |  |
| 40: Paciente diz que "está com a cabeça coçando muito e constant | manejo na farmácia | Pediculose: permetrina e pente fino; tratar contactantes. |  |
| 41: Paciente reclama que está com queda capilar há mais ou menos | encaminhar | Queda de cabelo há 3 meses sem causa local: investigar causas (tireoide, anemia, estresse). |  |
| 42: Paciente apresenta uma leve queimadura na mão, provocada por | manejo na farmácia | Queimadura leve e pequena: água corrente fria e cobertura limpa. |  |
| 43: Paciente relatou que foi picado por uma aranha em sua casa e | encaminhar com urgência | Picada de aranha: identificar a espécie e procurar atendimento (pode exigir soro). |  |
| 44: Paciente relata tosse seca, coriza, congestão nasal, gargant | manejo na farmácia | Resfriado: hidratação, soro nasal, analgésico e antitérmico se necessário. | Evitar descongestionante oral em quem tem hipertensão. |
| 45: Paciente apresenta dores nas articulações, tosse, febre alta | manejo na farmácia | Síndrome gripal: repouso, hidratação, antitérmico. | Encaminhar quem tem fator de risco (60 anos ou mais, gestação, doença crônica) para avaliar antiviral. |
| 46: Paciente apresenta muitos espirros, congestão nasal, coriza, | manejo na farmácia | Rinite alérgica: afastar o alérgeno (tapete), lavagem nasal e anti-histamínico. |  |
| 47: Paciente diz que tem rosácea há 10 anos. Porém, começou a fa | encaminhar | Rosácea: retomar o tratamento com o dermatologista. |  |
| 48: Paciente está com queixa de "secura nos olhos" (SIC). Gostar | manejo na farmácia | Olho seco: lágrima artificial sem conservantes. | Revisar medicamentos que secam os olhos (anticolinérgicos). |
| 49: Paciente diz que está com "sintomas de hemorroidas" (SIC): d | manejo na farmácia | Hemorroidas: fibras, água, banho de assento e pomada. | Sangramento retal em quem tem 50 anos ou mais exige avaliação médica. |
| 50: Paciente relata ardor e sensação de peso nas pernas, mais ac | manejo na farmácia | Insuficiência venosa leve: elevar as pernas, meias de compressão. | Revisar medicamentos que causam edema (anlodipino, pioglitazona). |
| 51: Após uma queixa de prurido no tronco, encontrou-se sinais de | manejo na farmácia | Tinea corporis: antifúngico tópico. |  |
| 52: Paciente relata que acordou com torcicolo no pescoço. Diz qu | manejo na farmácia | Torcicolo: calor local e analgésico. |  |
| 53: Paciente relata a presença de uma micose na unha do hálux do | encaminhar | Onicomicose extensa (unha inteira): exige tratamento sistêmico. |  |
