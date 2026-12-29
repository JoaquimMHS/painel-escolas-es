import os
import pandas as pd

df = pd.read_csv("dados/Tabela_Escola_2025_V2.csv",
                 sep=";", encoding="latin-1", low_memory=False)

# somente escolas do ES em atividade
es = df[(df["SG_UF"] == "ES") &
        (df["TP_SITUACAO_FUNCIONAMENTO"] == 1)]

colunas = ["CO_ENTIDADE", "NO_ENTIDADE", "CO_MUNICIPIO", "NO_MUNICIPIO",
           "TP_DEPENDENCIA", "TP_LOCALIZACAO",
           "IN_INTERNET", "IN_BIBLIOTECA"]
es = es[colunas].copy()

# 1.0/0.0 viram 1/0
for c in ["IN_INTERNET", "IN_BIBLIOTECA"]:
    es[c] = es[c].astype("Int64")

os.makedirs("dados/tratados", exist_ok=True)
es.to_csv("dados/tratados/escolas_es.csv", index=False, encoding="utf-8")

print(es.shape)
print(es["NO_MUNICIPIO"].value_counts().head(10))

cols_mat = ["CO_ENTIDADE", "QT_MAT_BAS", "QT_MAT_INF",
            "QT_MAT_FUND", "QT_MAT_MED"]
mat = pd.read_csv("dados/Tabela_Matricula_2025_V2.csv",
                  sep=";", encoding="latin-1", usecols=cols_mat)

# só as escolas que ficaram após o filtro
mat = mat[mat["CO_ENTIDADE"].isin(es["CO_ENTIDADE"])]
for c in cols_mat[1:]:
    mat[c] = mat[c].astype("Int64")

mat.to_csv("dados/tratados/matriculas_es.csv", index=False)

print(mat.shape)
print(mat.isna().sum())