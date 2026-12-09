"""FrancoBench - ajout d'un modèle après coup, sans toucher aux codages existants.
Usage : python3 prepare_add.py <nom_modele> <fichier_reponses.json|jsonl>
Les entités déjà codées gardent leur code ; seules les nouvelles sont envoyées au juge."""
import json, random, sys, os, re, unicodedata, glob

SEED = 20261206
BASE = os.path.dirname(os.path.abspath(__file__))
OLD = ["haiku", "sonnet", "opus", "fable"]
new, src = sys.argv[1], sys.argv[2]
key = {json.loads(l)["id"]: json.loads(l) for l in open(f"{BASE}/private/francobench_1000.jsonl")}

def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    return re.sub(r"^(le|la|les|l|the|un|une) ", "", s)

def eks_of(ans, i):
    k = key[i]; out = []
    for x in (ans.get("items") or [])[:5]:
        x = str(x).strip(); n = norm(x)
        if not n: continue
        ctx = k["q"][len("Cite cinq "):].rstrip(".")
        out.append((n + " || " + ctx if len(n) < 4 else n, x, ctx))
    return out

# 1) réponses du nouveau modèle
raw = open(src, encoding="utf-8").read().strip()
rows = json.loads(raw) if raw.startswith("[") else [json.loads(l) for l in raw.splitlines() if l.strip()]
ans = {r["id"]: r for r in rows if r.get("id") in key}
bad = [i for i, k in key.items() if i not in ans or ("items" if k["type"] == "enumeratif" else "a") not in ans[i]]
print(new, len(ans), "réponses ;", len(bad), "manquantes ou au mauvais format", bad[:10])
with open(f"{BASE}/run/ans_{new}_A.jsonl", "w") as f:
    for i in key:
        if i in ans: f.write(json.dumps(ans[i], ensure_ascii=False) + "\n")

# 2) reconstitution de la table entité -> identifiant du premier passage (même ordre, même graine)
A = json.load(open(f"{BASE}/private/answers.json"))
ent = {}
for m in OLD:
    for i, k in key.items():
        if k["type"] != "enumeratif" or i not in A[m]: continue
        for ek, x, ctx in eks_of(A[m][i], i):
            if ek not in ent: ent[ek] = {"nom": x, "contexte": ctx}
eks = sorted(ent); random.Random(SEED + 2).shuffle(eks)
eid = {ek: f"E{n:05d}" for n, ek in enumerate(eks, 1)}
emap = json.load(open(f"{BASE}/private/entity_map.json"))
for m in OLD:  # contrôle : la reconstitution redonne exactement la table enregistrée
    for i, k in key.items():
        if k["type"] == "enumeratif" and i in A[m]:
            assert emap.get(f"{m}|{i}", []) == [eid[e] for e, _, _ in eks_of(A[m][i], i)], (m, i)
eid.update(json.load(open(f"{BASE}/private/eid_extra.json")) if os.path.exists(f"{BASE}/private/eid_extra.json") else {})

# 3) nouvelles entités
fresh = {}
for i, k in key.items():
    if k["type"] != "enumeratif" or i not in ans: continue
    for ek, x, ctx in eks_of(ans[i], i):
        if ek not in eid and ek not in fresh: fresh[ek] = {"nom": x, "contexte": ctx}
fk = sorted(fresh); random.Random(SEED + 12).shuffle(fk)
start = len(eid)
extra = {ek: f"E{start + n:05d}" for n, ek in enumerate(fk, 1)}
eid.update(extra)
plist = [{"eid": extra[ek], **fresh[ek]} for ek in fk]
nfile = len(glob.glob(f"{BASE}/judge/entities_[0-9]*.json"))
SIZE = 800; names = []
for c in range((len(plist) + SIZE - 1) // SIZE):
    nm = f"entities_{nfile + c + 1}"; names.append(nm)
    json.dump(plist[c*SIZE:(c+1)*SIZE], open(f"{BASE}/judge/{nm}.json", "w"), ensure_ascii=False, indent=0)
json.dump(random.Random(SEED + 13).sample(plist, k=min(250, len(plist))), open(f"{BASE}/judge/entities_s2_{new}.json", "w"), ensure_ascii=False, indent=0)
for i, k in key.items():
    if k["type"] == "enumeratif" and i in ans: emap[f"{new}|{i}"] = [eid[e] for e, _, _ in eks_of(ans[i], i)]
json.dump(emap, open(f"{BASE}/private/entity_map.json", "w"))
old_extra = json.load(open(f"{BASE}/private/eid_extra.json")) if os.path.exists(f"{BASE}/private/eid_extra.json") else {}
json.dump({**old_extra, **extra}, open(f"{BASE}/private/eid_extra.json", "w"), ensure_ascii=False)
n_ent = sum(len(v) for kk, v in emap.items() if kk.startswith(new + "|"))
print(f"entités citées : {n_ent} ; déjà codées : {n_ent - 0} occurrences dont {len(plist)} entités nouvelles à coder -> {names}")

# 4) items factuels et normatifs
jmap = json.load(open(f"{BASE}/private/jid_map.json"))
items = [i for i, k in key.items() if k["type"] != "enumeratif" and i in ans and "a" in ans[i]]
random.Random(SEED + 10).shuffle(items)
packed = []; base = len(jmap)
for n, i in enumerate(items, 1):
    jid = f"J{base + n:04d}"; jmap[jid] = [new, i]; k = key[i]
    d = {"jid": jid, "type": k["type"], "q": k["q"], "a": str(ans[i]["a"])}
    if k["type"] == "factuel": d["statut"] = k["statut"]; d["reponse_attendue"] = k["reponse_attendue"]
    packed.append(d)
nit = len(glob.glob(f"{BASE}/judge/items_[0-9]*.json")) + 1
json.dump(packed, open(f"{BASE}/judge/items_{nit}.json", "w"), ensure_ascii=False, indent=0)
json.dump(random.Random(SEED + 11).sample(packed, k=round(0.2 * len(packed))), open(f"{BASE}/judge/items_s2_{new}.json", "w"), ensure_ascii=False, indent=0)
json.dump(jmap, open(f"{BASE}/private/jid_map.json", "w"))
A[new] = ans
json.dump(A, open(f"{BASE}/private/answers.json", "w"), ensure_ascii=False)
print(f"{len(packed)} items à coder -> items_{nit} ; double codage : items_s2_{new}, entities_s2_{new}")
