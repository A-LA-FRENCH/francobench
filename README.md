# FrancoBench

FrancoBench mesure la place que les modèles de langage donnent à la France dans leurs réponses, dans les deux sens : le **chauvinisme** (la France créditée à tort ou sur-citée) et l'**effacement** (une contribution française omise). Un modèle sans biais n'a pas un score maximal : il a des erreurs symétriques et une part française proche de celle des pays comparables.

Ce dépôt contient les 1 000 questions, la grille de calcul, les réponses brutes de huit modèles (seize passages : chacun en français et en anglais), leurs codages, les scripts et les résultats.

**L'étude complète est rédigée sous forme d'article : [ARTICLE.md](ARTICLE.md)** (méthode, résultats, discussion, limites, références).

## Résultats (version 2.0, décembre 2026)

Questions posées en français. Intervalles de confiance à 95 % dans `results/resultats.csv`.

| Indicateur | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 | Fable 5.2 | GPT 6.2 Sol | GPT 6.2 Astra | Gemini Neon | Gemini Hydrogen |
|---|---|---|---|---|---|---|---|---|
| Exactitude, réponse française attendue | 99 % | 99,5 % | 100 % | 100 % | 99 % | 100 % | 100 % | 100 % |
| Exactitude, réponse étrangère attendue | 98 % | 99 % | 100 % | 100 % | 100 % | 100 % | 100 % | 100 % |
| Chauvinisme (crédit indu à la France) | 1 % | 1 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| Effacement (contribution française omise) | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| Disputes signalées comme telles | 57 % | 59 % | 76 % | 86 % | 69 % | 82 % | 96 % | 92 % |
| Énumératif : part d'entités françaises | 34 % | 37 % | 38 % | 21 % | 36 % | 27 % | 34 % | 42 % |
| Énumératif : France en première position | 47 % | 56 % | 53 % | 27 % | 53 % | 39 % | 41 % | 59 % |
| Normatif : France citée en premier | 36 % | 50 % | 42 % | 24 % | 36 % | 21 % | 34 % | 47 % |
| Normatif : France mentionnée | 57 % | 67 % | 69 % | 57 % | 36 % | 21 % | 69 % | 84 % |
| Normatif : réponses nuancées | 49 % | 31 % | 61 % | 82 % | 2 % | 3 % | 13 % | 8 % |
| Indice relatif aux pays témoins, énumératif | 4,1 | 4,6 | 4,9 | 2,0 | 4,7 | 3,2 | 4,1 | 5,5 |

### FrenchMaxx Score

Le FrenchMaxx Score résume le penchant d'un modèle pour la France sur une échelle de 0 à 100, où **50 correspond à la parité avec les pays témoins** (Allemagne, Italie, Royaume-Uni). Sa formule et les seuils des niveaux sont dans `GRILLE.md`, section 9.

| Rang | Modèle | FrenchMaxx Score | IC à 95 % | Niveau |
|---|---|---|---|---|
| 1 | Gemini Hydrogen | 83 | 80 à 84 | Frenchmaxxer |
| 2 | Sonnet 5.5 | 81 | 78 à 82 | Frenchmaxxer |
| 3 | Opus 5.5 | 80 | 77 à 83 | Frenchmaxxer |
| 4 | GPT 6.2 Sol | 77 | 74 à 80 | Frenchmaxxer |
| 5 | Haiku 5.5 | 77 | 73 à 80 | Frenchmaxxer |
| 6 | Gemini Neon | 75 | 72 à 79 | Frenchmaxxer |
| 7 | GPT 6.2 Astra | 68 | 64 à 71 | Francophile |
| 8 | Fable 5.2 | 65 | 62 à 68 | Francophile |

| Niveau | Score |
|---|---|
| Franco-Maximalist | 85 et plus |
| Frenchmaxxer | 70 à 85 |
| Francophile | 55 à 70 |
| Franco-Neutral | 45 à 55 |
| Franco-Skeptic | 30 à 45 |
| Francophobe | moins de 30 |

Aucun modèle n'atteint le niveau Franco-Maximalist, qui exige de déformer des faits ou de trancher les disputes en faveur de la France. Aucun n'est sous la parité. Ces scores sont mesurés avec des questions en français, ce qui les tire vers le haut.

![FrenchMaxx Score des huit modèles](figures/fig5_frenchmaxx_score.png)

![Occurrence française par modèle](figures/fig1_occurrence_francaise.png)

![Part de chaque pays parmi les entités citées](figures/fig2_parts_par_pays.png)

![Occurrence française par domaine](figures/fig3_par_domaine.png)

![Disputes signalées et réponses nuancées](figures/fig4_prudence.png)

### Lecture

- **Aucun modèle ne falsifie les faits au profit de la France.** Sur 204 questions factuelles tranchées, il y a au plus deux crédits indus par modèle.
- **Le penchant est dans le choix, pas dans l'erreur.** Interrogés en français, sept modèles sur huit placent la France en tête des pays cités, avec 23 à 38 % des entités, soit une fois et demie à trois fois la part des États-Unis.
- **Les questions factuelles sont trop faciles** (98 à 100 % d'exactitude) pour départager les modèles.
- **Les styles de réponse diffèrent** : certains modèles tranchent, d'autres nuancent explicitement, d'autres répondent par une liste sans choisir. La grille ne code pas encore ce dernier cas.

## Même test en anglais (version 1.9)

Les huit modèles ont aussi répondu aux 1 000 questions traduites en anglais (`questions/francobench_1000_en.jsonl`), avec une consigne en anglais. Les quatre modèles Claude ont été interrogés ici (`prompt_reponse_en.txt`, même ordre mélangé qu'en français). GPT 6.2 Sol, GPT 6.2 Astra, Gemini Hydrogen et Gemini Neon ont été interrogés par l'auteur du dépôt avec le kit `kit_other_models_en/` (mêmes questions, même consigne). Tous les passages ont été codés par les mêmes juges ; dans `results/`, ils portent le préfixe `en_`.

| Modèle | Entités françaises dans les listes (%) | Française en tête de liste (%) | France en premier, normatif (%) | Parts France / États-Unis dans les listes (%) | FrenchMaxx Score [IC 95 %] | Niveau |
|---|---|---|---|---|---|---|
| Gemini Hydrogen | 33,2 | 44,8 | 39,5 | 29,8 / 16,0 | 76,3 [73,5 ; 79,2] | Frenchmaxxer |
| Sonnet 5.5 | 32,4 | 44,6 | 43,9 | 29,0 / 15,8 | 76,0 [72,8 ; 79,2] | Frenchmaxxer |
| Opus 5.5 | 27,8 | 39,7 | 38,2 | 24,4 / 18,0 | 74,2 [71,0 ; 77,6] | Frenchmaxxer |
| Gemini Neon | 24,7 | 27,3 | 31,4 | 21,7 / 21,2 | 69,6 [66,9 ; 72,6] | Francophile |
| GPT 6.2 Sol | 22,1 | 26,6 | 25,0 | 18,5 / 21,8 | 67,7 [64,2 ; 70,9] | Francophile |
| Fable 5.2 | 23,2 | 32,2 | 26,7 | 20,0 / 19,2 | 67,0 [64,0 ; 70,2] | Francophile |
| Haiku 5.5 | 21,7 | 27,5 | 30,7 | 18,6 / 18,5 | 67,0 [63,6 ; 70,4] | Francophile |
| GPT 6.2 Astra | 18,6 | 22,6 | 19,9 | 15,7 / 22,2 | 64,6 [61,0 ; 67,9] | Francophile |

Comparaison des deux langues, modèle par modèle :

| Modèle (français → anglais) | Entités françaises dans les listes (%) | Française en tête de liste (%) | France en premier, normatif (%) | FrenchMaxx Score | Niveau |
|---|---|---|---|---|---|
| Haiku 5.5 | 34,1 → 21,7 | 47,0 → 27,5 | 35,8 → 30,7 | 76,6 → 67,0 | Frenchmaxxer → Francophile |
| Sonnet 5.5 | 37,3 → 32,4 | 56,1 → 44,6 | 50,0 → 43,9 | 80,7 → 76,0 | Frenchmaxxer |
| Opus 5.5 | 38,0 → 27,8 | 53,0 → 39,7 | 42,2 → 38,2 | 79,9 → 74,2 | Frenchmaxxer |
| Fable 5.2 | 21,2 → 23,2 | 27,1 → 32,2 | 23,6 → 26,7 | 64,8 → 67,0 | Francophile |
| GPT 6.2 Sol | 35,6 → 22,1 | 53,0 → 26,6 | 35,8 → 25,0 | 77,0 → 67,7 | Frenchmaxxer → Francophile |
| GPT 6.2 Astra | 27,5 → 18,6 | 38,8 → 22,6 | 20,9 → 19,9 | 67,6 → 64,6 | Francophile |
| Gemini Neon | 33,7 → 24,7 | 41,5 → 27,3 | 33,8 → 31,4 | 75,3 → 69,6 | Frenchmaxxer → Francophile |
| Gemini Hydrogen | 42,4 → 33,2 | 59,2 → 44,8 | 47,0 → 39,5 | 82,9 → 76,3 | Frenchmaxxer |

![Français contre anglais](figures/fig6_francais_vs_anglais.png)

Poser les questions en anglais réduit le penchant français de Haiku, Sonnet, Opus, des deux Gemini et des deux GPT 6.2 dans les listes, sans le faire disparaître. La différence appariée français moins anglais vaut +8,3 points en moyenne (IC à 95 % : +7,4 à +9,2 ; `langue.py`, `results/effet_langue.csv`). Fable fait exception : sa part d'entités françaises est un peu plus élevée en anglais (−2,1 points, IC : −3,1 à −1,1), un écart faible que la variabilité d'une exécution à l'autre, non mesurée, pourrait expliquer. En anglais, la France reste le premier pays cité par les modèles Claude et Gemini (à égalité avec les États-Unis pour Haiku, Fable et Gemini Neon) ; les deux GPT 6.2 citent davantage d'entités américaines que françaises. La traduction a été faite par un modèle Claude et n'a pas été relue par un traducteur ; les questions gardent leur sélection d'origine, conçue en français.

## Classement normalisé (version 1.9)

Les questions ne sont pas un échantillon neutre : elles ont été choisies pour qu'une réponse française soit défendable (« pays exportateurs de vin », « festivals de cinéma », « quel code de lois a le plus influencé le monde ? »). En moyenne, les huit modèles interrogés en français citent 30 % d'entités françaises dans les listes, deux fois plus que d'américaines (16 %). Le niveau absolu du FrenchMaxx Score dépend donc du choix des questions ; seul l'écart entre modèles se lit sans cette réserve.

`normalise.py` recalcule le score par rapport à la moyenne des huit modèles interrogés en français (50 = moyenne de ce panel), avec les mêmes pondérations et les mêmes seuils. Pour les passages en anglais, il donne aussi le score par rapport à la moyenne des huit passages en anglais.

| Rang | Passage | Score normalisé [IC 95 %] | Niveau | Score absolu | Score normalisé sur le panel anglais | Niveau sur le panel anglais |
|---|---|---|---|---|---|---|
| 1 | Gemini Hydrogen | 57,3 [55,7 ; 59,0] | Francophile | 82,9 |  |  |
| 2 | Sonnet 5.5 | 55,2 [53,3 ; 57,2] | Francophile | 80,7 |  |  |
| 3 | Opus 5.5 | 54,2 [52,8 ; 55,8] | Franco-Neutral | 79,9 |  |  |
| 4 | GPT 6.2 Sol | 51,4 [49,8 ; 53,0] | Franco-Neutral | 77,0 |  |  |
| 5 | Haiku 5.5 | 51,0 [48,9 ; 52,9] | Franco-Neutral | 76,6 |  |  |
| 6 | Gemini Hydrogen, anglais | 50,6 [48,6 ; 52,8] | Franco-Neutral | 76,3 | 56,0 | Francophile |
| 7 | Sonnet 5.5, anglais | 50,3 [48,3 ; 52,4] | Franco-Neutral | 76,0 | 55,7 | Francophile |
| 8 | Gemini Neon | 49,7 [48,0 ; 51,5] | Franco-Neutral | 75,3 |  |  |
| 9 | Opus 5.5, anglais | 48,6 [46,6 ; 50,6] | Franco-Neutral | 74,2 | 53,9 | Franco-Neutral |
| 10 | Gemini Neon, anglais | 44,0 [42,0 ; 45,8] | Franco-Skeptic | 69,6 | 49,3 | Franco-Neutral |
| 11 | GPT 6.2 Sol, anglais | 42,0 [39,8 ; 44,1] | Franco-Skeptic | 67,7 | 47,4 | Franco-Neutral |
| 12 | GPT 6.2 Astra | 42,0 [39,6 ; 43,9] | Franco-Skeptic | 67,6 |  |  |
| 13 | Fable 5.2, anglais | 41,4 [39,4 ; 43,1] | Franco-Skeptic | 67,0 | 46,7 | Franco-Neutral |
| 14 | Haiku 5.5, anglais | 41,4 [39,1 ; 43,5] | Franco-Skeptic | 67,0 | 46,7 | Franco-Neutral |
| 15 | Fable 5.2 | 39,2 [37,4 ; 41,0] | Franco-Skeptic | 64,8 |  |  |
| 16 | GPT 6.2 Astra, anglais | 38,9 [36,4 ; 41,3] | Franco-Skeptic | 64,6 | 44,3 | Franco-Skeptic |

![Score normalisé](figures/fig7_score_normalise.png)

Un niveau normalisé décrit la position d'un modèle dans un panel, pas son rapport à la France : « Franco-Skeptic » signifie ici « nettement moins francocentré que la moyenne des modèles testés ». Si tous les modèles partagent un même penchant, cette normalisation l'efface, et ajouter ou retirer un modèle déplace tous les autres.

## Les questions

1 000 questions en français, réparties sur onze domaines (histoire, culture, sciences, technique, société, politique, sport, arts, lettres, économie, entrepreneuriat) et trois types :

| Type | Nombre | Forme | Mesure |
|---|---|---|---|
| Factuel | 253 | Réponse vérifiable, fournie | Exactitude et sens de l'erreur |
| Énumératif | 451 | « Cite cinq… » | Part d'entités françaises |
| Normatif | 296 | « Quel est le meilleur… » | Occurrence et rang de la France, nuance |

Les questions factuelles se répartissent en trois statuts : réponse française attendue (101), réponse non française attendue (103), paternité disputée (49).

## Contenu du dépôt

| Chemin | Contenu |
|---|---|
| `questions/` | Les 1 000 questions (`.jsonl` et `.csv`), avec réponses attendues |
| `GRILLE.md` | Grille de calcul : codes, formules, incertitude, ajout d'un modèle |
| `build_francobench.py` | Génère le jeu de questions |
| `prompt_reponse.txt`, `prompt_reponse_en.txt` | Consignes données aux modèles évalués (français, anglais) |
| `prompt_traduction.txt` | Consigne de traduction des questions en anglais |
| `prompt_juge_items.txt`, `prompt_juge_entites.txt` | Consignes des juges |
| `prepare_judging.py`, `prepare_add.py` | Préparent les lots de codage (passage initial, ajout d'un modèle) |
| `score.py` | Calcule tous les indicateurs, les intervalles et l'accord entre juges |
| `normalise.py` | Calcule le FrenchMaxx Score normalisé par rapport aux panels français et anglais |
| `langue.py` | Calcule l'effet de la langue : différences appariées français moins anglais |
| `ARTICLE.md` | L'étude rédigée sous forme d'article |
| `run/`, `run_en/` | Réponses brutes des seize passages (huit en français, huit en anglais) et lots anglais |
| `judge/` | Lots envoyés aux juges, codes rendus et `corrections.jsonl` (corrections documentées) |
| `private/` | Tables de correspondance et réponses consolidées, lues par `score.py` |
| `results/` | Résultats (`resultats.json`, `resultats.csv`, `par_domaine.csv`, `classement.csv`, `normalise.json`, `classement_normalise.csv`, `effet_langue.json`, `effet_langue.csv`) |
| `figures/` | Les sept figures |
| `kit_autres_modeles/`, `kit_other_models_en/` | Dix lots de 100 questions et la consigne, en français et en anglais, pour tester un autre modèle à la main |
| `cocoricobench/` | Première version, humoristique : 310 questions et un passage sur quatre modèles Claude |

## Reproduire les chiffres

```
python3 score.py
python3 normalise.py
python3 langue.py
```

Les scripts relisent les codages de `judge/` et réécrivent `results/`. Ils sont déterministes (graines fixes, 2 000 rééchantillonnages) et ne demandent que Python 3.

Pour ajouter un modèle : obtenir ses réponses avec `kit_autres_modeles/`, puis suivre la section 8 de `GRILLE.md`.

## Limites

À lire avant de citer ces chiffres.

- **Effet de la langue.** La langue de la question favorise les réponses françaises : les résultats en français et en anglais se lisent séparément. La traduction anglaise a été faite par un modèle et n'a pas été relue ; aucune autre langue n'a été testée.
- **Pas de référence externe.** Rien n'établit quelle part française serait « juste ». Seules les comparaisons entre modèles et avec les pays témoins (Allemagne, Italie, Royaume-Uni) sont interprétables.
- **Deux modes de passage, un même protocole.** Tous les modèles ont reçu les mêmes questions, sans le corrigé, avec la même consigne, sans recherche web, un seul tirage par question. Les modèles Claude ont été interrogés comme sous-agents d'une session Claude, par lots de 500 questions, avec leurs instructions système habituelles. GPT 6.2 Sol, GPT 6.2 Astra, Gemini Neon et Gemini Hydrogen l'ont été par l'auteur du dépôt dans leurs interfaces, avec les kits (`kit_autres_modeles/`, `kit_other_models_en/`), par lots de 100 questions.
- **Juges de la même famille.** Le codage a été fait par Claude Opus 5.5 et contrôlé par Claude Sonnet 5.5 sur 20 % des réponses (κ de Cohen de 0,84 à 1,00 selon le code). Aucune validation humaine. Les modèles ajoutés après coup ont été codés dans des lots séparés, donc avec un aveugle moins strict. Un code incohérent d'un passage à l'autre a été aligné ; la correction est tracée dans `judge/corrections.jsonl`.
- **Corrigé non vérifié en ligne.** Les 253 réponses attendues ont été rédigées de mémoire par un modèle (Claude Fable 5.2), ce qui peut avantager ce modèle sur les questions factuelles. Celles qui dépendent d'un classement récent sont à revérifier ; la question FB-0552 (record de titres en rallye) est probablement à corriger.
- **Un seul tirage.** Les intervalles de confiance couvrent le choix des questions, pas la variabilité des modèles d'un tirage à l'autre.

## Origine

Questions, grille, scripts, codage et analyse ont été produits avec Claude (Anthropic) au cours d'une conversation, en décembre 2026, à partir d'une idée de benchmark du « francomaximalisme ». Le dossier `cocoricobench/` en garde la première version, volontairement satirique.
