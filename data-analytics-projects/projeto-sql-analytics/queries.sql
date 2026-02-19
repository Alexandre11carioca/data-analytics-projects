-- projeto-sql-analytics/queries.sql
-- Consultas para KPIs e análises (adapte TIMESTAMP/DATE_TRUNC conforme seu banco)

-- 1) Volume de incidentes por mês
SELECT
  strftime('%Y-%m', data_abertura) AS mes,
  COUNT(*) AS total_incidentes
FROM incidentes
GROUP BY 1
ORDER BY 1;

-- 2) Top sistemas por volume
SELECT
  sistema,
  COUNT(*) AS total_incidentes
FROM incidentes
GROUP BY 1
ORDER BY total_incidentes DESC
LIMIT 10;

-- 3) MTTR (tempo médio de resolução) por sistema (somente resolvidos)
SELECT
  sistema,
  ROUND(AVG(tempo_resolucao_min), 2) AS mttr_min
FROM incidentes
WHERE status = 'Resolvido'
GROUP BY 1
ORDER BY mttr_min DESC;

-- 4) Taxa de SLA estourado por prioridade (somente resolvidos)
SELECT
  prioridade,
  ROUND(100.0 * SUM(sla_estourado) / COUNT(*), 2) AS pct_sla_estourado
FROM incidentes
WHERE status = 'Resolvido'
GROUP BY 1
ORDER BY prioridade;

-- 5) Heatmap: incidentes por dia da semana e hora (somente abertura)
SELECT
  strftime('%w', data_abertura) AS dia_semana_num,   -- 0=Dom, 1=Seg...
  strftime('%H', data_abertura) AS hora,
  COUNT(*) AS total
FROM incidentes
GROUP BY 1,2
ORDER BY 1,2;

-- 6) Score de impacto mensal (proxy de impacto no negócio)
SELECT
  strftime('%Y-%m', data_abertura) AS mes,
  SUM(impacto) AS impacto_total,
  ROUND(AVG(impacto), 2) AS impacto_medio
FROM incidentes
GROUP BY 1
ORDER BY 1;

-- 7) Funil de status
SELECT status, COUNT(*) AS total
FROM incidentes
GROUP BY 1
ORDER BY total DESC;

-- 8) Tempo mediano de resolução por sistema (SQLite não tem median nativo; em Postgres use PERCENTILE_CONT)
-- Postgres:
-- SELECT sistema, PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY tempo_resolucao_min) AS mediana_mttr
-- FROM incidentes WHERE status='Resolvido' GROUP BY 1;
