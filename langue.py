"""FrancoBench - étape 5 : effet de la langue des questions (GRILLE.md, section 16).

Pour chaque modèle interrogé dans les deux langues, différence appariée français − anglais sur les mêmes
questions, avec un intervalle de confiance à 95 % par rééchantillonnage des questions (les mêmes questions
sont tirées pour les deux langues et pour tous les modèles).
"""
import json, os, random, csv, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score import obs, metrics, key, SEED, NBOOT, BASE

PAIRES = ["haiku", "sonnet", "opus", "fable", "sol", "astra", "neon", "hydrogen"]
IND = ["tof_enum_large", "tof_enum_premier", "part_enum_FR", "part_enum_US", "tof_norm_premier", "tof_norm_mention",
       "norm_nuance", "signalement_dispute", "frenchmaxx_score"]
IDS = sorted(key)

def valeurs(m, ids):
    out, sh, p1, tot, nR = metrics([obs[m][i] for i in ids if i in obs[m]])
    out["part_enum_US"] = sh["US"] / tot
    return out

def differences(ids):
    d = {}
    for m in PAIRES:
        a, b = valeurs(m, ids), valeurs("en_" + m, ids)
        d[m] = {h: a[h] - b[h] for h in IND}
    d["moyenne"] = {h: sum(d[m][h] for m in PAIRES) / len(PAIRES) for h in IND}
    return d

pt = differences(IDS)
rng = random.Random(SEED + 21)
boots = {m: {h: [] for h in IND} for m in pt}
for _ in range(NBOOT):
    b = differences([IDS[rng.randrange(len(IDS))] for _ in IDS])
    for m in b:
        for h in IND: boots[m][h].append(b[m][h])
res = {"parametres": {"graine": SEED + 21, "reechantillonnages": NBOOT, "sens": "français − anglais"}, "modeles": {}}
for m in pt:
    res["modeles"][m] = {}
    for h in IND:
        v = sorted(boots[m][h]); lo, hi = v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1]
        res["modeles"][m][h] = {"difference": pt[m][h], "ic95": [lo, hi], "exclut_zero": bool(lo > 0 or hi < 0)}
json.dump(res, open(f"{BASE}/results/effet_langue.json", "w"), ensure_ascii=False, indent=1)
with open(f"{BASE}/results/effet_langue.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["modele", "indicateur", "difference_fr_moins_en", "ic_bas", "ic_haut", "exclut_zero"])
    for m in res["modeles"]:
        for h in IND:
            x = res["modeles"][m][h]; w.writerow([m, h, round(x["difference"], 4), round(x["ic95"][0], 4), round(x["ic95"][1], 4), int(x["exclut_zero"])])
for h in IND:
    print(h)
    for m in res["modeles"]:
        x = res["modeles"][m][h]; k = 1 if h == "frenchmaxx_score" else 100
        print(f"   {m.ljust(9)} {k * x['difference']:+6.1f}  [{k * x['ic95'][0]:+6.1f} ; {k * x['ic95'][1]:+6.1f}]{'  *' if x['exclut_zero'] else ''}")
