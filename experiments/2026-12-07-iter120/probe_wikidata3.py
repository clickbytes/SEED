import json, time, urllib.parse, urllib.request
def run(q, tries=3):
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "seed-research-probe/0.1 (non-commercial; academic)"})
            return json.load(urllib.request.urlopen(req, timeout=170))["results"]["bindings"]
        except Exception as e:
            print("  attempt", i + 1, "failed:", str(e)[:80]); time.sleep(8)
    return None
n = lambda r: r[0]["n"]["value"] if r else "no answer"
print("physical quantities (Q107715 and subclasses) with a defining formula:",
      n(run("SELECT (COUNT(DISTINCT ?item) AS ?n) WHERE { ?item wdt:P31/wdt:P279* wd:Q107715 . ?item wdt:P2534 ?f }")))
print("... of which with a unit of measurement (P2237 or P8111):",
      n(run("SELECT (COUNT(DISTINCT ?item) AS ?n) WHERE { ?item wdt:P31/wdt:P279* wd:Q107715 . ?item wdt:P2534 ?f . { ?item wdt:P2237 ?u } UNION { ?item wdt:P8111 ?u } }")))
r = run("SELECT ?itemLabel ?f WHERE { ?item wdt:P31/wdt:P279* wd:Q107715 . ?item wdt:P2534 ?f . SERVICE wikibase:label { bd:serviceParam wikibase:language 'en'. } } LIMIT 15")
import re
for b in r or []:
    txt = re.sub(r"<[^>]+>", "", b["f"]["value"])[:70]
    print("  ", b["itemLabel"]["value"].encode("ascii", "replace").decode(), "|", txt.encode("ascii", "replace").decode())
