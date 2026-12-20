# Gerador de Pacientes

**Casos clínicos fictícios para ensino, treinamento e avaliação em farmácia clínica, farmacoterapia e cuidado farmacêutico.**

[![Abrir o Gerador](https://img.shields.io/badge/abrir-Gerador%20de%20Pacientes-e05a43)](https://wallacebottacin.github.io/gerador-de-pacientes/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25461202.svg)](https://doi.org/10.5281/zenodo.25461202)
[![Código: GPL v3](https://img.shields.io/badge/c%C3%B3digo-GPL--3.0-blue)](LICENSE)
[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/conte%C3%BAdo-CC%20BY%204.0-lightgrey)](NOTICE.md)

Cada clique monta um paciente fictício juntando cinco blocos: **perfil do paciente**, **situação clínica** (doenças crônicas, farmacoterapia e exames), **queixa** (problemas de saúde autolimitados), **experiência com a medicação** e **outras informações** (história familiar, alergias, armazenamento). São mais de 867 milhões de combinações.

**Use agora:** https://wallacebottacin.github.io/gerador-de-pacientes/

## Recursos

- Filtros por sexo, faixa etária, condição crônica e tipo de queixa.
- Botão **Trocar** em cada bloco, para variar só uma parte do caso.
- **Link do caso:** quem abrir o link vê o mesmo paciente, o que ajuda a trabalhar o caso em turma.
- Cópia do caso em texto e versão para impressão.
- Funciona sem internet depois da primeira visita e não coleta dados.

Os pacientes são fictícios. O Gerador é um recurso educacional e não deve ser usado para decisões sobre pacientes reais.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `dados/conteudo.csv` | **Trechos dos casos**, uma coluna por bloco (mesmo formato da planilha original) |
| `dados/variaveis.csv` | O que cada bloco deve conter |
| `tools/gen_dados.py` | Limpa os trechos, corrige erros conhecidos, marca os filtros e gera `assets/js/dados.js` |
| `index.html`, `assets/` | Aplicação web, sem dependências e sem etapa de compilação |
| `tests/` | Testes automatizados (Playwright) |
| `legado/django-2021/` | Versão original em Django, registrada no INPI |

## Como contribuir com casos

1. Acrescente os trechos em `dados/conteudo.csv`, cada um na coluna do seu bloco. Um trecho deve fazer sentido sozinho, porque será combinado com trechos de outros autores.
2. Perfis devem começar por "Sr." ou "Sra." e informar a idade ("67 anos"), para os filtros funcionarem. Situações clínicas devem começar por "HMP:" com as condições abreviadas (HAS, DM, DSLP etc.).
3. Rode `python3 tools/gen_dados.py` e abra um *pull request*. Os testes conferem se o arquivo gerado está em dia.

## Como citar

> BOTTACIN, Wallace Entringer; BOTTACIN, Wadham Entringer. **Gerador de Pacientes**: software gerador de casos clínicos para ensino, treinamento e avaliação de profissionais de saúde nos campos da farmacoterapia, prescrição e terapêutica. Versão 2.0.0. Recife: Lab Coral, Universidade Federal de Pernambuco, 2026. Software. DOI: 10.5281/zenodo.25461202. Disponível em: https://wallacebottacin.github.io/gerador-de-pacientes/.

O DOI 10.5281/zenodo.25461202 (Zenodo) aponta sempre para a versão mais recente; cada versão também tem DOI próprio no Zenodo. O arquivo [`CITATION.cff`](CITATION.cff) permite gerar a citação em APA e BibTeX pelo botão "Cite this repository" do GitHub.

## Autoria e licença

Wallace Entringer Bottacin e Wadham Entringer Bottacin. Programa de computador registrado no INPI (processo BR512022003359-3). Mantido pelo [Lab Coral](https://labcoral.org) (Laboratório de Saúde Digital e IA Aplicada à Clínica), Departamento de Ciências Farmacêuticas, Universidade Federal de Pernambuco.

O código é software livre sob a [GNU GPL v3 ou posterior](LICENSE) e o conteúdo dos casos está sob CC BY 4.0, com os termos de atribuição descritos em [`NOTICE.md`](NOTICE.md).
