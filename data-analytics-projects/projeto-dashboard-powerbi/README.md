# Projeto Power BI — Dashboard Executivo (Incidentes & Performance)

## Objetivo
Criar um dashboard claro e performático, com foco em **métricas acionáveis** e tomada de decisão.

## Fonte de dados
- `../data/incidentes.csv`

## Modelo (tabela única)
Importe o CSV como `incidentes`.

**Colunas de data**:
- data_abertura (Date/Time)
- data_fechamento (Date/Time)

## Medidas (DAX)
Veja `medidas_dax.txt`.

## Páginas sugeridas
1) **Overview**
   - KPIs: Total Incidentes, Incidentes Resolvidos, MTTR, % SLA Estourado, Impacto Total
   - Série temporal: incidentes por mês
   - Top sistemas por incidentes

2) **SLA & Qualidade**
   - % SLA Estourado por prioridade
   - MTTR por sistema
   - Filtros: prioridade, sistema, time_responsavel

3) **Exploração**
   - Heatmap dia/hora (ou matriz)
   - Incidentes por canal_deteccao
   - Incidentes por tipo_incidente

## Storytelling (como apresentar)
- “Onde dói mais?” → Top sistemas + MTTR
- “O que quebra SLA?” → % SLA por prioridade e tipo
- “Quando acontece?” → heatmap e tendência mensal
