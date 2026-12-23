# Gerador de Pacientes

**Consultório farmacêutico virtual: pacientes fictícios para ensinar semiologia, propedêutica, problemas da farmacoterapia e plano de cuidado.**

[![Abrir o Gerador](https://img.shields.io/badge/abrir-Gerador%20de%20Pacientes-e05a43)](https://wallacebottacin.github.io/gerador-de-pacientes/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25461202.svg)](https://doi.org/10.5281/zenodo.25461202)
[![Código: GPL v3](https://img.shields.io/badge/c%C3%B3digo-GPL--3.0-blue)](LICENSE)
[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/conte%C3%BAdo-CC%20BY%204.0-lightgrey)](NOTICE.md)

Cada clique monta um paciente fictício juntando cinco blocos: **perfil do paciente**, **situação clínica** (doenças crônicas, farmacoterapia e exames), **queixa** (problemas de saúde autolimitados), **experiência com a medicação** e **outras informações** (história familiar, alergias, armazenamento). São 1.981.364.004 combinações possíveis (só contam as que o sorteio aceita: obesidade, por exemplo, exige IMC de 30 kg/m² ou mais).

**Use agora:** https://wallacebottacin.github.io/gerador-de-pacientes/

## Recursos

- **Atender (saber fazer):** consulta guiada em cinco etapas, como num consultório real.
  1. *Anamnese*: o estudante escolhe as perguntas e a ordem; abrir com a queixa principal vale bônus e perguntas indutoras custam pontos. As respostas vão para o prontuário.
  2. *Parâmetros*: cálculo do IMC e interpretação de pressão, glicemias, hemoglobina glicada, lipídios, RNI e escalas em relação à meta do paciente.
  3. *Queixa*: manejar na farmácia, encaminhar ou encaminhar com urgência, e os cuidados que o restante do caso exige (gestação, idade, anticoagulante, hipertensão, alergias).
  4. *Problemas da farmacoterapia*: a ficha completa, corrigida com um gabarito que mostra onde cada problema aparece no caso.
  5. *Plano de cuidado*: intervenção farmacêutica para cada problema essencial, com registro SOAP para copiar ou imprimir.
- **Treinar (mostrar que sabe):** questões rápidas sobre os problemas da farmacoterapia a partir de trechos reais do banco de casos.
- **Gamificação:** pontos de experiência, seis níveis, estrelas por consulta, sequências e conquistas, com som e vibração. O progresso fica só no aparelho.
- **Usar em aula:** modo projeção para datashow (letras maiores e botão "Revelar resposta" em cada etapa), link para a turma atender o mesmo paciente no celular e gerador livre de casos (para professores e estudantes) com filtros, botão Trocar, impressão em PDF e gabarito proposto para o professor.
- Funciona sem internet depois da primeira visita e não coleta dados.

### Como o gabarito acompanha um caso que muda

O gabarito tem duas camadas. Cada trecho traz os problemas que ele mesmo evidencia (por exemplo, "prescrito pela manhã, toma à noite"), definidos em `tools/gen_gabarito.py` e listados em [`docs/gabarito.md`](docs/gabarito.md). A segunda camada é um **motor de regras** em que cada bloco funciona como uma API: publica fatos (idade, sexo, peso, gestação, condições, exames, medicamentos estruturados, sintomas, alergias, quedas, contracepção, fitoterápicos) e cada medicamento carrega contratos que só disparam quando outro bloco fornece o fato que os ativa. Assim, a creatinina da situação clínica, somada à idade e ao sexo do perfil, gera a TFG (CKD-EPI 2021) que decide a dose de metformina; um exame trazido em "outras informações" faz o mesmo; e o ginkgo relatado pelo paciente cruza com a varfarina da prescrição. As metas são individuais e seguem as diretrizes vigentes (Hipertensão 2025, SBD 2025 e 2026, Dislipidemias 2025, KDIGO, Beers 2023, GINA e GOLD 2025). A base de conhecimento está em `tools/conhecimento.py` e a matriz completa, para validação clínica, em [`docs/matriz-de-cruzamentos.md`](docs/matriz-de-cruzamentos.md). A classificação dos problemas segue a ficha "Problemas da farmacoterapia", desenvolvida pela Profa. Dra. Thaís Teles de Souza (UFPB) e adaptada pelo Prof. Dr. Wallace Entringer Bottacin (UFPE).

Os pacientes são fictícios. O Gerador é um recurso educacional e não deve ser usado para decisões sobre pacientes reais. O gabarito é uma proposta didática e pode não esgotar as respostas corretas.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `dados/conteudo.csv` | **Trechos dos casos**, uma coluna por bloco (mesmo formato da planilha original) |
| `dados/variaveis.csv` | O que cada bloco deve conter |
| `tools/gen_dados.py` | Limpa os trechos, corrige erros conhecidos, marca os filtros e gera `assets/js/dados.js` |
| `tools/conhecimento.py` | Base do motor de regras: formulário de medicamentos com contratos, interações, regras por condição e metas |
| `tools/blocos_novos.py` | Situações, perfis e outras informações acrescentados em 2026 e exames complementares dos casos originais |
| `tools/gen_conhecimento.py` | Extrai os fatos de cada bloco e gera `assets/js/conhecimento.js` e `docs/matriz-de-cruzamentos.md` |
| `assets/js/motor.js` | Motor de regras: fatos derivados (TFG, depuração de creatinina, metas, risco cardiovascular) e avaliação dos contratos |
| `tools/gen_gabarito.py` | Problemas da farmacoterapia de cada trecho e conduta de cada queixa; gera `assets/js/gabarito.js` e `docs/gabarito.md` |
| `index.html`, `assets/` | Aplicação web, sem dependências e sem etapa de compilação |
| `tests/` | Testes automatizados (Playwright) |
| `legado/django-2021/` | Versão original em Django, registrada no INPI |

## Como contribuir com casos

1. Acrescente os trechos em `dados/conteudo.csv`, cada um na coluna do seu bloco. Um trecho deve fazer sentido sozinho, porque será combinado com trechos de outros autores.
2. Perfis devem começar por "Sr." ou "Sra." e informar a idade ("67 anos"), para os filtros funcionarem. Situações clínicas devem começar por "HMP:" com as condições abreviadas (HAS, DM, DSLP etc.).
3. Anote em `tools/gen_gabarito.py` os problemas da farmacoterapia que o trecho evidencia.
4. Se o trecho traz um medicamento novo, inclua a ficha dele em `tools/conhecimento.py` (classes e contratos).
5. Rode `python3 tools/gen_dados.py`, `python3 tools/gen_gabarito.py` e `python3 tools/gen_conhecimento.py` e abra um *pull request*. Os testes conferem se o arquivo gerado está em dia.

## Como citar

> BOTTACIN, Wallace Entringer; BOTTACIN, Wadham Entringer. **Gerador de Pacientes**: software gerador de casos clínicos para ensino, treinamento e avaliação de profissionais de saúde nos campos da farmacoterapia, prescrição e terapêutica. Versão 4.1.1. Recife: Lab Coral, Universidade Federal de Pernambuco, 2026. Software. DOI: 10.5281/zenodo.25461202. Disponível em: https://wallacebottacin.github.io/gerador-de-pacientes/.

O DOI 10.5281/zenodo.25461202 (Zenodo) aponta sempre para a versão mais recente; cada versão também tem DOI próprio no Zenodo. O arquivo [`CITATION.cff`](CITATION.cff) permite gerar a citação em APA e BibTeX pelo botão "Cite this repository" do GitHub.

## Autoria e licença

Wallace Entringer Bottacin e Wadham Entringer Bottacin. Programa de computador registrado no INPI (processo BR512022003359-3). Mantido pelo [Lab Coral](https://labcoral.org) (Laboratório de Saúde Digital e IA Aplicada à Clínica), Departamento de Ciências Farmacêuticas, Universidade Federal de Pernambuco.

O código é software livre sob a [GNU GPL v3 ou posterior](LICENSE) e o conteúdo dos casos está sob CC BY 4.0, com os termos de atribuição descritos em [`NOTICE.md`](NOTICE.md).
