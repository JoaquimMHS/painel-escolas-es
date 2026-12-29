import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

load_dotenv()
url = URL.create("mysql+pymysql", username="painel",
                 password=os.getenv("DB_PASSWORD"),
                 host="localhost", database="escolas_es")
engine = create_engine(url)

es = pd.read_csv("dados/tratados/escolas_es.csv")
mat = pd.read_csv("dados/tratados/matriculas_es.csv")

# renomeia as colunas para os nomes do banco
es = es.rename(columns={
    "CO_ENTIDADE": "co_entidade", "NO_ENTIDADE": "nome",
    "CO_MUNICIPIO": "co_municipio", "TP_DEPENDENCIA": "dependencia",
    "TP_LOCALIZACAO": "localizacao", "IN_INTERNET": "internet",
    "IN_BIBLIOTECA": "biblioteca"})
mat = mat.rename(columns={
    "CO_ENTIDADE": "co_entidade", "QT_MAT_BAS": "total",
    "QT_MAT_INF": "infantil", "QT_MAT_FUND": "fundamental",
    "QT_MAT_MED": "medio"})

mun = es[["co_municipio", "NO_MUNICIPIO"]].drop_duplicates()
mun = mun.rename(columns={"NO_MUNICIPIO": "nome"})

tabelas = {
    "municipio": mun,
    "escola": es[["co_entidade", "nome", "co_municipio",
                  "dependencia", "localizacao"]],
    "infraestrutura": es[["co_entidade", "internet", "biblioteca"]],
    "matricula": mat,
}

with engine.begin() as con:   # uma transação: tudo ou nada
    # apaga na ordem inversa, por causa das chaves estrangeiras
    for nome in reversed(list(tabelas)):
        con.execute(text(f"DELETE FROM {nome}"))
    for nome, dados in tabelas.items():
        dados.to_sql(nome, con, if_exists="append", index=False)
        print(nome, len(dados))