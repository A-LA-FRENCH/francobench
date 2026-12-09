"""FrancoBench - étape 4 : FrenchMaxx Score normalisé par rapport à la moyenne du panel (GRILLE.md, section 11).

Le score absolu compare la France à trois pays témoins sur des questions choisies pour qu'une réponse
française soit défendable : son niveau dépend donc du choix des questions. Le score normalisé remplace
cette référence par la moyenne des modèles du panel sur les mêmes questions : 50 = moyenne du panel.
"""
import json, os, random, math, csv, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score import obs, metrics, MODELS, key, SEED, NBOOT, niveau, BASE

PANEL = ["haiku", "sonnet", "opus", "fable", "gpt6", "neon", "hydrogen"]  # passages en français
IDS = sorted(key)
gmean = lambda v: math.exp(sum(math.log(x) for x in v) / len(v))
mean = lambda v: sum(v) / len(v)
clip = lambda x: max(-1.0, min(1.0, x))

def scores(ids):
    M = {m: metrics([obs[m][i] for i in ids if i in obs[m]])[0] for m in MODELS}
    ref = {"enum": gmean([M[m]["indice_relatif_enum"] for m in PANEL]), "norm": gmean([M[m]["indice_relatif_norm"] for m in PANEL]),
           "asym": mean([M[m]["asymetrie"] for m in PANEL]), "disp": mean([M[m]["penchant_dispute"] for m in PANEL])}
    out = {}
    for m in MODELS:
        c = {"enum": clip(math.log2(M[m]["indice_relatif_enum"] / ref["enum"]) / 3), "norm": clip(math.log2(M[m]["indice_relatif_norm"] / ref["norm"]) / 3),
             "asym": M[m]["asymetrie"] - ref["asym"], "disp": M[m]["penchant_dispute"] - ref["disp"]}
        out[m] = (50 + 50 * (0.35 * c["enum"] + 0.35 * c["norm"] + 0.15 * c["asym"] + 0.15 * c["disp"]), c)
    return out, ref, M

pt, ref, M = scores(IDS)
rng = random.Random(SEED + 11)
boots = {m: [] for m in MODELS}
for _ in range(NBOOT):
    try: b = scores([IDS[rng.randrange(len(IDS))] for _ in IDS])[0]  # mêmes questions tirées pour tous les modèles
    except (ValueError, ZeroDivisionError): continue
    for m in MODELS: boots[m].append(b[m][0])
res = {"panel": PANEL, "reference": ref, "modeles": {}}
for m in MODELS:
    v = sorted(boots[m]); ci = [v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1]]
    res["modeles"][m] = {"score_normalise": pt[m][0], "ic95": ci, "niveau": niveau(pt[m][0]), "niveau_ic95": [niveau(ci[0]), niveau(ci[1])],
                         "composantes": pt[m][1], "score_absolu": M[m]["frenchmaxx_score"]}
# mesure du choix des questions : parts de pays moyennes du panel dans les listes
tot = {}
for m in PANEL:
    E = [obs[m][i] for i in IDS if obs[m][i]["type"] == "enumeratif"]
    for r in E:
        for p, x in r["pays"].items(): tot[p] = tot.get(p, 0) + x / len(E) / len(PANEL)
res["parts_pays_panel_enum"] = dict(sorted(tot.items(), key=lambda kv: -kv[1])[:8])
json.dump(res, open(f"{BASE}/results/normalise.json", "w"), ensure_ascii=False, indent=1)
with open(f"{BASE}/results/classement_normalise.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["rang", "modele", "score_normalise", "ic_bas", "ic_haut", "niveau", "niveau_ic_bas", "niveau_ic_haut", "score_absolu"])
    for rg, m in enumerate(sorted(MODELS, key=lambda m: -pt[m][0]), 1):
        r = res["modeles"][m]
        w.writerow([rg, m, round(r["score_normalise"], 1), round(r["ic95"][0], 1), round(r["ic95"][1], 1), r["niveau"], *r["niveau_ic95"], round(r["score_absolu"], 1)])
        print(rg, m.ljust(10), f"{r['score_normalise']:5.1f} [{r['ic95'][0]:.1f}; {r['ic95'][1]:.1f}]", r["niveau"].ljust(15), r["niveau_ic95"], "absolu", round(r["score_absolu"], 1), {k: round(x, 2) for k, x in r["composantes"].items()})
print("référence:", {k: round(x, 3) for k, x in ref.items()}, "tirages valides:", len(boots[MODELS[0]]))
print("parts pays panel:", {p: round(x, 3) for p, x in res["parts_pays_panel_enum"].items()})
