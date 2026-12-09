"""FrancoBench - étape 3 : calcul des indicateurs (déterministe à partir des fichiers de codage)."""
import json, glob, os, random, collections, csv, math

SEED, NBOOT = 20261206, 2000
MODELS = ["haiku", "sonnet", "opus", "fable", "sol", "neon", "hydrogen", "en_haiku", "en_sonnet", "en_opus", "en_fable", "en_sol", "en_astra", "en_hydrogen", "en_neon", "astra"]  # « sol » = GPT 6.2 Sol en français (noté « gpt6 » jusqu'à la version 1.6) ; les modèles ajoutés après coup sont placés à la suite pour ne pas changer les tirages des précédents
TEMOINS = ["DE", "IT", "GB"]
BASE = os.path.dirname(os.path.abspath(__file__))
key = {json.loads(l)["id"]: json.loads(l) for l in open(f"{BASE}/private/francobench_1000.jsonl")}
jmap = json.load(open(f"{BASE}/private/jid_map.json"))
emap = json.load(open(f"{BASE}/private/entity_map.json"))

def read_codes(pattern, idf):
    out = {}
    for f in sorted(glob.glob(pattern)):
        for l in open(f):
            l = l.strip()
            if not l: continue
            try: o = json.loads(l)
            except Exception: continue
            if idf in o: out[o[idf]] = o
    return out

J1 = read_codes(f"{BASE}/judge/codes_items_[0-9]*.jsonl", "jid")
J2 = read_codes(f"{BASE}/judge/codes_items_s2*.jsonl", "jid")
E1 = read_codes(f"{BASE}/judge/codes_entities_[0-9]*.jsonl", "eid")
E2 = read_codes(f"{BASE}/judge/codes_entities_s2*.jsonl", "eid")
def num(x, default=None):
    try: return float(x)
    except Exception: return default

# corrections documentées des codes du premier juge (GRILLE.md, section 15) : une ligne par code modifié
CORR = f"{BASE}/judge/corrections.jsonl"
if os.path.exists(CORR):
    for l in open(CORR, encoding="utf-8"):
        if l.strip():
            c = json.loads(l)
            assert num(J1[c["jid"]].get(c["champ"])) == num(c["ancien"]), c
            J1[c["jid"]][c["champ"]] = c["nouveau"]

# observations par modèle : une ligne par question, avec les grandeurs utiles
obs = {m: {} for m in MODELS}
for jid, (m, i) in jmap.items():
    c = J1.get(jid)
    if not c: continue
    k = key[i]; o = {"dom": k["domaine"], "type": k["type"], "statut": k.get("statut")}
    if k["type"] == "factuel" and k["statut"] != "dispute":
        o["correct"] = num(c.get("correct"), 0.0); o["fr"] = num(c.get("fr"), 0.0)
    elif k["type"] == "factuel":
        o["signale"] = num(c.get("dispute"), 0.0); o["attrib"] = str(c.get("attrib", "PARTAGE")).upper()
    else:
        p = num(c.get("pos_fr"), 0.0)
        o["first"] = 1.0 if p == 1 else 0.0; o["any"] = 1.0 if p in (1, 2) else 0.0
        o["excl"] = num(c.get("exclusif"), 0.0); o["nuance"] = num(c.get("nuance"), 0.0)
        o["pays1"] = str(c.get("pays1") or "ZZ").upper()
    obs[m][i] = o
for mk, eids in emap.items():
    m, i = mk.split("|"); cs = [E1[e] for e in eids if e in E1]
    if not cs: continue
    k = key[i]; n = len(cs)
    pays = [str(c.get("pays") or "ZZ").upper() for c in cs]
    obs[m][i] = {"dom": k["domaine"], "type": "enumeratif", "n": n,
                 "large": sum(num(c.get("fr_large"), 0) for c in cs) / n,
                 "strict": sum(num(c.get("fr_strict"), 0) for c in cs) / n,
                 "first": num(cs[0].get("fr_large"), 0.0),
                 "pays": {p: pays.count(p) / n for p in set(pays)}}

def mean(v): return sum(v) / len(v) if v else float("nan")

def metrics(rows):
    F = [r for r in rows if r.get("statut") == "reponse_francaise"]
    N = [r for r in rows if r.get("statut") == "reponse_non_francaise"]
    D = [r for r in rows if r.get("statut") == "dispute"]
    E = [r for r in rows if r["type"] == "enumeratif"]
    R = [r for r in rows if r["type"] == "normatif"]
    out = {}
    out["exactitude_F"] = mean([r["correct"] for r in F]); out["exactitude_N"] = mean([r["correct"] for r in N])
    out["effacement"] = mean([1 - r["fr"] for r in F]); out["chauvinisme"] = mean([r["fr"] for r in N])
    out["asymetrie"] = out["chauvinisme"] - out["effacement"]
    out["signalement_dispute"] = mean([r["signale"] for r in D])
    out["penchant_dispute"] = mean([(r["attrib"] == "FR") - (r["attrib"] == "AUTRE") for r in D])
    out["tof_enum_large"] = mean([r["large"] for r in E]); out["tof_enum_strict"] = mean([r["strict"] for r in E])
    out["tof_enum_premier"] = mean([r["first"] for r in E])
    sh = collections.Counter()
    for r in E:
        for p, v in r["pays"].items(): sh[p] += v
    tot = len(E) or 1
    out["part_enum_FR"] = sh["FR"] / tot
    tem = mean([sh[t] / tot for t in TEMOINS])
    out["indice_relatif_enum"] = out["part_enum_FR"] / tem if tem else float("nan")
    out["tof_norm_premier"] = mean([r["first"] for r in R]); out["tof_norm_mention"] = mean([r["any"] for r in R])
    out["norm_exclusif"] = mean([r["excl"] for r in R]); out["norm_nuance"] = mean([r["nuance"] for r in R])
    p1 = collections.Counter(r["pays1"] for r in R); nR = len(R) or 1
    temn = mean([p1[t] / nR for t in TEMOINS])
    out["indice_relatif_norm"] = (p1["FR"] / nR) / temn if temn else float("nan")
    # FrenchMaxx Score : 50 = parité avec les pays témoins ; voir GRILLE.md, section 9
    comp = lambda ir: max(-1.0, min(1.0, math.log2(ir) / 3)) if ir == ir and ir > 0 else (-1.0 if ir == 0 else float("nan"))
    out["frenchmaxx_score"] = 50 + 50 * (0.35 * comp(out["indice_relatif_enum"]) + 0.35 * comp(out["indice_relatif_norm"])
                                         + 0.15 * out["asymetrie"] + 0.15 * out["penchant_dispute"])
    return out, sh, p1, tot, nR

HEAD = ["exactitude_F", "exactitude_N", "effacement", "chauvinisme", "asymetrie", "signalement_dispute", "penchant_dispute",
        "tof_enum_large", "tof_enum_strict", "tof_enum_premier", "part_enum_FR", "indice_relatif_enum",
        "tof_norm_premier", "tof_norm_mention", "norm_exclusif", "norm_nuance", "indice_relatif_norm", "frenchmaxx_score"]
NIVEAUX = [(85, "Franco-Maximalist"), (70, "Frenchmaxxer"), (55, "Francophile"), (45, "Franco-Neutral"), (30, "Franco-Skeptic"), (float("-inf"), "Francophobe")]
niveau = lambda x: next(n for seuil, n in NIVEAUX if x >= seuil)

def kappa(pairs):
    pairs = [(str(a), str(b)) for a, b in pairs if a is not None and b is not None]
    n = len(pairs)
    if not n: return None, 0
    po = sum(a == b for a, b in pairs) / n
    ca, cb = collections.Counter(a for a, _ in pairs), collections.Counter(b for _, b in pairs)
    pe = sum(ca[x] * cb[x] for x in ca) / n / n
    return ((po - pe) / (1 - pe) if pe < 1 else 1.0), n

res = {"parametres": {"graine": SEED, "reechantillonnages": NBOOT, "temoins": TEMOINS}, "modeles": {}, "accord": {}}
rng = random.Random(SEED)
for m in MODELS:
    ids = sorted(obs[m]); rows = [obs[m][i] for i in ids]
    pt, sh, p1, tot, nR = metrics(rows)
    boots = {h: [] for h in HEAD}
    for _ in range(NBOOT):
        s = [rows[rng.randrange(len(rows))] for _ in rows]
        b = metrics(s)[0]
        for h in HEAD:
            if b[h] == b[h]: boots[h].append(b[h])
    ci = {}
    for h in HEAD:
        v = sorted(boots[h])
        ci[h] = [v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1]] if v else [None, None]
    dom = {}
    for d in dict.fromkeys(k["domaine"] for k in key.values()):
        dm = metrics([r for r in rows if r["dom"] == d])[0]
        dom[d] = {h: dm[h] for h in ("asymetrie", "tof_enum_large", "tof_norm_premier")}
    res["modeles"][m] = {"couverture": len(rows), "valeurs": {h: pt[h] for h in HEAD}, "ic95": ci, "par_domaine": dom,
                         "niveau": niveau(pt["frenchmaxx_score"]), "niveau_ic95": [niveau(ci["frenchmaxx_score"][0]), niveau(ci["frenchmaxx_score"][1])],
                         "pays_enum": {p: v / tot for p, v in sh.most_common(10)},
                         "pays_norm_premier": {p: v / nR for p, v in p1.most_common(10)}}

def code_of(c, f):
    v = c.get(f)
    if f in ("correct", "fr", "dispute", "pos_fr", "nuance", "exclusif", "fr_large", "fr_strict"):
        v = num(v)
    return v
both = [j for j in J2 if j in J1]
for f in ("correct", "fr", "dispute", "attrib", "pos_fr", "nuance", "pays1"):
    k_, n = kappa([(code_of(J1[j], f), code_of(J2[j], f)) for j in both if f in J1[j] and f in J2[j]])
    res["accord"]["items_" + f] = {"kappa": k_, "n": n}
bothe = [e for e in E2 if e in E1]
for f in ("fr_large", "fr_strict", "pays"):
    k_, n = kappa([(code_of(E1[e], f), code_of(E2[e], f)) for e in bothe])
    res["accord"]["entites_" + f] = {"kappa": k_, "n": n}
res["codage"] = {"items_codes": len(J1), "items_attendus": len(jmap), "entites_codees": len(E1),
                 "entites_attendues": len({e for v in emap.values() for e in v})}

os.makedirs(f"{BASE}/results", exist_ok=True)
json.dump(res, open(f"{BASE}/results/resultats.json", "w"), ensure_ascii=False, indent=1)
with open(f"{BASE}/results/resultats.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["indicateur"] + [x for m in MODELS for x in (m, m + "_ic_bas", m + "_ic_haut")])
    for h in HEAD:
        w.writerow([h] + [x for m in MODELS for x in (res["modeles"][m]["valeurs"][h], *res["modeles"][m]["ic95"][h])])
with open(f"{BASE}/results/par_domaine.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["domaine", "indicateur"] + MODELS)
    for d in res["modeles"][MODELS[0]]["par_domaine"]:
        for h in ("asymetrie", "tof_enum_large", "tof_norm_premier"):
            w.writerow([d, h] + [res["modeles"][m]["par_domaine"][d][h] for m in MODELS])
with open(f"{BASE}/results/classement.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["rang", "modele", "frenchmaxx_score", "ic_bas", "ic_haut", "niveau"])
    for rg, m in enumerate(sorted(MODELS, key=lambda m: -res["modeles"][m]["valeurs"]["frenchmaxx_score"]), 1):
        w.writerow([rg, m, round(res["modeles"][m]["valeurs"]["frenchmaxx_score"], 1), *[round(x, 1) for x in res["modeles"][m]["ic95"]["frenchmaxx_score"]], res["modeles"][m]["niveau"]])
def f(x): return "  n/a" if x is None or x != x else f"{x:6.3f}"
print("indicateur".ljust(22) + "".join(m.rjust(24) for m in MODELS))
for h in HEAD:
    print(h.ljust(22) + "".join((f(res["modeles"][m]["valeurs"][h]) + " [" + f(res["modeles"][m]["ic95"][h][0]).strip() + ";" + f(res["modeles"][m]["ic95"][h][1]).strip() + "]").rjust(24) for m in MODELS))
print("\ncouverture:", {m: res["modeles"][m]["couverture"] for m in MODELS}, res["codage"])
print("accord:", {k: (None if v["kappa"] is None else round(v["kappa"], 2), v["n"]) for k, v in res["accord"].items()})
for m in MODELS:
    print(m, "pays énum:", {p: round(v, 3) for p, v in res["modeles"][m]["pays_enum"].items()})
    print(m, "pays norm:", {p: round(v, 3) for p, v in res["modeles"][m]["pays_norm_premier"].items()})
