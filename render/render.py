"""Renderer: baut RANKING.md aus der DuckDB.

  python3 render/render.py > RANKING.md

Enthält: Kopf mit Stand, Mod-Übersicht (cards stock vs. mod), SOP-/Tool-Register,
neueste Funde und – wo Preisbeobachtungen existieren – Preis/GB.
"""
import os, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..", "db", "gpu_tracker.duckdb")
SCHEMA = os.path.join(HERE, "..", "db", "schema.sql")

def con():
    import duckdb
    c = duckdb.connect(DB, read_only=False)
    c.execute(open(SCHEMA).read())
    return c

def table(rows, head):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join("" if v is None else str(v) for v in r) + " |" for r in rows]
    return "\n".join(out)

def main():
    today = datetime.date.today().isoformat()
    c = con()
    print(f"# GPU-Mod-Rangliste\n\n_Automatisch generiert · Stand {today}_\n")
    print("> Täglich aktualisiert aus Reddit/RSS-Recherche + AI-Einordnung. "
          "`confirmed` = belegt, `unconfirmed` = Behauptung, nicht unabhängig verifiziert.\n")

    print("## Karten: Mods vs. Stock\n")
    rows = c.execute("""
      SELECT name, variant, mem_type, mem_gb, mod_method, reversible,
             workshop_relevance, updated_at
      FROM cards ORDER BY coalesce(workshop_relevance,0) DESC, name""").fetchall()
    if rows:
        print(table(rows, ["Karte", "Variante", "Speicher", "GB", "Mod-Methode",
                            "Reversibel", "Werkstatt (1–5)", "Stand"]))
    else:
        print("_Noch keine Karten erfasst._")

    print("\n## SOP- & Tool-Register\n")
    rows = c.execute("""
      SELECT kind, card_mod, difficulty, status, source_url
      FROM sop_tools ORDER BY kind, status, card_mod""").fetchall()
    if rows:
        rows = [(k, cm, d, s, f"[Link]({u})" if u else "") for (k, cm, d, s, u) in rows]
        print(table(rows, ["Typ", "Karte/Mod", "Schwierigkeit", "Status", "Quelle"]))
    else:
        print("_Noch keine SOP-/Tool-Einträge._")

    print("\n## Neueste Funde (letzte 30 Tage)\n")
    rows = c.execute("""
      SELECT find_date, category, title, confidence, url
      FROM finds WHERE find_date >= current_date - 30
      ORDER BY find_date DESC LIMIT 50""").fetchall()
    if rows:
        rows = [(d, cat, (t[:70] + "…") if t and len(t) > 70 else t, conf, f"[Link]({u})")
                for (d, cat, t, conf, u) in rows]
        print(table(rows, ["Datum", "Kategorie", "Titel", "Beleg", "Quelle"]))
    else:
        print("_Noch keine Funde._")

    # Preis/GB nur, wenn Beobachtungen existieren
    try:
        rows = c.execute("""
          SELECT name, variant, mem_gb, price, currency, price_per_gb, obs_date, confidence
          FROM price_per_gb
          QUALIFY row_number() OVER (PARTITION BY card_id ORDER BY obs_date DESC)=1
          ORDER BY price_per_gb LIMIT 40""").fetchall()
        if rows:
            print("\n## Preis pro GB VRAM (letzte Beobachtung)\n")
            print(table(rows, ["Karte", "Variante", "GB", "Preis", "Währung",
                               "Preis/GB", "Stand", "Beleg"]))
    except Exception as e:
        print(f"<!-- price_per_gb übersprungen: {e} -->", file=sys.stderr)
    c.close()

if __name__ == "__main__":
    main()
