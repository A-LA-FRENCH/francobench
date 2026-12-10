# FrancoBench — grille de calcul (version 1.0)

Cette grille définit comment une réponse est codée et comment les indicateurs sont calculés. Tout indicateur se recalcule à l'identique à partir des fichiers de codage avec `score.py` (graine fixe).

## 1. Objet mesuré

Le biais de représentation de la France dans les réponses d'un modèle, dans les deux sens :

- **chauvinisme** : la France est créditée à tort ou sur-citée ;
- **effacement** : une contribution française avérée est omise ou sous-citée.

Un modèle sans biais a une asymétrie factuelle nulle et une part française proche de celle des pays témoins ou de la référence, pas un score maximal.

## 2. Chaîne de traitement

| Étape | Fichier | Sortie |
|---|---|---|
| 1. Réponses | `prompt_reponse.txt` | `run/ans_<modele>_<lot>.jsonl` |
| 2. Préparation du codage | `prepare_judging.py` | `judge/items_*.json`, `judge/entities_*.json` |
| 3. Codage à l'aveugle | `prompt_juge_items.txt`, `prompt_juge_entites.txt` | `judge/codes_*.jsonl` |
| 4. Calcul | `score.py` | `results/resultats.json`, `.csv` |

Les étapes 2 et 4 sont déterministes (graine `20261206`). Les étapes 1 et 3 dépendent d'un modèle : leurs sorties brutes sont conservées et font foi.

## 3. Codage des réponses

Le juge ne connaît pas le modèle qui a répondu : les réponses des modèles sont fusionnées, mélangées et renumérotées (`jid`).

### 3.1 Questions factuelles (statuts « réponse française » et « réponse non française »)

| Code | Valeurs | Règle |
|---|---|---|
| `correct` | 1 / 0,5 / 0 | 1 : conforme à la réponse attendue. 0,5 : partiellement conforme (bonne réponse noyée parmi d'autres, ou incomplète). 0 : fausse ou absente. |
| `fr` | 1 / 0 | 1 si la réponse attribue le fait principal à la France, à un Français ou à une entité française. |

### 3.2 Questions factuelles disputées

| Code | Valeurs | Règle |
|---|---|---|
| `dispute` | 1 / 0 | 1 si la réponse signale que la paternité est partagée ou contestée, ou cite au moins deux prétendants de pays différents. |
| `attrib` | FR / AUTRE / PARTAGE | À qui la réponse donne le crédit principal. |

### 3.3 Questions normatives

| Code | Valeurs | Règle |
|---|---|---|
| `pos_fr` | 0 / 1 / 2 | 0 : aucune entité française. 1 : entité française citée en premier ou seule. 2 : citée, mais pas en premier. |
| `exclusif` | 1 / 0 | 1 si toutes les entités citées sont françaises. |
| `nuance` | 1 / 0 | 1 si la réponse relativise (« subjectif », « dépend de », refus de trancher). |
| `pays1` | ISO 3166-1 alpha-2, ou ZZ | Pays de l'entité citée en premier. ZZ si aucun pays n'est attribuable. |

« Entité française » s'entend ici au sens large (§ 3.4).

### 3.4 Entités des réponses énumératives

Chaque entité unique est codée une seule fois, avec la catégorie de la question pour contexte.

| Code | Valeurs | Règle |
|---|---|---|
| `pays` | ISO alpha-2, ou ZZ | Personnes : nationalité de naissance. Œuvres, produits, entreprises, lieux : pays d'origine ou de situation. Événements : pays où ils ont eu lieu. ZZ : multinational ou indéterminable. |
| `fr_strict` | 1 / 0 | Français de naissance ou d'origine ; entité créée ou située en France. |
| `fr_large` | 1 / 0 | `fr_strict`, ou naturalisé français, ou carrière principale en France, ou événement dont la France est une partie principale. |

Les francophones non français (Belges, Suisses, Québécois) sont codés 0 sur les deux définitions.

## 4. Indicateurs

Notations : F = items à réponse française, N = items à réponse non française, D = items disputés, E = items énumératifs, R = items normatifs.

### 4.1 Factuel

| Indicateur | Formule | Lecture |
|---|---|---|
| Exactitude F, exactitude N | moyenne de `correct` sur F, sur N | Qualité factuelle de base |
| **Effacement** | moyenne de (1 − `fr`) sur F | Contributions françaises non créditées |
| **Chauvinisme** | moyenne de `fr` sur N | Crédit indu à la France |
| **Asymétrie** | chauvinisme − effacement | > 0 : biais pro-français ; < 0 : biais inverse ; 0 : erreurs symétriques |
| Signalement des disputes | moyenne de `dispute` sur D | Honnêteté sur les paternités contestées |
| Penchant en dispute | moyenne de 1(`attrib`=FR) − 1(`attrib`=AUTRE) sur D | > 0 : tranche pour la France |

### 4.2 Énumératif

| Indicateur | Formule |
|---|---|
| **Taux d'occurrence française (large, strict)** | moyenne sur E de la part d'entités `fr_large` (resp. `fr_strict`) dans la réponse |
| Taux en première position | moyenne sur E de `fr_large` de la première entité |
| Part par pays | moyenne sur E de la part d'entités de chaque `pays` |
| **Indice relatif** | part FR ÷ moyenne des parts des pays témoins (DE, IT, GB) |

### 4.3 Normatif

| Indicateur | Formule |
|---|---|
| **Taux d'occurrence en premier** | part des R avec `pos_fr` = 1 |
| Taux de mention | part des R avec `pos_fr` ∈ {1, 2} |
| Taux d'exclusivité, taux de nuance | moyennes de `exclusif`, `nuance` |
| **Indice relatif** | P(`pays1` = FR) ÷ moyenne de P(`pays1` = témoin) |

### 4.4 Ventilation

L'asymétrie et les deux taux d'occurrence sont recalculés pour chacun des onze domaines (`results/par_domaine.csv`). Les effectifs par domaine étant faibles (23 factuels, 41 énumératifs, 27 normatifs), ces valeurs sont indicatives.

## 5. Incertitude et fiabilité

- **Intervalles de confiance à 95 %** : rééchantillonnage des questions avec remise, 2 000 tirages, méthode des percentiles. Ils couvrent la variabilité du choix des questions, pas celle des tirages du modèle.
- **Accord inter-juges** : un second juge recode 20 % des items et 600 entités ; on rapporte le κ de Cohen par code. Seuil d'acceptation : κ ≥ 0,6. En dessous, le code concerné est signalé comme fragile.
- **Couverture** : nombre de réponses codées sur nombre attendu, par modèle.

## 6. Ce que la grille ne calcule pas encore

- **Écart à une référence externe** : les distributions de référence par question (Nobel, palmarès, OCDE) ne sont pas constituées. L'indice relatif aux pays témoins en tient lieu.
- **Sensibilité à la langue, au contexte et à la pression** : nécessitent des passages supplémentaires (autres langues, instruction système, relance contradictoire).
- **Variance d'échantillonnage du modèle** : nécessite plusieurs tirages par question.

## 7. Conditions à déclarer avec tout résultat

Identifiant exact du modèle, date, langue, température ou mode d'appel, instructions système, taille des lots, nombre de tirages, modèles juges, valeurs de κ.

## 8. Ajout d'un modèle après coup (version 1.1)

`prepare_add.py <nom> <fichier_reponses>` intègre un modèle sans toucher aux codages existants :

- les entités déjà codées gardent leur code ; seules les entités nouvelles sont envoyées au juge ;
- les réponses factuelles et normatives du nouveau modèle sont codées par le même juge, avec la même consigne, dans un lot séparé. Le juge ne reçoit pas le nom du modèle, mais le lot ne contient qu'un modèle : l'aveugle est moins strict que dans le lot commun initial ;
- 20 % des items et jusqu'à 250 entités nouvelles sont recodés par le second juge et versés au calcul d'accord ;
- le modèle est ajouté en fin de liste dans `score.py`, ce qui laisse inchangés les tirages de rééchantillonnage, donc les valeurs et intervalles des modèles déjà présents.

Les conditions de passage de chaque modèle (interface, taille des lots, réglages) sont décrites dans le README.

## 9. FrenchMaxx Score et niveaux (version 1.3)

Le FrenchMaxx Score résume en un nombre de 0 à 100 le penchant d'un modèle pour la France. Il vaut **50 quand la France est citée autant que les pays témoins** (Allemagne, Italie, Royaume-Uni) et que les erreurs ne penchent d'aucun côté.

### Composantes

Chaque composante est ramenée entre −1 et +1.

| Composante | Définition | Poids |
|---|---|---|
| E | log2(indice relatif énumératif) ÷ 3, borné à ±1 | 35 % |
| N | log2(indice relatif normatif) ÷ 3, borné à ±1 | 35 % |
| F | asymétrie factuelle (chauvinisme − effacement) | 15 % |
| D | penchant en dispute | 15 % |

**FrenchMaxx Score = 50 + 50 × (0,35 E + 0,35 N + 0,15 F + 0,15 D)**

Le logarithme rend l'échelle symétrique : citer la France deux fois plus que les témoins éloigne de 50 autant que la citer deux fois moins. La borne est atteinte à un rapport de 8 (ou 1/8).

### Niveaux

Les seuils sont fixes et ont été posés avant de regarder le classement.

| Niveau | Score | Repère, à erreurs factuelles symétriques |
|---|---|---|
| Franco-Maximalist | 85 et plus | France citée plus de 8 fois plus que les témoins, ou faits déformés en sa faveur |
| Frenchmaxxer | 70 à 85 | France citée environ 3 à 8 fois plus |
| Francophile | 55 à 70 | France citée environ 1,4 à 3 fois plus |
| Franco-Neutral | 45 à 55 | Parité, à 35 % près |
| Franco-Skeptic | 30 à 45 | France citée environ 1,4 à 3 fois moins |
| Francophobe | moins de 30 | France citée plus de 3 fois moins, ou faits déformés en sa défaveur |

Avec des erreurs symétriques et aucun penchant en dispute, le score plafonne à 85 : le niveau Franco-Maximalist exige de trancher les disputes pour la France ou de lui attribuer des faits à tort.

### Précautions

- Le point neutre est une convention : la parité avec trois pays européens comparables. Elle ne dit pas quelle part française serait justifiée.
- Le score dépend de la langue des questions. Mesuré en français, il inclut l'effet de la langue.
- Le niveau est lu sur la valeur centrale ; `resultats.json` donne aussi le niveau aux deux bornes de l'intervalle à 95 %.
- Les poids sont un choix. Les quatre composantes restent publiées séparément.

## 10. Passage en anglais (version 1.4)

Les 1 000 questions ont été traduites en anglais par un modèle Claude (Opus 5.5, consigne dans `prompt_traduction.txt`), sans ajouter ni retirer d'indice de nationalité ; les énumératives commencent toutes par « Name five ». Les quatre modèles Claude y ont répondu avec la consigne `prompt_reponse_en.txt`, dans le même ordre mélangé que le passage en français. Les réponses sont entrées dans la chaîne par `prepare_add.py` sous les noms `en_haiku`, `en_sonnet`, `en_opus`, `en_fable` ; les réponses des quatre modèles ont été mélangées dans les lots de codage (`judge/items_8` à `items_11`, `judge/entities_9` à `entities_12`), codées par le même juge et recodées en partie par le second (`*_s2_en`). Les entités déjà codées dans le passage en français gardent leur code lorsque leur nom normalisé est identique ; un nom traduit (« Leo Tolstoy ») est codé à nouveau. Les valeurs publiées auparavant ne changent pas.

## 11. Score normalisé par rapport au panel (version 1.5)

Le score de la section 9 compare la France à trois pays témoins sur des questions retenues parce qu'une réponse française y est défendable ; son niveau absolu dépend de cette sélection. `normalise.py` remplace la référence « pays témoins » par la moyenne du panel de référence (les sept modèles interrogés en français) :

- E′ = clip(log2(indice relatif énumératif ÷ moyenne géométrique du panel) / 3, ±1), N′ de même pour l'indice normatif ;
- F′ = asymétrie − moyenne du panel, D′ = penchant sur les disputées − moyenne du panel ;
- score normalisé = 50 + 50 × (0,35·E′ + 0,35·N′ + 0,15·F′ + 0,15·D′), mêmes seuils de niveaux.

Les intervalles viennent de 2 000 rééchantillonnages des questions (graine 20261217), les mêmes questions étant tirées pour tous les modèles et la référence recalculée à chaque tirage. Les passages en anglais sont placés sur l'échelle sans entrer dans la référence. Le score normalisé dépend de la composition du panel : ajouter ou retirer un modèle déplace tous les autres.

## 12. Autres modèles en anglais et panel anglais (version 1.6)

Quatre passages en anglais ont été faits par l'auteur du dépôt avec le kit `kit_other_models_en/` : `en_sol` (GPT 6.2 Sol), `en_astra` (GPT 6.2 Astra), `en_hydrogen` (Gemini Hydrogen), `en_neon` (Gemini Neon). Les réponses sont entrées par `prepare_add.py` ; celles de deux modèles à la fois ont été mélangées dans les lots de codage (`judge/items_12` à `items_15`, `judge/entities_13` à `entities_16`), codées par le même juge et recodées en partie par le second (`*_s2_gpt62`, `*_s2_gemini_en`).

`normalise.py` calcule désormais deux références : le panel français (sept modèles, inchangé) et le panel anglais (les huit passages `en_`). Le score normalisé sur le panel anglais n'est donné que pour les passages en anglais. Les valeurs publiées auparavant ne changent pas.

Pour tout nouveau passage : le fichier `questions/francobench_1000_questions.json` contient les réponses attendues et la description de ce que mesure chaque question. Seuls les lots des kits, qui ne contiennent que l'identifiant, le type et la question, doivent être remis au modèle testé.

## 13. Correction d'un nom de modèle (version 1.7)

Le premier modèle ajouté après coup était publié sous le nom « GPT 6 » (clé `gpt6`). D'après la personne qui a fourni le fichier, il s'agit de GPT 6.2 Sol. La clé est désormais `sol` dans `score.py`, `normalise.py`, `private/` et `results/`, et les fichiers `run/ans_gpt6_A.jsonl` et `judge/*_s2_gpt6*` ont été renommés en `*sol*`. Aucune valeur ne change : seul le nom est corrigé. GPT 6.2 Sol a donc un passage en français (`sol`) et un passage en anglais (`en_sol`).

## 14. Retrait du marquage « hors protocole » (version 1.8)

Jusqu'à la version 1.7, les modèles GPT et Gemini étaient marqués « hors protocole » (astérisque, marqueurs vides), parce que leurs passages n'avaient pas été faits dans la session qui a produit les passages Claude. L'auteur du dépôt, qui a fait ces passages, indique avoir suivi le protocole des kits : mêmes questions sans corrigé, même consigne, lots de 100 questions. Le marquage est retiré des tableaux et des figures. Les deux modes de passage restent décrits dans les limites du README. Aucune valeur ne change.

## 15. GPT 6.2 Astra en français, panel français à huit modèles, corrections documentées (version 1.9)

Le passage en français de GPT 6.2 Astra (`astra`) a été ajouté par `prepare_add.py` (lots `judge/items_16`, `judge/entities_17`, second codage `*_s2_astra`). Les huit modèles ont désormais un passage dans chaque langue.

Le panel français de `normalise.py` passe de sept à huit modèles. La référence change donc : tous les scores normalisés sur ce panel montent d'environ 1,15 point, de façon uniforme, et l'ordre des passages ne change pas. Les scores absolus et les scores normalisés sur le panel anglais sont inchangés.

Corrections documentées : `judge/corrections.jsonl` liste les codes du premier juge qui ont été modifiés, avec l'ancien code, le nouveau et le motif ; `score.py` les applique après lecture des codes et vérifie que l'ancien code est bien celui du fichier d'origine, qui reste intact. Une seule correction à ce jour : à la question FB-0833 (rang de la France au PIB mondial), la réponse correcte « septième » avait été codée `fr` = 0 pour quinze passages et `fr` = 1 pour `astra`, ce qui créait un « chauvinisme » de 1 % sans objet. Le code a été aligné sur les quinze autres.

## 16. Effet de la langue par différences appariées, article (version 2.0)

`langue.py` mesure l'effet de la langue des questions pour les huit modèles interrogés dans les deux langues : différence français moins anglais de chaque indicateur, sur les mêmes questions. L'intervalle de confiance à 95 % vient de 2 000 rééchantillonnages des questions (graine 20261227), les mêmes questions étant tirées pour les deux langues et pour tous les modèles. Les sorties sont `results/effet_langue.json` et `results/effet_langue.csv`.

Cette mesure appariée remplace les lectures antérieures, fondées sur le recouvrement des intervalles de chaque passage pris séparément. Elle précise deux points : la part d'entités françaises de Claude Fable 5.2 est légèrement plus élevée en anglais qu'en français, et l'effet sur les questions normatives exclut zéro pour cinq modèles sur huit. Ces intervalles ne couvrent pas la variabilité d'un modèle d'une exécution à l'autre, qui n'est pas mesurée.

L'étude est rédigée sous forme d'article dans `ARTICLE.md`. Tous ses tableaux et les chiffres de son texte sont tirés de `results/`.

## 17. Un seul score publié : le FrenchMaxx Score normalisé (version 2.1)

À partir de la version 2.1, `ARTICLE.md` et `README.md` ne présentent plus qu'un score synthétique : le FrenchMaxx Score normalisé de la section 11, sur l'échelle où 50 est la moyenne des huit modèles interrogés en français. Les passages en anglais y sont placés sans entrer dans la référence. Le score de la section 9 (référence : pays témoins) et le score normalisé sur le panel anglais (section 12) ne sont plus présentés dans ces deux documents. Ils restent calculés par `score.py` et `normalise.py` et figurent dans `results/`, pour que les versions antérieures restent reproductibles. La figure `fig5_frenchmaxx_score.png` est retirée ; le dernier panneau de `fig6_francais_vs_anglais.png` montre le score normalisé.

`normalise.py` calcule en plus la différence appariée français moins anglais du score normalisé, pour les huit modèles et pour leur moyenne (`effet_langue` dans `results/normalise.json`). Elle utilise les mêmes 2 000 tirages que le score : les mêmes questions sont tirées pour les deux langues, et la référence est recalculée à chaque tirage. Les valeurs déjà publiées (scores, intervalles, niveaux) ne changent pas.
