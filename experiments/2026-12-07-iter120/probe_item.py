import json, urllib.request
def get(ids):
    url = "https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=claims|labels&languages=en&ids=" + ids
    req = urllib.request.Request(url, headers={"User-Agent": "seed-research-probe/0.1 (non-commercial; academic)"})
    return json.load(urllib.request.urlopen(req, timeout=60))["entities"]
for qid in ("Q46276", "Q11379"):          # kinetic energy, energy
    e = get(qid)[qid]; print(qid, e["labels"]["en"]["value"])
    for st in e["claims"].get("P2534", []):
        print("  formula:", st["mainsnak"]["datavalue"]["value"][:120])
        for pid, qs in st.get("qualifiers", {}).items():
            for q in qs: print("   qualifier", pid, json.dumps(q.get("datavalue", {}).get("value"))[:150])
