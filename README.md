# Painel das escolas do Espírito Santo

Análise das escolas em atividade no ES com dados do Censo Escolar 2025 (INEP).
Os dados são limpos em Python, armazenados no MySQL e apresentados no Power BI.

![Painel](powerbi/painel.png)

## Tecnologias
Python (pandas, SQLAlchemy), MySQL e Power BI.

## Principais resultados
- 3.046 escolas em atividade e 867.017 matrículas na educação básica.
- A rede municipal tem a menor proporção de escolas com biblioteca (29,1%; estadual: 77,9%).
- Linhares é o município com mais escolas sem internet (20), em números absolutos.

## Tratamento dos dados
- Os 801 registros sem informação de internet eram escolas paralisadas (758) ou extintas (43), por isso a análise considera só as escolas em atividade.
- 60 escolas em atividade (55 privadas e 5 municipais) não têm registro na tabela de matrícula. O motivo não foi investigado.

## Modelo do banco
`municipio` 1:N `escola`; `escola` 1:1 `infraestrutura`; `escola` 1:1 (opcional) `matricula`.

## Como executar
1. Baixe os [microdados do Censo Escolar 2025](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-escolar) e coloque as tabelas de escola e matrícula em `dados/`.
2. Crie o ambiente: `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`
3. Crie o banco: `mysql -u root -p < sql/schema.sql`
4. Crie o usuário `painel` com acesso ao banco `escolas_es` e um arquivo `.env` com `DB_PASSWORD=sua_senha`.
5. Rode `python src/limpar.py` e depois `python src/carregar.py`.
6. Abra `powerbi/painel-escolas-es.pbix`.
