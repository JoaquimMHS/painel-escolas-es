-- 1. Quais escolas em atividade não têm registro de matrícula?
SELECT e.dependencia, COUNT(*) AS escolas
FROM escola e
LEFT JOIN matricula m ON m.co_entidade = e.co_entidade
WHERE m.co_entidade IS NULL
GROUP BY e.dependencia;

-- 2. Municípios com mais escolas sem internet
SELECT mu.nome, COUNT(*) AS sem_internet
FROM escola e
JOIN municipio mu ON mu.co_municipio = e.co_municipio
JOIN infraestrutura i ON i.co_entidade = e.co_entidade
WHERE i.internet = 0
GROUP BY mu.co_municipio, mu.nome
ORDER BY sem_internet DESC
LIMIT 10;

SELECT e.dependencia,
       ROUND(AVG(i.biblioteca) * 100, 1) AS pct_biblioteca
FROM escola e
JOIN infraestrutura i ON i.co_entidade = e.co_entidade
GROUP BY e.dependencia;