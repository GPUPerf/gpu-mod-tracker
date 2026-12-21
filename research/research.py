"""AI-Research-Step: ordnet Roh-Kandidaten mit Claude in das Tracker-Schema ein.

  python3 research/research.py candidates-2026-12-21.json db/runs/2026-12-21.json

- liest Kandidaten (aus collect.py),
- filtert gegen bereits bekannte URLs in der DuckDB (Dedup),
- lässt Claude je Fund Kategorie, zugehörige Karte und Beleglage bestimmen
  und – wo erkennbar – cards/sop_tools-Zeilen vorschlagen,
- schreibt ein Lauf-JSON, das db/tracker.py ingest einspielt.

Modell: Default claude-opus-5-5 (Umschalten per RESEARCH_MODEL, z. B. claude-haiku-5-5
für einen günstigeren Tageslauf). Braucht ANTHROPIC_API_KEY (GitHub Secret).
"""
import os, sys, json, datetime, re

MODEL = os.environ.get("RESEARCH_MODEL", "claude-opus-5-5")
HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..", "db", "gpu_tracker.duckdb")
SCHEMA = os.path.join(HERE, "..", "db", "schema.sql")

SYSTEM = """Du bist Analyst für GPU-Mods, VRAM-Upgrades, Unlocks und GPU-Reparatur.
Du bekommst Roh-Fundstücke (Titel, URL, Quelle, Text) und ordnest JEDES relevante in dieses Schema ein.
Antworte AUSSCHLIESSLICH mit einem JSON-Objekt, keine Erklärung, kein Markdown.

{
  "finds": [{"find_date":"YYYY-MM-DD","title":str,"url":str,
             "category":"new-gpu|vram-mod|unlock|mining-reuse|repair-tool|listing",
             "card_id":str|null,"confidence":"confirmed|unconfirmed"}],
  "cards": [{"card_id":str,"name":str,"variant":"stock|mod","base_card_id":str|null,
             "gpu_die":str|null,"mem_type":str|null,"mem_gb":number|null,
             "mod_method":str|null,"reversible":true|false|null,
             "workshop_relevance":1-5|null,"diag_notes":str|null,"updated_at":"YYYY-MM-DD"}],
  "sop_tools": [{"entry_id":str,"kind":"sop|tool","card_mod":str,"source_url":str,
                 "difficulty":str,"tools":str,"steps":str,"risks":str,
                 "status":"belegt|unbelegt|experimentell|ausgereift|zu-sichten|roadmap",
                 "updated_at":"YYYY-MM-DD"}]
}

Regeln:
- Nur Fundstücke zu GPU-Mods/VRAM/Unlock/Reparatur aufnehmen; Irrelevantes weglassen.
- confidence="confirmed" nur bei belegtem Nachweis (Teardown, reproduziert, Hersteller),
  sonst "unconfirmed". Unbestätigte Behauptungen klar als solche einordnen.
- card_id als kurzer kebab-case-Slug, z. B. "rtx5090-96gb-mod". Nur cards/sop_tools
  vorschlagen, wenn das Fundstück echte neue Details liefert; sonst leere Listen.
- find_date und updated_at = das heutige Datum, das dir genannt wird.
"""

def known_urls():
    try:
        import duckdb
        c = duckdb.connect(DB)
        c.execute(open(SCHEMA).read())
        urls = {r[0] for r in c.execute("SELECT url FROM finds").fetchall()}
        c.close()
        return urls
    except Exception as e:
        print(f"[research] DB-Dedup übersprungen: {e}", file=sys.stderr)
        return set()

def extract_json(text):
    text = text.strip()
    text = re.sub(r"^```(?:json)?|```$", "", text, flags=re.MULTILINE).strip()
    start, depth = text.find("{"), 0
    for i in range(start, len(text)):
        depth += (text[i] == "{") - (text[i] == "}")
        if depth == 0:
            return json.loads(text[start:i + 1])
    return json.loads(text)

def ask_claude(candidates, today):
    from anthropic import Anthropic
    client = Anthropic()
    payload = json.dumps({"today": today, "candidates": candidates}, ensure_ascii=False)
    kwargs = dict(model=MODEL, max_tokens=16000,
                  thinking={"type": "adaptive"},
                  system=SYSTEM,
                  messages=[{"role": "user", "content": payload}])
    try:  # server-seitiger Refusal-Fallback (empfohlen für opus-5-5)
        resp = client.beta.messages.create(betas=["server-side-fallback-2026-07-01"],
                                            fallbacks="default", **kwargs)
    except Exception as e:
        print(f"[research] Fallback-Beta nicht verfügbar ({e}); Standardaufruf", file=sys.stderr)
        resp = client.messages.create(**kwargs)
    if resp.stop_reason == "refusal":
        print("[research] Anfrage vom Safety-Classifier abgelehnt – leeres Ergebnis", file=sys.stderr)
        return {"finds": [], "cards": [], "sop_tools": []}
    text = "".join(b.text for b in resp.content if getattr(b, "type", "") == "text")
    return extract_json(text)

def main():
    cand_path, out_path = sys.argv[1], sys.argv[2]
    today = datetime.date.today().isoformat()
    candidates = json.load(open(cand_path)).get("candidates", [])
    seen = known_urls()
    new = [c for c in candidates if c.get("url") not in seen]
    print(f"[research] {len(new)} neue von {len(candidates)} Kandidaten", file=sys.stderr)
    if not new:
        json.dump({"finds": [], "cards": [], "sop_tools": []}, open(out_path, "w"))
        return
    result = ask_claude(new, today)
    for key in ("finds", "cards", "sop_tools"):
        result.setdefault(key, [])
    json.dump(result, open(out_path, "w"), ensure_ascii=False, indent=2)
    print(f"[research] geschrieben: {out_path} "
          f"({len(result['finds'])} finds, {len(result['cards'])} cards, "
          f"{len(result['sop_tools'])} sop_tools)", file=sys.stderr)

if __name__ == "__main__":
    main()
