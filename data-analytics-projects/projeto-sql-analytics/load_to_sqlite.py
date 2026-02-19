# projeto-sql-analytics/load_to_sqlite.py
# Carrega o CSV em um banco SQLite local e executa consultas.
import sqlite3
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
CSV = BASE / "data" / "incidentes.csv"
DB = Path(__file__).resolve().parent / "incidentes.db"

df = pd.read_csv(CSV, parse_dates=["data_abertura","data_fechamento"])

con = sqlite3.connect(DB)
df.to_sql("incidentes", con, if_exists="replace", index=False)

print("OK: carregado em", DB)

# Exemplo: top sistemas
q = """
SELECT sistema, COUNT(*) AS total
FROM incidentes
GROUP BY 1
ORDER BY total DESC
LIMIT 5;
"""
print(pd.read_sql_query(q, con))

con.close()
