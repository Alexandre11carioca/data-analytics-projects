-- projeto-sql-analytics/schema.sql
-- Modelo simples para análise de incidentes (PostgreSQL/SQLite friendly com pequenas adaptações)

CREATE TABLE IF NOT EXISTS incidentes (
  id INTEGER PRIMARY KEY,
  data_abertura TIMESTAMP,
  data_fechamento TIMESTAMP,
  sistema TEXT,
  tipo_incidente TEXT,
  prioridade TEXT,
  status TEXT,
  tempo_resolucao_min INTEGER,
  sla_min INTEGER,
  sla_estourado INTEGER,
  time_responsavel TEXT,
  canal_deteccao TEXT,
  impacto INTEGER
);
