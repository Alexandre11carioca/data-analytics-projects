# Projeto Looker (GCP) / Looker Studio — Visões Analíticas

Como portfólio, você pode demonstrar **competência com Looker** de duas formas:

## Opção A (rápida e gratuita): Looker Studio
1. Suba `../data/incidentes.csv` no Google Sheets (ou BigQuery, se tiver).
2. No Looker Studio, conecte a fonte (Sheets ou BigQuery).
3. Crie campos calculados:
   - `mes` = FORMAT_DATE("%Y-%m", DATE(data_abertura))
   - `sla_estourado_flag` = CASE WHEN sla_estourado = 1 THEN 1 ELSE 0 END
4. KPIs:
   - Total Incidentes
   - MTTR (média de tempo_resolucao_min filtrando status=Resolvido)
   - % SLA Estourado (média de sla_estourado_flag filtrando status=Resolvido)
5. Gráficos:
   - Série temporal (incidentes por mes)
   - Barras (top sistemas)
   - Tabela (tipo_incidente x prioridade)
   - Heatmap (dia da semana x hora) se disponível, ou matriz

## Opção B (mais forte): Looker + BigQuery + LookML (conceitual)
Mesmo que você não tenha o ambiente agora, descreva no README como faria:
- Dataset no BigQuery
- Camada semântica no LookML (dimensions, measures)
- Explores com governança de métricas

### Exemplo de medidas (conceito)
- `total_incidentes` = count
- `mttr_min` = average(tempo_resolucao_min) com filtro status='Resolvido'
- `pct_sla_estourado` = sum(sla_estourado)/count com filtro status='Resolvido'

## O que colocar no currículo
“Construção de dashboards e camada analítica (métricas governadas) em Looker Studio/Looker, com KPIs de SLA, MTTR e performance por sistema.”
