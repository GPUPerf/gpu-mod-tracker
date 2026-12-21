# gpu-mod-tracker

Täglich aktualisierte Rangliste von GPU-Mods, VRAM-Upgrades, Unlocks und Reparatur-Themen –
automatisch recherchiert (Reddit + Fachpresse-RSS), per Claude eingeordnet und als
[`RANKING.md`](./RANKING.md) committet.

## Wie es läuft

```
collect/collect.py   ─▶  Roh-Fundstücke (Reddit API + RSS, optional X) → candidates.json
research/research.py ─▶  Claude ordnet neue Funde ins Schema ein (Dedup gegen DB) → db/runs/<datum>.json
db/tracker.py ingest ─▶  DuckDB befüllen (idempotent; Quelle der Wahrheit = db/runs/*.json)
render/render.py     ─▶  RANKING.md  (+ tracker.py report → TRENDS.md)
```

Der GitHub-Actions-Workflow [`.github/workflows/daily.yml`](./.github/workflows/daily.yml)
führt das täglich um 06:00 UTC aus und committet `RANKING.md`, `TRENDS.md` und das neue
`db/runs/<datum>.json` zurück. Manuell: Actions-Tab → „Daily GPU-Mod-Tracker" → Run workflow.

## Einmalige Einrichtung (GitHub Secrets)

Settings → Secrets and variables → Actions:

| Secret | Wofür | Pflicht |
| --- | --- | --- |
| `ANTHROPIC_API_KEY` | AI-Einordnung (Claude) | ja |
| `REDDIT_CLIENT_ID` / `REDDIT_CLIENT_SECRET` | Reddit-API (praw) | für Reddit |
| `REDDIT_USER_AGENT` | z. B. `gpu-mod-tracker/1.0 by u/<name>` | für Reddit |
| `X_BEARER_TOKEN` | nur falls X aktiviert | nein |

Optionale **Variable** (nicht Secret) `RESEARCH_MODEL`, z. B. `claude-haiku-5-5` für einen
günstigeren Tageslauf (Default: `claude-opus-5-5`).

Ohne Reddit-Keys läuft der Tracker nur mit RSS. **X ist standardmäßig aus** (API
kostenpflichtig/limitiert) – in `collect/sources.yaml` unter `x.enable` aktivierbar.

## Daten

- `db/runs/*.json` – jeder Lauf als JSON; die DuckDB lässt sich daraus jederzeit neu bauen.
- `db/gpu_tracker.duckdb` – wird im Lauf gebaut, **nicht** versioniert (gitignored).
- Schema: `db/schema.sql` (Tabellen `cards`, `observations`, `finds`, `sop_tools`, `retailers`).

Lokal testen: `pip install -r requirements.txt && python3 render/render.py`.

## Quellen & Konfiguration

Subreddits, Suchbegriffe, RSS-Feeds und Keyword-Filter stehen in `collect/sources.yaml`
und lassen sich ohne Code-Änderung erweitern.
