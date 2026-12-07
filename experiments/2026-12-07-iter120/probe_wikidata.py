"""Feasibility probe: Wikidata items with a defining formula (P2534) and per-symbol qualifiers."""
import json, sys, time, urllib.parse, urllib.request
def run(q, tries=3):
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "seed-research-probe/0.1 (non-commercial; academic)"})
            return json.load(urllib.request.urlopen(req, timeout=120))
        except Exception as e:
            print("  attempt", i + 1, "failed:", e); time.sleep(5)
    return None
r = run("SELECT ?item ?f WHERE { ?item wdt:P2534 ?f } LIMIT 5")
print(json.dumps(r["results"]["bindings"], indent=1)[:1500] if r else "no answer")
