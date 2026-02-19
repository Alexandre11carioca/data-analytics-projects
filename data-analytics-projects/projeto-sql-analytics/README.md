# Projeto SQL Analytics — Incidentes & Performance

Este projeto demonstra domínio de **SQL** para exploração e validação de dados, criação de **KPIs** e análises acionáveis.

## Dataset
- `../data/incidentes.csv` (sintético, pronto para portfólio)

## KPIs (exemplos)
- Volume mensal de incidentes
- Top sistemas por incidentes
- **MTTR** por sistema
- **% SLA estourado** por prioridade
- Heatmap por dia/hora
- Score de impacto mensal

## Como rodar rápido (SQLite)
1. Instale dependências:
   ```bash
   pip install pandas
   ```
2. Execute:
   ```bash
   python load_to_sqlite.py
   ```

## Observações
- As queries em `queries.sql` estão no formato **SQLite**. Para Postgres/BigQuery/Looker, adapte a função de data.
