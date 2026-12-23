# Histórico de versões

## [4.1.1] · 2026-12-22
- Link para o portfólio de programas no rodapé de todas as páginas.

## [4.1.0] · 2026-12-21
- A conduta considera a pressão além da queixa: vale a mais grave das duas, e o manejo da queixa continua no texto. Pressão sistólica de 180 mmHg ou mais, ou diastólica de 110 ou mais: com sinal de alarme, encaminhar com urgência; com tontura, cefaleia ou fraqueza, avaliação médica no mesmo dia; sem sintomas, consulta em 1 a 7 dias. Na gestação, 160/110 mmHg ou mais é urgência.
- "Urgência hipertensiva" trocada por "elevação importante da PA", termo da Diretriz Brasileira de Hipertensão Arterial 2025.

## [4.0.1] · 2026-12-21
- Correção: situações com obesidade saíam com pacientes de IMC abaixo de 30 kg/m². O sorteio e o botão Trocar agora só combinam obesidade com IMC conhecido de 30 ou mais, e o botão Trocar passou a respeitar também as restrições de sexo, idade e gestação.
- Correção: com filtros apertados, o sorteio podia devolver um caso incompatível depois de 60 tentativas; agora escolhe a situação e só então um perfil que combine com ela.
- Total de combinações recalculado e igual em todos os textos: 1.981.364.004 (só contam as combinações aceitas pelo sorteio).
- Dados estruturados com a mesma identidade do autor usada em wallacebottacin.com.br e labcoral.org.
- Botões e links com pelo menos 24 px de altura no celular.

## [4.0.0] · 2026-12-21
- Personagens cartunizados, com aparência derivada do perfil, expressões, gestos, olhar que acompanha o ponteiro e sinais discretos da queixa. Consultório com o céu e o relógio da hora real.
- Personagem do estudante, personalizável, com crachá e acessórios que mudam com o nível.
- Instrumentos animados na etapa de parâmetros (esfigmomanômetro, glicosímetro, balança, tubos e outros) e régua da meta depois da correção.
- Sacola de medicamentos, com o prescrito e o tomado lado a lado.
- "Um mês depois": o paciente volta e mostra o que foi resolvido e o que ficou pendente.
- Jornada em seis níveis, três missões por dia, desafio da semana igual para todos, mapa de cinco competências, passaporte clínico com 28 condições e 27 medalhas em bronze, prata e ouro.
- Plantão com fila de pacientes no balcão e duas ajudas (eliminar duas alternativas e perguntar à preceptora).
- Modo turma para datashow: até 6 equipes, placar, sorteio, cronômetro, um item por vez, revelar resposta, pódio e QR do caso.
- Correção: sem internet, a página inicial podia abrir no lugar errado depois da visita a uma página de leitura.
- O código QR usa a biblioteca qrcode-generator, de Kazuhiko Arase (licença MIT).

## [3.3.0] · 2026-12-21
- Motor de regras: sal light com medicamentos que retêm potássio ou na doença renal crônica; ácido fólico para quem planeja engravidar; o mesmo medicamento não aparece mais como contraindicado e com dose a ajustar; prevenção de osteoporose só com corticoide de uso contínuo; doses abaixo de 1 mg sem arredondamento; fontes corrigidas em contracepção e DPOC.
- Novas páginas: problemas da farmacoterapia, com exemplo e intervenção para os 68 tipos, e sete casos clínicos resolvidos, com gabarito comentado e fontes.
- Celular: menu inteiro visível, etapas da consulta sem sobreposição e botão "Chamar paciente" na primeira tela.
- Resumo do produto na página inicial, contraste e leitores de tela.

## [3.2.2] · 2026-12-21
- Estatísticas de uso agregadas e anônimas com o GoatCounter (sem cookies, sem identificar pessoas), para medir o alcance do projeto. Política de privacidade atualizada com o que é contado e a base legal.

## [3.2.1] · 2026-12-21
- Sem rolagem dentro dos blocos na consulta: conversa, prontuário e etapa crescem com a página. No computador, a cena do paciente acompanha a rolagem.
- "Para professores" passa a se chamar "Gerador de casos", aberto a professores e estudantes.
- Impressão e PDF com a identidade do Gerador: cabeçalho com o logotipo, Lab Coral, Departamento de Ciências Farmacêuticas e UFPE, código e data do caso, e rodapé com aviso de caso fictício, link para abrir o caso, versão, registro no INPI, DOI e autoria.

## [3.2.0] · 2026-12-21
- Motor de regras: cada bloco do caso publica fatos e cada medicamento traz contratos que só disparam quando outro bloco fornece o fato que os ativa (função renal, idade, sexo, idade fértil, gestação, peso, álcool, tabagismo, fragilidade, quedas, alergias, sintomas da queixa, exames trazidos pelo paciente, fitoterápicos e automedicação).
- Formulário com 104 medicamentos e 378 regras, 56 interações entre medicamentos ou classes e 39 regras por condição clínica, com a fonte de cada uma.
- Fatos derivados: TFG pela CKD-EPI 2021, depuração de creatinina por Cockcroft-Gault, risco cardiovascular pelos critérios da Diretriz de Dislipidemias 2025, CHA₂DS₂-VA, carga anticolinérgica, número de sedativos e de medicamentos que prolongam o QT.
- Metas atualizadas: PA abaixo de 130/80 mmHg para todos os hipertensos (Diretriz de Hipertensão 2025), HbA1c individualizada (SBD 2025), LDL pela categoria de risco (Dislipidemias 2025).
- Parâmetros novos na etapa 2: TFG estimada com estágio, potássio, sódio, albuminúria, TSH, litemia, ácido úrico, fração de ejeção, frequência cardíaca, controle da asma e hemoglobina.
- 18 situações clínicas novas da atenção primária (doença renal crônica, fibrilação atrial, DPOC, hipotireoidismo, gota, epilepsia, idoso com psicotrópicos, osteoartrite, asma só com broncodilatador, pós-infarto, IC com fração reduzida, demência com cascata de prescrição, hiperplasia prostática, tuberculose, lítio, AVC, anemia, contracepção com anticonvulsivante), 24 outras informações e 9 perfis; exames de função renal nas situações originais.
- O gabarito mostra o que disparou cada problema ("Disparado por: Perfil (idade e sexo) + Situação (creatinina)").
- O sorteio respeita compatibilidades (sexo, idade, gestação).
- Matriz de cruzamentos para validação clínica em `docs/matriz-de-cruzamentos.md` e 26 testes automáticos do motor.

## [3.1.2] · 2026-12-20
- A caixa "Próximo paciente" não extravasa mais; fecha ao chamar o paciente, ao clicar fora ou com Esc.
- Ao chegar no resultado, a consulta aparece como concluída: todas as etapas marcadas e o placar em verde.
- Avisos repetidos não se empilham mais.

## [3.1.1] · 2026-12-20
- Corrige o balão de fala do paciente, que se sobrepunha ao nome em falas longas, e deixa a tela de consulta rolar normalmente em janelas baixas.

## [3.1.0] · 2026-12-20
- Consultório imersivo: a consulta ocupa a tela inteira, com cena do consultório, chamada do paciente por senha, paciente que responde em balão de fala e muda de expressão, barra de confiança do paciente, placar animado, dica de semiologia em cada etapa e confete na consulta com 3 estrelas.
- Treino virou plantão: 10 casos, 3 vidas, cronômetro de 30 segundos (pode ser desligado; desligado no modo projeção), bônus de tempo, recorde e tela de resultado. No computador, caso e alternativas cabem numa só tela.
- Ícones próprios em SVG no lugar de símbolos de texto: conquistas (com cadeado nas bloqueadas), estrelas, avisos e feedback. Barra de progresso até o próximo nível e duas conquistas novas (Vínculo e Plantão perfeito).
- Sons novos (campainha da chamada, moeda dos pontos, contagem final do cronômetro), todos desligáveis.

## [3.0.0] · 2026-12-20
- Identidade visual de ficha clínica (papel, tinta, verde de farmácia e carimbo), sem emojis, e página inicial que apresenta o Gerador como ferramenta educacional para o ensino do cuidado farmacêutico em farmácia clínica.
- Consultório farmacêutico virtual: consulta guiada em cinco etapas (anamnese, parâmetros, queixa, problemas da farmacoterapia e plano de cuidado), prontuário, avatar do paciente e registro SOAP.
- Gabarito de problemas da farmacoterapia para cada trecho (186 anotações) e regras que cruzam os blocos; conduta esperada para as 54 queixas. Revisão docente em `docs/gabarito.md`.
- Treino dos problemas da farmacoterapia, pontos de experiência, níveis, estrelas, sequências e conquistas.
- Modo projeção para aula e link para a turma atender o mesmo paciente.
- Rodapé padronizado com registro no INPI, TRL e contato; política de privacidade e termos de uso; SEO revisado.
- Correção: a queixa de aftas era classificada como insônia.

## [2.0.0] · 2026-12-20
- Nova versão web estática, publicada no GitHub Pages, sem servidor, banco de dados ou cadastro.
- Conteúdo recuperado da planilha original: 199 perfis, 24 situações clínicas, 54 queixas, 57 experiências com a medicação e 59 outras informações (mais de 867 milhões de combinações).
- Filtros por sexo, faixa etária, condição crônica e tipo de queixa; botão "Trocar" em cada bloco; link para compartilhar o mesmo caso; impressão e cópia do caso.
- Correção de erros de digitação no conteúdo (por exemplo, "Arcabose" para "Acarbose" e a unidade da beclometasona, de mg para mcg por jato).
- Código sob GPL-3.0 com termo de atribuição e conteúdo sob CC BY 4.0, com `CITATION.cff` e metadados para o Zenodo.
- Versão original em Django preservada em `legado/django-2021/`, sem o banco de dados de teste e sem a chave secreta.

## [1.0.0] · 2022-01-10
- Versão original em Python/Django, registrada no INPI (BR512022003359-3).
