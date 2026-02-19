# projeto-analise-python/eda_incidentes.py
# EDA completa (sem seaborn) + insights para portfólio
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
CSV = BASE / "data" / "incidentes.csv"

df = pd.read_csv(CSV, parse_dates=["data_abertura","data_fechamento"])

# Feature engineering
df["mes"] = df["data_abertura"].dt.to_period("M").astype(str)
df["dia_semana"] = df["data_abertura"].dt.day_name()
df["hora"] = df["data_abertura"].dt.hour

print("Linhas:", len(df))
print("\nStatus:")
print(df["status"].value_counts())
print("\nMTTR geral (min):", round(df.loc[df["status"]=="Resolvido","tempo_resolucao_min"].mean(), 2))

# 1) Incidentes por mês
by_month = df.groupby("mes")["id"].count().sort_index()
ax = by_month.plot(kind="line")
ax.set_title("Incidentes por mês")
ax.set_xlabel("Mês")
ax.set_ylabel("Total")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(Path(__file__).resolve().parent / "incidentes_por_mes.png", dpi=160)
plt.close()

# 2) MTTR por sistema (top 8)
resolved = df[df["status"]=="Resolvido"].copy()
mttr = resolved.groupby("sistema")["tempo_resolucao_min"].mean().sort_values(ascending=False).head(8)
ax = mttr.plot(kind="bar")
ax.set_title("MTTR médio por sistema (min) — Top 8")
ax.set_xlabel("Sistema")
ax.set_ylabel("MTTR (min)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(Path(__file__).resolve().parent / "mttr_por_sistema.png", dpi=160)
plt.close()

# 3) SLA estourado por prioridade
sla = resolved.groupby("prioridade")["sla_estourado"].mean().sort_index() * 100
ax = sla.plot(kind="bar")
ax.set_title("% SLA estourado por prioridade")
ax.set_xlabel("Prioridade")
ax.set_ylabel("%")
plt.tight_layout()
plt.savefig(Path(__file__).resolve().parent / "sla_por_prioridade.png", dpi=160)
plt.close()

# Insights text
insights = []
top_sys = df["sistema"].value_counts().head(3)
insights.append(f"Top 3 sistemas por volume: {', '.join([f'{i} ({v})' for i,v in top_sys.items()])}.")
worst_mttr = mttr.head(3)
insights.append(f"Maiores MTTR médio: {', '.join([f'{i} ({v:.1f} min)' for i,v in worst_mttr.items()])}.")
worst_sla = sla.sort_values(ascending=False).head(2)
insights.append(f"Prioridades com maior % SLA estourado: {', '.join([f'{i} ({v:.1f}%)' for i,v in worst_sla.items()])}.")
Path(__file__).resolve().parent.joinpath("INSIGHTS.md").write_text("\n".join(f"- {x}" for x in insights), encoding="utf-8")

print("\nArquivos gerados: incidentes_por_mes.png, mttr_por_sistema.png, sla_por_prioridade.png, INSIGHTS.md")
