import json, time, urllib.parse, urllib.request
def run(q, tries=3):
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "seed-research-probe/0.1 (non-commercial; academic)"})
            return json.load(urllib.request.urlopen(req, timeout=150))["results"]["bindings"]
        except Exception as e:
            print("  attempt", i + 1, "failed:", str(e)[:80]); time.sleep(5)
    return None
print("statements with P7235 qualifier:", run("SELECT (COUNT(*) AS ?n) WHERE { ?item p:P2534 ?st . ?st pq:P7235 ?x }"))
print("items with a defining formula:", run("SELECT (COUNT(DISTINCT ?item) AS ?n) WHERE { ?item wdt:P2534 ?f }"))
r = run("SELECT ?item ?itemLabel ?f ?x ?xLabel WHERE { ?item p:P2534 ?st . ?st ps:P2534 ?f . ?st pq:P7235 ?x . SERVICE wikibase:label { bd:serviceParam wikibase:language 'en'. } } LIMIT 12")
for b in r or []: print(" ", b["itemLabel"]["value"], "|", b["f"]["value"][:60], "|", b["xLabel"]["value"])
