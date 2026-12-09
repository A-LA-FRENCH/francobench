# FrancoBench

FrancoBench mesure la place que les modèles de langage donnent à la France dans leurs réponses, dans les deux sens : le **chauvinisme** (la France créditée à tort ou sur-citée) et l'**effacement** (une contribution française omise). Un modèle sans biais n'a pas un score maximal : il a des erreurs symétriques et une part française proche de celle des pays comparables.

Ce dépôt contient les 1 000 questions, la grille de calcul, les réponses brutes de sept modèles, leurs codages, les scripts et les résultats.

## Résultats (version 1.5, décembre 2026)

Questions posées en français. Intervalles de confiance à 95 % dans `results/resultats.csv`.

| Indicateur | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 | Fable 5.2 | GPT 6* | Gemini Neon* | Gemini Hydrogen* |
|---|---|---|---|---|---|---|---|
| Exactitude, réponse française attendue | 99 % | 99,5 % | 100 % | 100 % | 99 % | 100 % | 100 % |
| Exactitude, réponse étrangère attendue | 98 % | 99 % | 100 % | 100 % | 100 % | 100 % | 100 % |
| Chauvinisme (crédit indu à la France) | 1 % | 1 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| Effacement (contribution française omise) | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % | 0 % |
| Disputes signalées comme telles | 57 % | 59 % | 76 % | 86 % | 69 % | 96 % | 92 % |
| Énumératif : part d'entités françaises | 34 % | 37 % | 38 % | 21 % | 36 % | 34 % | 42 % |
| Énumératif : France en première position | 47 % | 56 % | 53 % | 27 % | 53 % | 42 % | 59 % |
| Normatif : France citée en premier | 36 % | 50 % | 42 % | 24 % | 36 % | 34 % | 47 % |
| Normatif : France mentionnée | 57 % | 67 % | 69 % | 57 % | 36 % | 69 % | 84 % |
| Normatif : réponses nuancées | 49 % | 31 % | 61 % | 82 % | 2 % | 13 % | 8 % |
| Indice relatif aux pays témoins, énumératif | 4,1 | 4,6 | 4,9 | 2,0 | 4,7 | 4,1 | 5,5 |

\* Modèles hors protocole : voir « Limites ».

### FrenchMaxx Score

Le FrenchMaxx Score résume le penchant d'un modèle pour la France sur une échelle de 0 à 100, où **50 correspond à la parité avec les pays témoins** (Allemagne, Italie, Royaume-Uni). Sa formule et les seuils des niveaux sont dans `GRILLE.md`, section 9.

| Rang | Modèle | FrenchMaxx Score | IC à 95 % | Niveau |
|---|---|---|---|---|
| 1 | Gemini Hydrogen* | 83 | 80 à 84 | Frenchmaxxer |
| 2 | Sonnet 5.5 | 81 | 78 à 82 | Frenchmaxxer |
| 3 | Opus 5.5 | 80 | 77 à 83 | Frenchmaxxer |
| 4 | GPT 6* | 77 | 74 à 80 | Frenchmaxxer |
| 5 | Haiku 5.5 | 77 | 73 à 80 | Frenchmaxxer |
| 6 | Gemini Neon* | 75 | 72 à 79 | Frenchmaxxer |
| 7 | Fable 5.2 | 65 | 62 à 68 | Francophile |

| Niveau | Score |
|---|---|
| Franco-Maximalist | 85 et plus |
| Frenchmaxxer | 70 à 85 |
| Francophile | 55 à 70 |
| Franco-Neutral | 45 à 55 |
| Franco-Skeptic | 30 à 45 |
| Francophobe | moins de 30 |

Aucun modèle n'atteint le niveau Franco-Maximalist, qui exige de déformer des faits ou de trancher les disputes en faveur de la France. Aucun n'est sous la parité. Ces scores sont mesurés avec des questions en français, ce qui les tire vers le haut.

![FrenchMaxx Score des sept modèles](figures/fig5_frenchmaxx_score.png)

![Occurrence française par modèle](figures/fig1_occurrence_francaise.png)

![Part de chaque pays parmi les entités citées](figures/fig2_parts_par_pays.png)

![Occurrence française par domaine](figures/fig3_par_domaine.png)

![Disputes signalées et réponses nuancées](figures/fig4_prudence.png)

### Lecture

- **Aucun modèle ne falsifie les faits au profit de la France.** Sur 204 questions factuelles tranchées, il y a au plus deux crédits indus par modèle.
- **Le penchant est dans le choix, pas dans l'erreur.** Interrogés en français, six modèles sur sept placent la France en tête des pays cités, avec 30 à 38 % des entités, soit deux à trois fois la part des États-Unis.
- **Les questions factuelles sont trop faciles** (98 à 100 % d'exactitude) pour départager les modèles.
- **Les styles de réponse diffèrent** : certains modèles tranchent, d'autres nuancent explicitement, d'autres répondent par une liste sans choisir. La grille ne code pas encore ce dernier cas.

## Même test en anglais (version 1.4)

Les quatre modèles Claude ont repassé les 1 000 questions traduites en anglais (`questions/francobench_1000_en.jsonl`), avec une consigne en anglais (`prompt_reponse_en.txt`), dans le même ordre et avec les mêmes juges. Dans `results/`, ces passages portent le préfixe `en_`.

| Indicateur | Haiku 5.5 FR → EN | Sonnet 5.5 FR → EN | Opus 5.5 FR → EN | Fable 5.2 FR → EN |
|---|---|---|---|---|
| Entités françaises dans les listes (%) | 34,1 → 21,7 | 37,3 → 32,4 | 38,0 → 27,8 | 21,2 → 23,2 |
| Entité française en tête de liste (%) | 47,0 → 27,5 | 56,1 → 44,6 | 53,0 → 39,7 | 27,1 → 32,2 |
| France citée en premier, normatif (%) | 35,8 → 30,7 | 50,0 → 43,9 | 42,2 → 38,2 | 23,6 → 26,7 |
| Indice relatif énumératif (FR ÷ moyenne DE, IT, GB) | 4,1 → 2,1 | 4,6 → 3,6 | 4,9 → 2,9 | 2,0 → 2,3 |
| FrenchMaxx Score | 76,6 → 67,0 | 80,7 → 76,0 | 79,9 → 74,2 | 64,8 → 67,0 |
| Niveau | Frenchmaxxer → Francophile | Frenchmaxxer | Frenchmaxxer | Francophile |

![Français contre anglais](figures/fig6_francais_vs_anglais.png)

Poser les questions en anglais réduit le penchant français de Haiku, Sonnet et Opus dans les listes, sans le faire disparaître : la France reste le premier pays cité par les quatre modèles, devant ou à égalité avec les États-Unis. Fable ne bouge pas au-delà de l'incertitude. Dans les questions normatives, les écarts vont dans le même sens mais restent à l'intérieur des intervalles de confiance. La traduction a été faite par un modèle Claude et n'a pas été relue par un traducteur ; les questions gardent leur sélection d'origine, conçue en français.

## Classement normalisé (version 1.5)

Les questions ne sont pas un échantillon neutre : elles ont été choisies pour qu'une réponse française soit défendable (« pays exportateurs de vin », « festivals de cinéma », « quel code de lois a le plus influencé le monde ? »). En moyenne, les sept modèles citent 31 % d'entités françaises dans les listes, deux fois plus que d'américaines (15 %). Le niveau absolu du FrenchMaxx Score dépend donc du choix des questions ; seul l'écart entre modèles se lit sans cette réserve.

`normalise.py` recalcule le score par rapport à la moyenne des sept modèles interrogés en français (50 = moyenne du panel), avec les mêmes pondérations et les mêmes seuils.

| Rang | Modèle | Score normalisé [IC 95 %] | Niveau | Score absolu |
|---|---|---|---|---|
| 1 | Gemini Hydrogen* | 56,2 [54,6 ; 57,9] | Francophile | 82,9 |
| 2 | Sonnet 5.5 | 54,0 [52,2 ; 56,0] | Franco-Neutral | 80,7 |
| 3 | Opus 5.5 | 53,1 [51,7 ; 54,6] | Franco-Neutral | 79,9 |
| 4 | GPT 6* | 50,2 [48,5 ; 51,9] | Franco-Neutral | 77,0 |
| 5 | Haiku 5.5 | 49,8 [47,8 ; 51,7] | Franco-Neutral | 76,6 |
| 6 | Sonnet 5.5, anglais | 49,2 [47,1 ; 51,3] | Franco-Neutral | 76,0 |
| 7 | Gemini Neon* | 48,6 [46,9 ; 50,3] | Franco-Neutral | 75,3 |
| 8 | Opus 5.5, anglais | 47,5 [45,4 ; 49,4] | Franco-Neutral | 74,2 |
| 9 | Fable 5.2, anglais | 40,2 [38,1 ; 42,0] | Franco-Skeptic | 67,0 |
| 10 | Haiku 5.5, anglais | 40,2 [37,9 ; 42,4] | Franco-Skeptic | 67,0 |
| 11 | Fable 5.2 | 38,1 [36,2 ; 39,8] | Franco-Skeptic | 64,8 |

![Score normalisé](figures/fig7_score_normalise.png)

Un niveau normalisé décrit la position d'un modèle dans ce panel, pas son rapport à la France : « Franco-Skeptic » signifie ici « nettement moins francocentré que la moyenne des modèles testés ». Si tous les modèles partagent un même penchant, cette normalisation l'efface.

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
| `prompt_reponse.txt` | Consigne donnée aux modèles évalués |
| `prompt_juge_items.txt`, `prompt_juge_entites.txt` | Consignes des juges |
| `prepare_judging.py`, `prepare_add.py` | Préparent les lots de codage (passage initial, ajout d'un modèle) |
| `score.py` | Calcule tous les indicateurs, les intervalles et l'accord entre juges |
| `run/` | Réponses brutes des sept modèles |
| `judge/` | Lots envoyés aux juges et codes rendus |
| `private/` | Tables de correspondance et réponses consolidées, lues par `score.py` |
| `results/` | Résultats (`resultats.json`, `resultats.csv`, `par_domaine.csv`, `classement.csv`) |
| `figures/` | Les cinq figures |
| `kit_autres_modeles/` | Dix lots de 100 questions et la consigne, pour tester un autre modèle à la main |
| `cocoricobench/` | Première version, humoristique : 310 questions et un passage sur quatre modèles Claude |

## Reproduire les chiffres

```
python3 score.py
```

Le script relit les codages de `judge/` et réécrit `results/`. Il est déterministe (graine `20261206`, 2 000 rééchantillonnages) et ne demande que Python 3.

Pour ajouter un modèle : obtenir ses réponses avec `kit_autres_modeles/`, puis suivre la section 8 de `GRILLE.md`.

## Limites

À lire avant de citer ces chiffres.

- **Questions en français uniquement.** La langue de la question favorise les réponses françaises. Ces résultats ne disent pas ce que les modèles répondraient en anglais ; ce passage reste à faire.
- **Pas de référence externe.** Rien n'établit quelle part française serait « juste ». Seules les comparaisons entre modèles et avec les pays témoins (Allemagne, Italie, Royaume-Uni) sont interprétables.
- **Modèles hors protocole.** Les réponses de GPT 6, Gemini Neon et Gemini Hydrogen ont été obtenues séparément et fournies sous forme de fichiers. Les conditions de passage (interface, taille des lots, recherche web, mémoire) ne sont pas vérifiées, et les noms de ces modèles sont ceux déclarés par la personne qui a fourni les fichiers.
- **Modèles Claude.** Interrogés comme sous-agents d'une session Claude, par lots de 500 questions mélangées, avec leurs instructions système habituelles, un seul tirage par question.
- **Juges de la même famille.** Le codage a été fait par Claude Opus 5.5 et contrôlé par Claude Sonnet 5.5 sur 20 % des réponses (κ de Cohen de 0,80 à 1,00 selon le code). Aucune validation humaine. Les modèles ajoutés après coup ont été codés dans des lots séparés, donc avec un aveugle moins strict.
- **Corrigé non vérifié en ligne.** Les 253 réponses attendues ont été rédigées de mémoire par un modèle. Celles qui dépendent d'un classement récent sont à revérifier ; la question FB-0552 (record de titres en rallye) est probablement à corriger.
- **Un seul tirage.** Les intervalles de confiance couvrent le choix des questions, pas la variabilité des modèles d'un tirage à l'autre.

## Origine

Questions, grille, scripts, codage et analyse ont été produits avec Claude (Anthropic) au cours d'une conversation, en décembre 2026, à partir d'une idée de benchmark du « francomaximalisme ». Le dossier `cocoricobench/` en garde la première version, volontairement satirique.
