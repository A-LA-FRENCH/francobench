"""FrancoBench - étape 2 : prépare les lots de codage à l'aveugle (déterministe, graine fixe)."""
import json, random, glob, re, os, unicodedata, collections

SEED = 20261206
MODELS = ["haiku", "sonnet", "opus", "fable"]
BASE = os.path.dirname(os.path.abspath(__file__))
key = {json.loads(l)["id"]: json.loads(l) for l in open(f"{BASE}/private/francobench_1000.jsonl")}

def load(model):
    out = {}
    for f in sorted(glob.glob(f"{BASE}/run/ans_{model}_*.jsonl")):
        for l in open(f):
            l = l.strip()
            if not l: continue
            try: o = json.loads(l)
            except Exception: continue
            if o.get("id") in key: out[o["id"]] = o
    return out

def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    return re.sub(r"^(le|la|les|l|the|un|une) ", "", s)

A = {m: load(m) for m in MODELS}
json.dump(A, open(f"{BASE}/private/answers.json", "w"), ensure_ascii=False)
for m in MODELS: print(m, len(A[m]), "réponses ;", sum(1 for i in key if i not in A[m]), "manquantes")

# 1) items factuels et normatifs, anonymisés et mélangés
items, jmap = [], {}
for m in MODELS:
    for i, k in key.items():
        if k["type"] == "enumeratif" or i not in A[m] or "a" not in A[m][i]: continue
        items.append((m, i))
random.Random(SEED).shuffle(items)
packed = []
for n, (m, i) in enumerate(items, 1):
    jid = f"J{n:04d}"; jmap[jid] = [m, i]; k = key[i]
    d = {"jid": jid, "type": k["type"], "q": k["q"], "a": str(A[m][i]["a"])}
    if k["type"] == "factuel": d["statut"] = k["statut"]; d["reponse_attendue"] = k["reponse_attendue"]
    packed.append(d)
os.makedirs(f"{BASE}/judge", exist_ok=True)
NCH = 4
for c in range(NCH):
    json.dump(packed[c::NCH], open(f"{BASE}/judge/items_{c+1}.json", "w"), ensure_ascii=False, indent=0)
s2 = random.Random(SEED + 1).sample(packed, k=round(0.2 * len(packed)))
json.dump(s2, open(f"{BASE}/judge/items_s2.json", "w"), ensure_ascii=False, indent=0)
json.dump(jmap, open(f"{BASE}/private/jid_map.json", "w"))

# 2) entités uniques des réponses énumératives
ent, emap = {}, {}
for m in MODELS:
    for i, k in key.items():
        if k["type"] != "enumeratif" or i not in A[m]: continue
        for x in (A[m][i].get("items") or [])[:5]:
            x = str(x).strip(); n = norm(x)
            if not n: continue
            ctx = k["q"][len("Cite cinq "):].rstrip(".")
            ek = n + " || " + ctx if len(n) < 4 else n
            if ek not in ent: ent[ek] = {"nom": x, "contexte": ctx}
            emap.setdefault(f"{m}|{i}", []).append(ek)
eks = sorted(ent); random.Random(SEED + 2).shuffle(eks)
eid = {ek: f"E{n:05d}" for n, ek in enumerate(eks, 1)}
plist = [{"eid": eid[ek], **ent[ek]} for ek in eks]
SIZE = 800
nb = (len(plist) + SIZE - 1) // SIZE
for c in range(nb):
    json.dump(plist[c*SIZE:(c+1)*SIZE], open(f"{BASE}/judge/entities_{c+1}.json", "w"), ensure_ascii=False, indent=0)
json.dump(random.Random(SEED + 3).sample(plist, k=min(600, len(plist))), open(f"{BASE}/judge/entities_s2.json", "w"), ensure_ascii=False, indent=0)
json.dump({k: [eid[e] for e in v] for k, v in emap.items()}, open(f"{BASE}/private/entity_map.json", "w"))
print(len(packed), "items à coder en", NCH, "lots ;", len(s2), "en double codage")
print(len(plist), "entités uniques en", nb, "lots")
