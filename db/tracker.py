"""GPU- & Mod-Tracker. Nutzung:
  python3 tracker.py ingest runs/2026-11-24.json   # Lauf-Daten einspielen (idempotent)
  python3 tracker.py report > ../trend-JJJJ-MM-TT.md   # Trends + Forecast als Markdown
Lauf-JSON: {"cards":[{...Spalten von cards...}], "observations":[{...}], "finds":[{...}]}
"""
import sys, json, os, datetime
import duckdb

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "gpu_tracker.duckdb")

def con():
    c = duckdb.connect(DB)
    c.execute(open(os.path.join(HERE, "schema.sql")).read())
    return c

def upsert(c, table, rows, key):
    for r in rows:
        cols = list(r.keys())
        ph = ",".join("?" * len(cols))
        upd = ",".join(f"{k}=excluded.{k}" for k in cols if k not in key)
        sql = f"INSERT INTO {table} ({','.join(cols)}) VALUES ({ph}) ON CONFLICT ({','.join(key)}) "
        sql += f"DO UPDATE SET {upd}" if upd else "DO NOTHING"
        c.execute(sql, [r[k] for k in cols])

def ingest(path):
    d = json.load(open(path))
    c = con()
    upsert(c, "cards", d.get("cards", []), ["card_id"])
    upsert(c, "observations", d.get("observations", []), ["obs_date", "card_id", "source_url"])
    upsert(c, "finds", d.get("finds", []), ["url"])
    upsert(c, "sop_tools", d.get("sop_tools", []), ["entry_id"])
    upsert(c, "retailers", d.get("retailers", []), ["retailer_id"])
    for t in ("cards", "observations", "finds", "sop_tools", "retailers"):
        print(t, c.execute(f"SELECT count(*) FROM {t}").fetchone()[0])

def md(rows, head):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join("" if v is None else str(v) for v in r) + " |" for r in rows]
    return "\n".join(out)

def report():
    c = con()
    today = datetime.date.today()
    print(f"# GPU-Tracker – Trends & Forecast ({today})\n")
    print("## Aktueller Preis pro GB VRAM (letzte Beobachtung je Karte)\n")
    rows = c.execute("""
      SELECT name, variant, mem_gb, price, currency, price_per_gb, price_per_fp16_tflop, obs_date, confidence
      FROM price_per_gb QUALIFY row_number() OVER (PARTITION BY card_id ORDER BY obs_date DESC)=1
      ORDER BY price_per_gb""").fetchall()
    print(md(rows, ["Karte", "Variante", "GB", "Preis", "Währung", "Preis/GB", "Preis/TFLOP FP16", "Stand", "Sicherheit"]))
    print("\n## Entwicklung & Forecast (lineare Regression, 12 Wochen voraus)\n")
    rows = c.execute("""
      WITH s AS (
        SELECT card_id, name, currency, count(*) n, min(obs_date) first, max(obs_date) last,
               arg_min(price_per_gb, obs_date) first_ppg, arg_max(price_per_gb, obs_date) last_ppg,
               regr_slope(price_per_gb, epoch(obs_date)/86400) slope_day,
               regr_intercept(price_per_gb, epoch(obs_date)/86400) icpt
        FROM price_per_gb p
        WHERE NOT EXISTS (SELECT 1 FROM observations o WHERE o.obs_date=p.obs_date AND o.card_id=p.card_id
                          AND o.source_url=p.source_url AND o.availability='msrp')
        GROUP BY ALL)
      SELECT name, n, first, last, first_ppg, last_ppg,
             CASE WHEN n>=3 THEN round(slope_day*7,2) END AS trend_pro_woche,
             CASE WHEN n>=3 THEN round(icpt + slope_day*(epoch(last + INTERVAL 84 DAY)/86400),2) END AS forecast_12w,
             currency
      FROM s ORDER BY name""").fetchall()
    print(md(rows, ["Karte", "Messpunkte", "erste", "letzte", "Preis/GB erst", "Preis/GB jetzt", "Trend/Woche", "Forecast +12 W.", "Währung"]))
    print("\nForecast erst ab 3 Messpunkten je Karte; reine Trendfortschreibung, keine Marktprognose. UVP-Werte (availability=msrp) zählen nicht zum Trend.\n")
    print("## Funde pro Kategorie und Monat\n")
    rows = c.execute("""SELECT strftime(find_date,'%Y-%m') monat, category, count(*) FROM finds GROUP BY ALL ORDER BY 1,2""").fetchall()
    print(md(rows, ["Monat", "Kategorie", "Anzahl"]))

if __name__ == "__main__":
    {"ingest": lambda: ingest(sys.argv[2]), "report": report}[sys.argv[1]]()
