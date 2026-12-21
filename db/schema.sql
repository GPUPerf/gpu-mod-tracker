-- GPU- & Mod-Tracker (DuckDB). Zeitreihe: jede Crawler-Woche fügt Beobachtungen hinzu.
CREATE TABLE IF NOT EXISTS cards (
  card_id            VARCHAR PRIMARY KEY,   -- z. B. 'rtx5090-96gb-mod'
  name               VARCHAR,
  variant            VARCHAR,               -- 'stock' | 'mod'
  base_card_id       VARCHAR,               -- bei Mods: zugehörige Stock-Karte
  gpu_die            VARCHAR,
  fab                VARCHAR,
  shaders            INTEGER,
  bus_interface      VARCHAR,
  mem_type           VARCHAR,
  mem_gb             DOUBLE,
  mem_bus_bits       INTEGER,
  bandwidth_gbs      DOUBLE,
  boost_mhz          INTEGER,
  board_power_w      INTEGER,
  fp16_tflops        DOUBLE,
  device_id          VARCHAR,
  mem_modules        VARCHAR,               -- Bausteine/Bestückung
  mod_method         VARCHAR,
  reversible         BOOLEAN,
  workshop_relevance INTEGER,               -- 1–5
  diag_notes         VARCHAR,
  updated_at         DATE
);
CREATE TABLE IF NOT EXISTS observations (     -- Preis/Verfügbarkeit über die Zeit
  obs_date      DATE,
  card_id       VARCHAR,
  price         DOUBLE,
  currency      VARCHAR,                      -- 'USD' | 'EUR'
  availability  VARCHAR,                      -- 'listing' | 'retail' | 'used' | 'rumor'
  source_url    VARCHAR,
  confidence    VARCHAR,                      -- 'confirmed' | 'unconfirmed'
  PRIMARY KEY (obs_date, card_id, source_url)
);
CREATE TABLE IF NOT EXISTS finds (            -- jeder gemeldete Fund (ersetzt langfristig seen.md)
  find_date  DATE,
  title      VARCHAR,
  url        VARCHAR PRIMARY KEY,
  category   VARCHAR,                         -- 'new-gpu' | 'vram-mod' | 'unlock' | 'mining-reuse' | 'repair-tool' | 'listing'
  card_id    VARCHAR,
  confidence VARCHAR
);
CREATE OR REPLACE VIEW price_per_gb AS
SELECT o.obs_date, o.card_id, c.name, c.variant, o.price, o.currency, c.mem_gb,
       round(o.price / c.mem_gb, 2) AS price_per_gb,
       CASE WHEN c.fp16_tflops > 0 THEN round(o.price / c.fp16_tflops, 2) END AS price_per_fp16_tflop,
       o.confidence, o.source_url
FROM observations o JOIN cards c USING (card_id);

-- SOP- & Tool-Register (ergänzt vom Thread "GPU-Mod-Rangliste"), damit Rebuilds es behalten.
CREATE TABLE IF NOT EXISTS sop_tools (
  entry_id    VARCHAR PRIMARY KEY,
  kind        VARCHAR,          -- 'sop' | 'tool'
  card_mod    VARCHAR,
  source_url  VARCHAR,
  difficulty  VARCHAR,          -- 'niedrig' | 'mittel' | 'hoch' | 'sehr hoch'
  tools       VARCHAR,
  steps       VARCHAR,
  risks       VARCHAR,
  status      VARCHAR,          -- 'belegt' | 'unbelegt' | 'experimentell' | 'ausgereift' | 'zu-sichten' | 'roadmap'
  updated_at  DATE
);

-- Händler- & Anbieter-Register (Thread "Retailer- und Anbieterübersicht"), intern.
CREATE TABLE IF NOT EXISTS retailers (
  retailer_id  VARCHAR PRIMARY KEY,   -- z. B. 'mindfactory'
  name         VARCHAR,
  url          VARCHAR,
  kind         VARCHAR,   -- 'hersteller' | 'aib' | 'haendler' | 'marktplatz' | 'preisvergleich' | 'bauteile' | 'gebraucht' | 'werkzeug'
  region       VARCHAR,   -- 'DE' | 'EU' | 'UK' | 'CH' | 'CN' | 'global' …
  segment      VARCHAR,   -- 'neu' | 'gebraucht/defekt' | 'mod' | 'ersatzteile' | 'tools'
  brands       VARCHAR,   -- geführte GPU-Marken / Schwerpunkt
  use_for      VARCHAR,   -- wofür für die Werkstatt relevant
  trust        INTEGER,   -- 1–5 (5 = etablierter Händler, Käuferschutz)
  notes        VARCHAR,
  source       VARCHAR,   -- 'gigabyte-wtb' | 'recherche' | 'wissen'
  updated_at   DATE
);
