"""Collector: sammelt Roh-Fundstücke (Reddit + RSS + optional X) in eine Kandidaten-JSON.

  python3 collect/collect.py > candidates-$(date +%F).json

Gibt {"candidates": [{title, url, source, text, published}]} auf stdout aus.
Jede Quelle ist best-effort: fehlende Keys oder Netzfehler überspringen die Quelle,
statt den Lauf abzubrechen. Die eigentliche Einordnung macht research/research.py.
"""
import os, sys, json, datetime, urllib.request, urllib.error, re

HERE = os.path.dirname(os.path.abspath(__file__))

def load_cfg():
    import yaml  # pyyaml ist via praw/anthropic meist vorhanden; sonst requirements
    with open(os.path.join(HERE, "sources.yaml")) as f:
        return yaml.safe_load(f)

def log(*a):
    print(*a, file=sys.stderr)

def matches(cfg, *texts):
    blob = " ".join(t for t in texts if t).lower()
    return any(k.lower() in blob for k in cfg.get("keywords", []))

def from_reddit(cfg):
    cid = os.environ.get("REDDIT_CLIENT_ID")
    csec = os.environ.get("REDDIT_CLIENT_SECRET")
    ua = os.environ.get("REDDIT_USER_AGENT", "gpu-mod-tracker/1.0")
    if not (cid and csec):
        log("[reddit] keine Credentials – übersprungen")
        return []
    try:
        import praw
    except ImportError:
        log("[reddit] praw nicht installiert – übersprungen")
        return []
    try:
        reddit = praw.Reddit(client_id=cid, client_secret=csec, user_agent=ua)
        out, seen = [], set()
        for sub in cfg.get("reddit_subreddits", []):
            for term in cfg.get("reddit_search_terms", ["mod"]):
                try:
                    for p in reddit.subreddit(sub).search(term, sort="new",
                            time_filter="week", limit=cfg.get("reddit_limit_per_sub", 40)):
                        url = f"https://www.reddit.com{p.permalink}"
                        if url in seen:
                            continue
                        text = (p.selftext or "")[:2000]
                        if not matches(cfg, p.title, text):
                            continue
                        seen.add(url)
                        out.append({"title": p.title, "url": url, "source": f"reddit/r/{sub}",
                                    "text": text,
                                    "published": datetime.datetime.utcfromtimestamp(p.created_utc).date().isoformat()})
                except Exception as e:
                    log(f"[reddit] r/{sub} '{term}': {e}")
        log(f"[reddit] {len(out)} Kandidaten")
        return out
    except Exception as e:
        log(f"[reddit] Fehler: {e}")
        return []

def from_rss(cfg):
    try:
        import feedparser
    except ImportError:
        log("[rss] feedparser nicht installiert – übersprungen")
        return []
    out = []
    for feed in cfg.get("rss_feeds", []):
        try:
            d = feedparser.parse(feed)
            for e in d.entries[:60]:
                title = getattr(e, "title", "")
                summ = re.sub("<[^>]+>", "", getattr(e, "summary", ""))[:1500]
                if not matches(cfg, title, summ):
                    continue
                pub = ""
                if getattr(e, "published_parsed", None):
                    pub = datetime.date(*e.published_parsed[:3]).isoformat()
                out.append({"title": title, "url": getattr(e, "link", ""),
                            "source": f"rss/{feed.split('/')[2]}", "text": summ, "published": pub})
        except Exception as ex:
            log(f"[rss] {feed}: {ex}")
    log(f"[rss] {len(out)} Kandidaten")
    return out

def from_x(cfg):
    xc = cfg.get("x", {})
    if not xc.get("enable"):
        return []
    token = os.environ.get("X_BEARER_TOKEN")
    if not token:
        log("[x] aktiviert, aber kein X_BEARER_TOKEN – übersprungen")
        return []
    out = []
    for q in xc.get("queries", []):
        try:
            url = ("https://api.twitter.com/2/tweets/search/recent?query="
                   + urllib.parse.quote(q)
                   + f"&max_results={min(xc.get('max_results',30),100)}&tweet.fields=created_at")
            req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
            data = json.load(urllib.request.urlopen(req, timeout=20))
            for t in data.get("data", []):
                out.append({"title": t["text"][:120], "url": f"https://x.com/i/status/{t['id']}",
                            "source": "x", "text": t["text"],
                            "published": (t.get("created_at") or "")[:10]})
        except Exception as e:
            log(f"[x] '{q}': {e}")
    log(f"[x] {len(out)} Kandidaten")
    return out

def main():
    cfg = load_cfg()
    cands = from_reddit(cfg) + from_rss(cfg) + from_x(cfg)
    # Dedup per URL
    uniq = {c["url"]: c for c in cands if c.get("url")}
    log(f"[collect] gesamt {len(uniq)} eindeutige Kandidaten")
    json.dump({"candidates": list(uniq.values())}, sys.stdout, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
