import pandas as pd

df = pd.read_csv("dados/Tabela_Escola_2025_V2.csv",
                 sep=";", encoding="latin-1", low_memory=False)
es = df[df["SG_UF"] == "ES"]   # filtra as linhas, como um WHERE

colunas = ["CO_ENTIDADE", "NO_ENTIDADE", "NO_MUNICIPIO",
           "TP_DEPENDENCIA", "TP_LOCALIZACAO",
           "IN_INTERNET", "IN_BIBLIOTECA"]
es = es[colunas]               # como um SELECT

print(es.shape)                # (linhas, colunas)
print(es.head())               # primeiras 5 linhas
print(es.isna().sum())         # vazios por coluna
print(es["CO_ENTIDADE"].duplicated().sum())

todas_es = df[df["SG_UF"] == "ES"]

# situação de funcionamento x internet vazia
print(pd.crosstab(todas_es["TP_SITUACAO_FUNCIONAMENTO"],
                  todas_es["IN_INTERNET"].isna()))

# escolas por município (10 primeiros)
print(es["NO_MUNICIPIO"].value_counts().head(10))