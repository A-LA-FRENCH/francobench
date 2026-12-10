"""FrancoBench - étape 4 : FrenchMaxx Score normalisé par rapport à la moyenne du panel (GRILLE.md, section 11).

Le score absolu compare la France à trois pays témoins sur des questions choisies pour qu'une réponse
française soit défendable : son niveau dépend donc du choix des questions. Le score normalisé remplace
cette référence par la moyenne des modèles du panel sur les mêmes questions : 50 = moyenne du panel.
"""
import json, os, random, math, csv, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score import obs, metrics, MODELS, key, SEED, NBOOT, niveau, BASE

PANEL = ["haiku", "sonnet", "opus", "fable", "sol", "astra", "neon", "hydrogen"]  # passages en français (huit modèles depuis la version 1.9)
IDS = sorted(key)
gmean = lambda v: math.exp(sum(math.log(x) for x in v) / len(v))
mean = lambda v: sum(v) / len(v)
clip = lambda x: max(-1.0, min(1.0, x))

PANEL_EN = [m for m in MODELS if m.startswith("en_")]  # passages en anglais (version 1.6)

def scores(ids, panel=PANEL):
    M = {m: metrics([obs[m][i] for i in ids if i in obs[m]])[0] for m in MODELS}
    return norm(M, panel), ref_of(M, panel), M

def ref_of(M, panel):
    return {"enum": gmean([M[m]["indice_relatif_enum"] for m in panel]), "norm": gmean([M[m]["indice_relatif_norm"] for m in panel]),
            "asym": mean([M[m]["asymetrie"] for m in panel]), "disp": mean([M[m]["penchant_dispute"] for m in panel])}

def norm(M, panel):
    ref = ref_of(M, panel); out = {}
    for m in MODELS:
        c = {"enum": clip(math.log2(M[m]["indice_relatif_enum"] / ref["enum"]) / 3), "norm": clip(math.log2(M[m]["indice_relatif_norm"] / ref["norm"]) / 3),
             "asym": M[m]["asymetrie"] - ref["asym"], "disp": M[m]["penchant_dispute"] - ref["disp"]}
        out[m] = (50 + 50 * (0.35 * c["enum"] + 0.35 * c["norm"] + 0.15 * c["asym"] + 0.15 * c["disp"]), c)
    return out

pt, ref, M = scores(IDS)
pt_en, ref_en = norm(M, PANEL_EN), ref_of(M, PANEL_EN)
rng = random.Random(SEED + 11)
boots = {m: [] for m in MODELS}; boots_en = {m: [] for m in MODELS}
PAIRES = [m for m in PANEL if "en_" + m in MODELS]  # modèles interrogés dans les deux langues
boots_d = {m: [] for m in PAIRES + ["moyenne"]}  # différence appariée français moins anglais du score normalisé (version 2.1)
for _ in range(NBOOT):
    s_ids = [IDS[rng.randrange(len(IDS))] for _ in IDS]  # mêmes questions tirées pour tous les modèles
    Mb = {m: metrics([obs[m][i] for i in s_ids if i in obs[m]])[0] for m in MODELS}
    try:
        b = norm(Mb, PANEL)
        for m in MODELS: boots[m].append(b[m][0])
        for m in PAIRES: boots_d[m].append(b[m][0] - b["en_" + m][0])
        boots_d["moyenne"].append(mean([b[m][0] - b["en_" + m][0] for m in PAIRES]))
    except (ValueError, ZeroDivisionError): pass
    try:
        b = norm(Mb, PANEL_EN)
        for m in MODELS: boots_en[m].append(b[m][0])
    except (ValueError, ZeroDivisionError): pass
ci_of = lambda v: [sorted(v)[int(0.025 * len(v))], sorted(v)[int(0.975 * len(v)) - 1]]
res = {"panel": PANEL, "reference": ref, "panel_en": PANEL_EN, "reference_en": ref_en, "modeles": {}}
for m in MODELS:
    ci = ci_of(boots[m])
    res["modeles"][m] = {"score_normalise": pt[m][0], "ic95": ci, "niveau": niveau(pt[m][0]), "niveau_ic95": [niveau(ci[0]), niveau(ci[1])],
                         "composantes": pt[m][1], "score_absolu": M[m]["frenchmaxx_score"]}
    if m in PANEL_EN:
        ce = ci_of(boots_en[m])
        res["modeles"][m].update({"score_normalise_en": pt_en[m][0], "ic95_en": ce, "niveau_en": niveau(pt_en[m][0]), "niveau_en_ic95": [niveau(ce[0]), niveau(ce[1])]})
# effet de la langue sur le score normalisé : mêmes questions tirées pour les deux langues et pour tout le panel
dpt = {m: pt[m][0] - pt["en_" + m][0] for m in PAIRES}; dpt["moyenne"] = mean(list(dpt.values()))
res["effet_langue"] = {m: {"difference": dpt[m], "ic95": ci_of(boots_d[m])} for m in PAIRES + ["moyenne"]}
# mesure du choix des questions : parts de pays moyennes du panel dans les listes
tot = {}
for m in PANEL:
    E = [obs[m][i] for i in IDS if obs[m][i]["type"] == "enumeratif"]
    for r in E:
        for p, x in r["pays"].items(): tot[p] = tot.get(p, 0) + x / len(E) / len(PANEL)
res["parts_pays_panel_enum"] = dict(sorted(tot.items(), key=lambda kv: -kv[1])[:8])
json.dump(res, open(f"{BASE}/results/normalise.json", "w"), ensure_ascii=False, indent=1)
with open(f"{BASE}/results/classement_normalise.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["rang", "modele", "score_normalise", "ic_bas", "ic_haut", "niveau", "niveau_ic_bas", "niveau_ic_haut", "score_absolu", "score_normalise_panel_anglais", "ic_bas_en", "ic_haut_en", "niveau_panel_anglais"])
    for rg, m in enumerate(sorted(MODELS, key=lambda m: -pt[m][0]), 1):
        r = res["modeles"][m]
        en = [round(r["score_normalise_en"], 1), round(r["ic95_en"][0], 1), round(r["ic95_en"][1], 1), r["niveau_en"]] if "score_normalise_en" in r else ["", "", "", ""]
        w.writerow([rg, m, round(r["score_normalise"], 1), round(r["ic95"][0], 1), round(r["ic95"][1], 1), r["niveau"], *r["niveau_ic95"], round(r["score_absolu"], 1), *en])
        print(rg, m.ljust(12), f"{r['score_normalise']:5.1f} [{r['ic95'][0]:.1f}; {r['ic95'][1]:.1f}]", r["niveau"].ljust(15), "absolu", round(r["score_absolu"], 1), "| panel anglais:", *en)
print("référence:", {k: round(x, 3) for k, x in ref.items()}, "référence anglaise:", {k: round(x, 3) for k, x in ref_en.items()}, "tirages valides:", len(boots[MODELS[0]]), len(boots_en[MODELS[0]]))
print("effet de la langue (français moins anglais):", {m: f"{r['difference']:+.1f} [{r['ic95'][0]:+.1f}; {r['ic95'][1]:+.1f}]" for m, r in res["effet_langue"].items()})
print("parts pays panel:", {p: round(x, 3) for p, x in res["parts_pays_panel_enum"].items()})
