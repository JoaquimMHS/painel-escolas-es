CREATE DATABASE IF NOT EXISTS escolas_es;
USE escolas_es;

CREATE TABLE municipio (
  co_municipio INT PRIMARY KEY,
  nome VARCHAR(100) NOT NULL
);

CREATE TABLE escola (
  co_entidade INT PRIMARY KEY,
  nome VARCHAR(200) NOT NULL,
  co_municipio INT NOT NULL,
  dependencia TINYINT NOT NULL,
  localizacao TINYINT NOT NULL,
  FOREIGN KEY (co_municipio) REFERENCES municipio(co_municipio)
);

CREATE TABLE infraestrutura (
  co_entidade INT PRIMARY KEY,
  internet TINYINT,
  biblioteca TINYINT,
  FOREIGN KEY (co_entidade) REFERENCES escola(co_entidade)
);

CREATE TABLE matricula (
  co_entidade INT PRIMARY KEY,
  total INT,
  infantil INT,
  fundamental INT,
  medio INT,
  FOREIGN KEY (co_entidade) REFERENCES escola(co_entidade)
);