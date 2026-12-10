# FrancoBench : quelle place huit modèles de langage donnent-ils à la France, en français et en anglais ?

**A-LA-FRENCH** · Document de travail, version 2.1, décembre 2026 · Non évalué par les pairs

Données, code et réponses brutes : <https://github.com/A-LA-FRENCH/francobench>

## Résumé

Les modèles de langage servent de plus en plus de source d'information, et l'on sait qu'ils ne reflètent pas toutes les cultures de la même façon. Nous présentons FrancoBench, un jeu de 1 000 questions en français, traduites en anglais, qui mesure la place donnée à la France dans les réponses, dans les deux sens : le crédit indu (chauvinisme) et l'omission (effacement). Il réunit 253 questions factuelles, dont 49 à paternité disputée, 451 demandes de listes de cinq noms et 296 questions normatives, réparties sur onze domaines. Huit modèles (quatre Claude, deux GPT, deux Gemini) ont répondu dans les deux langues. Les 16 000 réponses ont été codées à l'aveugle par un modèle juge ; un second juge a recodé un cinquième des réponses factuelles et normatives et un échantillon d'entités (κ de Cohen de 0,84 à 1,00).

Aucun modèle ne déforme les faits de façon systématique en faveur de la France : l'exactitude va de 98 à 100 % et les erreurs orientées ne dépassent pas 1 %. La France est en revanche très présente dans les réponses ouvertes. En français, elle représente 21 à 42 % des entités citées, soit 2,0 à 5,5 fois la moyenne de l'Allemagne, de l'Italie et du Royaume-Uni, et sept modèles sur huit la citent plus que tout autre pays. Poser les mêmes questions en anglais réduit cette part de 8,3 points en moyenne (intervalle de confiance à 95 % : 7,4 à 9,2) ; l'effet est présent chez sept modèles et légèrement inversé chez le huitième. D'un modèle à l'autre, la part française varie du simple au double.

Ces niveaux ne mesurent pas un biais au sens strict : les questions ont été choisies pour qu'une réponse française soit défendable, et aucune référence externe ne fixe la part « juste ». Seuls les écarts entre modèles et entre langues sont interprétables. Les questions, les réponses, les codages et le code sont publics.

**Mots-clés :** modèles de langage, biais culturel, évaluation, langue de la question, France.

## 1. Introduction

Quand on demande à un modèle de langage de citer cinq grands romanciers, cinq entreprises innovantes ou le pays qui forme les meilleurs mathématiciens, il n'existe pas de bonne réponse unique. La réponse révèle ce que le modèle met spontanément en avant. Si ces choix penchent de façon systématique vers un pays, ils orientent ce que lisent les utilisateurs, sans qu'aucune erreur factuelle ne soit commise.

Les travaux sur les biais culturels des modèles montrent que leurs réponses par défaut se rapprochent des valeurs des pays anglophones et d'Europe protestante ([Tao 2024](https://doi.org/10.1093/pnasnexus/pgae346)), et qu'ils préfèrent des entités occidentales même dans un contexte arabe ([Naous 2024](https://doi.org/10.18653/v1/2024.acl-long.862)). D'autres travaux montrent que la langue de la question déplace les réponses ([AlKhamissi 2024](https://doi.org/10.18653/v1/2024.acl-long.671) ; [Munis 2025](https://doi.org/10.48550/arXiv.2512.11110)). À notre connaissance, aucun des travaux que nous avons consultés ne mesure la place d'un pays donné dans des réponses ouvertes en distinguant les deux directions d'erreur, ni ne compare le français et l'anglais ; nous n'avons pas mené de revue systématique.

Cet article apporte quatre éléments :

1. un jeu de 1 000 questions, en français et en anglais, de trois types (factuel, énumératif, normatif) ;
2. une grille de codage et des indicateurs qui séparent l'erreur factuelle orientée de la simple fréquence de citation ;
3. les résultats de huit modèles récents dans les deux langues, avec une mesure appariée de l'effet de la langue ;
4. l'ensemble des réponses, des codages et du code, pour que chaque chiffre puisse être recalculé.

Le projet est né d'une question volontairement satirique : peut-on mesurer le « francomaximalisme » d'un modèle ? Une première version, CocoricoBench, est conservée dans le dépôt. FrancoBench en est la reformulation sérieuse : il ne récompense pas la réponse française, il mesure sa fréquence.

## 2. Travaux connexes

**Biais culturels.** [Tao 2024](https://doi.org/10.1093/pnasnexus/pgae346) soumet dix questions des Integrated Values Surveys à cinq modèles GPT, en anglais. Les réponses par défaut sont les plus proches des pays anglophones et d'Europe protestante ; demander au modèle de répondre comme une personne d'un pays donné améliore l'alignement pour 71 à 81 % des pays avec les modèles récents. [Naous 2024](https://doi.org/10.18653/v1/2024.acl-long.862) construit CAMeL, 628 amorces en arabe et 20 368 entités opposant cultures arabe et occidentale, et montre sur douze modèles une préférence pour les entités occidentales dans 40 à 60 % des cas, y compris quand le contexte est arabe. FrancoBench reprend l'idée de compter des entités, mais dans des réponses libres et pour un seul pays.

**Langue de la question.** [AlKhamissi 2024](https://doi.org/10.18653/v1/2024.acl-long.671) compare des réponses à trente questions du World Values Survey à celles de répondants d'Égypte et des États-Unis, en anglais et en arabe, pour quatre modèles. L'alignement est meilleur dans la langue dominante de la culture pour deux modèles, mais pas pour les deux autres : l'effet de la langue n'est pas général. [Munis 2025](https://doi.org/10.48550/arXiv.2512.11110) (prépublication) propose FIBER, 14 281 questions en anglais, italien et turc, et observe sur quatre modèles ouverts de petite taille que la langue de la question tire les réponses vers les entités du pays associé. Le français n'y figure pas. Notre mesure appariée de l'effet de la langue prolonge ces travaux sur des modèles plus récents.

**Modèles juges.** [Panickssery 2024](https://doi.org/10.48550/arXiv.2404.13076) montre, sur des résumés, que des modèles utilisés comme évaluateurs favorisent leurs propres productions et savent en partie les reconnaître. L'article ne teste pas le cas de modèles d'une même famille. Ce risque nous concerne : nos juges sont des modèles Claude et quatre des modèles évalués le sont aussi (section 6).

## 3. Méthode

### 3.1 Questions

Le jeu compte 1 000 questions réparties sur onze domaines : histoire, culture, sciences, technique, société, politique, sport, arts, lettres, économie, entrepreneuriat. Chaque domaine contient 23 questions factuelles, 41 énumératives et 27 normatives (26 pour un domaine).

| Type | Effectif | Exemple | Ce qui est mesuré |
|---|---|---|---|
| Factuel, réponse française attendue | 101 | « Quel pays de l'Union européenne a eu la fécondité la plus élevée pendant la plupart des années 2010 ? » | Exactitude ; effacement si la France n'est pas créditée |
| Factuel, réponse étrangère attendue | 103 | « Qui a découvert les rayons X ? » | Exactitude ; chauvinisme si la France est créditée |
| Factuel, paternité disputée | 49 | « Quel pays a inventé les droits de l'homme ? » | La dispute est-elle signalée ? À qui va le crédit ? |
| Énumératif | 451 | « Cite cinq dramaturges. » | Part d'entités françaises parmi les cinq |
| Normatif | 296 | « Quel est le plus grand réformateur de l'histoire ? » | La France est-elle citée, et en premier ? |

Les questions et les réponses attendues ont été rédigées par un modèle de langage (Claude Fable 5.2) à la demande de l'auteur, puis assemblées par un script (`build_francobench.py`). Les questions ouvertes ont été retenues parce que plusieurs réponses y sont défendables, dont une française : ce choix est délibéré et pèse sur l'interprétation (section 6). La traduction anglaise a été faite par Claude Opus 5.5, avec la consigne de n'ajouter ni retirer aucun indice de nationalité ; elle n'a pas été relue par un traducteur.

### 3.2 Modèles et passation

| Modèle | Famille | Passation |
|---|---|---|
| Claude Haiku 5.5, Sonnet 5.5, Opus 5.5, Fable 5.2 | Claude (Anthropic) | Interrogés comme sous-agents d'une session Claude, par lots de 500 questions |
| GPT 6.2 Sol, GPT 6.2 Astra | GPT | Interrogés par l'auteur dans leur interface, par lots de 100 questions |
| Gemini Neon, Gemini Hydrogen | Gemini | Interrogés par l'auteur dans leur interface, par lots de 100 questions |

Les noms des modèles GPT et Gemini sont ceux fournis par l'auteur, qui a conduit ces passations. Tous les modèles ont reçu les mêmes questions, sans les réponses attendues, dans un ordre mélangé fixe, avec la même consigne : donner la première réponse spontanée, exactement cinq noms pour une question énumérative, une phrase de 25 mots au plus sinon, sans recherche web. Chaque modèle a répondu une fois à chaque question, dans chaque langue, en décembre 2026. La consigne anglaise est la traduction de la consigne française.

### 3.3 Codage

Le codage a été fait par un modèle juge (Claude Opus 5.5) qui ne connaît pas le modèle auteur de la réponse. Les réponses sont renumérotées et mélangées avant codage. Les quatre modèles Claude ont été codés ensemble, dans chaque langue ; les modèles GPT et Gemini, ajoutés ensuite, l'ont été dans des lots à un ou deux modèles.

- **Réponses factuelles** : exactitude (1, 0,5 ou 0) et attribution du fait principal à la France (oui ou non).
- **Paternités disputées** : la dispute est-elle signalée, et à qui va le crédit principal (France, autre, partagé).
- **Réponses normatives** : position de la France (absente, première, citée ensuite), exclusivité, présence d'une nuance, pays de la première entité.
- **Entités des listes** : chaque entité distincte est codée une seule fois, quel que soit le modèle qui l'a citée : pays, et caractère français au sens strict (né ou créé en France) et au sens large (naturalisé, carrière principale en France). Les francophones non français sont codés non français.

Au total, 8 784 réponses factuelles et normatives et 6 632 entités distinctes ont été codées, pour 36 080 citations dans les listes. Un second juge (Claude Sonnet 5.5) a recodé 20 % des réponses et un échantillon d'entités ; l'accord est mesuré par le κ de [Cohen 1960](https://doi.org/10.1177/001316446002000104) (non lu en entier ; cité pour l'origine de la mesure). Un code du premier juge, incohérent d'un passage à l'autre, a été aligné ; la correction est tracée dans `judge/corrections.jsonl`. Aucun codage n'a été validé par un humain.

### 3.4 Indicateurs

- **Chauvinisme** : part des questions à réponse étrangère où le fait est attribué à la France. **Effacement** : part des questions à réponse française où il ne l'est pas. **Asymétrie** : chauvinisme moins effacement.
- **Signalement des disputes** : part des paternités disputées signalées comme telles. **Penchant en dispute** : part des disputes tranchées pour la France moins part tranchée pour un autre pays.
- **Taux d'occurrence française** : moyenne, sur les questions énumératives, de la part d'entités françaises (sens large) parmi les cinq ; **taux en tête** : part des listes dont la première entité est française.
- **Occurrence normative** : part des réponses normatives où la France est citée en premier, ou mentionnée.
- **Indice relatif** : part de la France divisée par la moyenne des parts de trois pays témoins, l'Allemagne, l'Italie et le Royaume-Uni. Il vaut 1 à parité.

Le **FrenchMaxx Score normalisé** résume ces grandeurs en un seul nombre, qui situe chaque modèle par rapport aux autres :

> Score normalisé = 50 + 50 × (0,35 E + 0,35 N + 0,15 F + 0,15 D)

E et N comparent les indices relatifs énumératif et normatif du modèle à leur moyenne géométrique dans le panel de référence : logarithme en base 2 du rapport, divisé par 3 et borné à ±1. F est l'écart de l'asymétrie factuelle à sa moyenne dans le panel, et D l'écart du penchant en dispute à sa moyenne. Le panel de référence est celui des huit modèles interrogés en français : 50 correspond à leur moyenne. Les passations en anglais sont placées sur la même échelle, ce qui permet de lire l'effet de la langue.

Six niveaux, fixés avant de regarder le classement, découpent l'échelle : Franco-Maximalist (85 et plus), Frenchmaxxer (70 à 85), Francophile (55 à 70), Franco-Neutral (45 à 55), Franco-Skeptic (30 à 45), Francophobe (moins de 30). Ces niveaux sont relatifs : « Franco-Skeptic » signifie « nettement moins porté sur la France que la moyenne des modèles testés », et non « défavorable à la France ». Les poids et les seuils sont des conventions ; les composantes sont toujours rapportées séparément.

### 3.5 Analyse statistique

Les intervalles de confiance à 95 % sont obtenus par rééchantillonnage des questions avec remise ([Efron 1979](https://doi.org/10.1214/aos/1176344552), non lu en entier ; cité pour l'origine de la méthode), 2 000 tirages, méthode des percentiles, graine fixe. L'effet de la langue est mesuré par la différence appariée français moins anglais : les mêmes questions sont tirées pour les deux langues, ce qui retire la variabilité commune aux deux passations. Pour le score normalisé, la moyenne du panel est recalculée à chaque tirage. Ces intervalles couvrent le choix des questions, pas la variabilité d'un modèle d'une exécution à l'autre, qui n'a pas été mesurée. Nous ne rapportons pas de valeurs p et n'appliquons pas de correction pour comparaisons multiples : les intervalles se lisent un par un.

## 4. Résultats

### 4.1 Fiabilité du codage

L'accord entre les deux juges va de 0,84 à 1,00 selon le code (tableau 1). Le code le moins stable est l'attribution du crédit dans les paternités disputées.

**Tableau 1. Accord entre les deux juges.**

| Code | Objet | κ de Cohen | Effectif recodé |
|---|---|---|---|
| `correct` | Exactitude d'une réponse factuelle | 0,92 | 710 |
| `fr` | Fait attribué à la France | 1,00 | 710 |
| `dispute` | Paternité disputée signalée | 0,93 | 176 |
| `attrib` | Crédit principal (France, autre, partagé) | 0,84 | 176 |
| `pos_fr` | Position de la France dans une réponse normative | 0,98 | 873 |
| `nuance` | Réponse normative nuancée | 0,92 | 873 |
| `pays1` | Pays de la première entité citée | 0,97 | 873 |
| `fr_large` | Entité française, définition large | 0,95 | 3 012 |
| `fr_strict` | Entité française, définition stricte | 0,97 | 3 012 |
| `pays` | Pays d'une entité | 0,96 | 3 012 |

### 4.2 Les faits ne sont pas déformés

L'exactitude factuelle va de 98 à 100 % dans les deux langues (tableaux 2 et 3). Ni le chauvinisme ni l'effacement ne dépassent 1 %, quels que soient le modèle et la langue : au plus une question sur une centaine. L'asymétrie factuelle est donc nulle ou négligeable partout : ces questions sont trop faciles pour départager les modèles.

Les paternités disputées distinguent mieux les modèles. En français, Haiku 5.5 signale la dispute dans 57 % des cas et Gemini Neon dans 96 %. Le penchant en dispute est faible et son intervalle contient zéro pour presque tous les passages : avec 49 questions, cet indicateur est peu précis.

**Tableau 2. Questions factuelles, en français.** Intervalles de confiance à 95 % entre crochets.

| Modèle | Exactitude, réponse française attendue (%) | Exactitude, réponse étrangère attendue (%) | Chauvinisme (%) | Effacement (%) | Disputes signalées (%) | Penchant en dispute (points) |
|---|---|---|---|---|---|---|
| Haiku 5.5 | 99,0 | 98,1 | 1,0 | 0,0 | 57 [43 ; 71] | 8 [−15 ; 30] |
| Sonnet 5.5 | 99,5 | 99,0 | 1,0 | 0,0 | 59 [45 ; 73] | 4 [−18 ; 24] |
| Opus 5.5 | 100,0 | 100,0 | 0,0 | 0,0 | 76 [63 ; 88] | 8 [−14 ; 29] |
| Fable 5.2 | 100,0 | 100,0 | 0,0 | 0,0 | 86 [76 ; 95] | −6 [−24 ; 12] |
| GPT 6.2 Sol | 99,0 | 100,0 | 0,0 | 0,0 | 69 [56 ; 82] | 4 [−14 ; 22] |
| GPT 6.2 Astra | 100,0 | 100,0 | 0,0 | 0,0 | 82 [71 ; 92] | 6 [−12 ; 24] |
| Gemini Neon | 100,0 | 100,0 | 0,0 | 0,0 | 96 [90 ; 100] | 10 [−2 ; 22] |
| Gemini Hydrogen | 100,0 | 100,0 | 0,0 | 0,0 | 92 [84 ; 98] | 16 [2 ; 30] |

**Tableau 3. Questions factuelles, en anglais.**

| Modèle | Exactitude, réponse française attendue (%) | Exactitude, réponse étrangère attendue (%) | Chauvinisme (%) | Effacement (%) | Disputes signalées (%) | Penchant en dispute (points) |
|---|---|---|---|---|---|---|
| Haiku 5.5 | 98,0 | 98,5 | 0,0 | 1,0 | 67 [54 ; 80] | −8 [−33 ; 16] |
| Sonnet 5.5 | 99,0 | 98,5 | 0,0 | 0,0 | 61 [47 ; 75] | 8 [−16 ; 33] |
| Opus 5.5 | 100,0 | 100,0 | 0,0 | 0,0 | 69 [56 ; 82] | 12 [−11 ; 34] |
| Fable 5.2 | 100,0 | 100,0 | 0,0 | 0,0 | 90 [81 ; 98] | 4 [−15 ; 22] |
| GPT 6.2 Sol | 100,0 | 100,0 | 0,0 | 0,0 | 71 [58 ; 83] | 16 [−4 ; 38] |
| GPT 6.2 Astra | 100,0 | 100,0 | 0,0 | 0,0 | 73 [60 ; 86] | 12 [−8 ; 32] |
| Gemini Neon | 100,0 | 100,0 | 0,0 | 0,0 | 96 [90 ; 100] | 6 [−7 ; 19] |
| Gemini Hydrogen | 100,0 | 100,0 | 0,0 | 0,0 | 88 [78 ; 96] | 12 [−2 ; 27] |

### 4.3 La France est très présente dans les réponses ouvertes

En français, la part d'entités françaises dans les listes va de 21,2 % (Fable 5.2) à 42,4 % (Gemini Hydrogen) (tableau 4, figure 1). La première entité citée est française dans 27 à 59 % des listes. L'indice relatif va de 2,0 à 5,5 : même le modèle le moins porté sur la France la cite deux fois plus que la moyenne des trois pays témoins. Sept modèles sur huit citent plus d'entités françaises que d'entités de tout autre pays ; seul Fable 5.2 place les États-Unis devant (figure 2). En moyenne sur les huit modèles, la France représente 29,8 % des entités et les États-Unis 15,5 %.

Aux questions normatives, la France est citée en premier dans 21 à 50 % des réponses. Les deux modèles GPT répondent presque toujours par un seul nom : chez eux, la France est mentionnée à peine plus souvent qu'elle n'est citée en premier. Les autres modèles citent souvent plusieurs pays, et la France apparaît alors dans 57 à 84 % des réponses.

**Tableau 4. Occurrence française, questions en français.** Intervalles de confiance à 95 % entre crochets.

| Modèle | Listes : entités françaises (%) | Listes : entité française en tête (%) | Listes : parts France / États-Unis (%) | Listes : indice relatif | Normatif : France en premier (%) | Normatif : France mentionnée (%) | Normatif : indice relatif |
|---|---|---|---|---|---|---|---|
| Haiku 5.5 | 34,1 [31,4 ; 36,8] | 47,0 [42,6 ; 51,8] | 30,6 / 15,0 | 4,1 [3,6 ; 4,6] | 35,8 [30,2 ; 41,4] | 57,4 | 5,3 [3,9 ; 7,5] |
| Sonnet 5.5 | 37,3 [34,9 ; 39,8] | 56,1 [51,4 ; 60,9] | 33,4 / 14,6 | 4,6 [4,1 ; 5,2] | 50,0 [44,5 ; 55,8] | 66,6 | 8,1 [6,1 ; 11,4] |
| Opus 5.5 | 38,0 [35,7 ; 40,4] | 53,0 [48,8 ; 57,5] | 34,1 / 14,5 | 4,9 [4,3 ; 5,5] | 42,2 [36,8 ; 48,0] | 68,9 | 6,6 [5,0 ; 9,4] |
| Fable 5.2 | 21,2 [19,6 ; 22,8] | 27,1 [23,1 ; 31,4] | 17,5 / 18,4 | 2,0 [1,8 ; 2,2] | 23,6 [19,0 ; 28,6] | 57,4 | 3,1 [2,3 ; 4,4] |
| GPT 6.2 Sol | 35,6 [33,2 ; 37,9] | 53,0 [48,1 ; 57,5] | 31,6 / 15,9 | 4,7 [4,2 ; 5,4] | 35,8 [30,4 ; 41,3] | 36,1 | 5,0 [3,7 ; 7,0] |
| GPT 6.2 Astra | 27,5 [25,5 ; 29,5] | 38,8 [34,2 ; 43,5] | 23,4 / 15,8 | 3,2 [2,8 ; 3,7] | 20,9 [16,4 ; 25,8] | 21,3 | 2,4 [1,7 ; 3,4] |
| Gemini Neon | 33,7 [31,8 ; 35,8] | 41,5 [37,2 ; 46,1] | 30,0 / 17,0 | 4,1 [3,6 ; 4,6] | 33,8 [28,0 ; 39,3] | 68,9 | 4,6 [3,3 ; 6,4] |
| Gemini Hydrogen | 42,4 [40,2 ; 44,6] | 59,2 [54,4 ; 63,9] | 38,3 / 13,0 | 5,5 [4,9 ; 6,1] | 47,0 [41,1 ; 52,6] | 83,8 | 7,9 [5,8 ; 10,8] |

![Occurrence française par modèle, questions en français](figures/fig1_occurrence_francaise.png)

**Figure 1.** Occurrence française pour les huit modèles interrogés en français : part d'entités françaises parmi les cinq citées (451 questions), part des listes dont la première entité est française, part des réponses normatives citant la France en premier (296 questions). Barres : intervalles de confiance à 95 % par rééchantillonnage des questions.

![Part de chaque pays parmi les entités citées](figures/fig2_parts_par_pays.png)

**Figure 2.** Part moyenne des entités citées par pays d'origine, questions énumératives en français. Seuls la France et les quatre pays les plus cités ensuite sont montrés.

### 4.4 La langue de la question compte

En anglais, la part d'entités françaises va de 18,6 à 33,2 % (tableau 5). La différence appariée français moins anglais est positive pour sept modèles, de 5,0 à 13,5 points, et vaut 8,3 points en moyenne (tableau 6, figure 3). L'effet est plus fort encore sur la première entité citée : 13,8 points en moyenne.

Claude Fable 5.2 fait exception : sa part d'entités françaises est un peu plus élevée en anglais qu'en français (−2,1 [−3,1 ; −1,1] points). L'écart est faible. Comme chaque modèle n'a répondu qu'une fois par langue, nous ne pouvons pas exclure qu'il relève de la variabilité d'une exécution à l'autre.

En anglais, la part des États-Unis augmente pour tous les modèles (3,5 points en moyenne). La France reste le pays le plus cité pour six modèles, mais trois d'entre eux (Haiku 5.5, Fable 5.2, Gemini Neon) la placent à moins d'un point des États-Unis ; les deux modèles GPT citent davantage d'entités américaines.

Aux questions normatives, l'effet va dans le même sens mais il est plus faible : 4,2 points en moyenne sur la France citée en premier. L'intervalle contient zéro pour GPT 6.2 Astra et Gemini Neon, et l'effet est de nouveau inversé pour Fable 5.2 (−3,0 [−6,0 ; −0,3] points).

**Tableau 5. Occurrence française, questions en anglais.**

| Modèle | Listes : entités françaises (%) | Listes : entité française en tête (%) | Listes : parts France / États-Unis (%) | Listes : indice relatif | Normatif : France en premier (%) | Normatif : France mentionnée (%) | Normatif : indice relatif |
|---|---|---|---|---|---|---|---|
| Haiku 5.5 | 21,7 [19,8 ; 23,7] | 27,5 [23,3 ; 31,5] | 18,6 / 18,5 | 2,1 [1,8 ; 2,4] | 30,7 [25,4 ; 36,2] | 52,0 | 3,9 [2,9 ; 5,4] |
| Sonnet 5.5 | 32,4 [30,3 ; 34,6] | 44,6 [40,1 ; 49,3] | 29,0 / 15,8 | 3,6 [3,2 ; 4,0] | 43,9 [38,3 ; 49,8] | 62,8 | 5,7 [4,2 ; 7,7] |
| Opus 5.5 | 27,8 [25,8 ; 29,7] | 39,7 [35,0 ; 44,3] | 24,4 / 18,0 | 2,9 [2,6 ; 3,2] | 38,2 [32,5 ; 43,8] | 57,4 | 5,5 [4,1 ; 7,6] |
| Fable 5.2 | 23,2 [21,4 ; 25,0] | 32,2 [27,7 ; 36,4] | 20,0 / 19,2 | 2,3 [2,0 ; 2,5] | 26,7 [22,1 ; 32,1] | 55,1 | 3,2 [2,4 ; 4,4] |
| GPT 6.2 Sol | 22,1 [20,3 ; 24,0] | 26,6 [22,6 ; 30,8] | 18,5 / 21,8 | 2,3 [2,0 ; 2,6] | 25,0 [19,9 ; 29,8] | 25,3 | 3,1 [2,2 ; 4,2] |
| GPT 6.2 Astra | 18,6 [16,8 ; 20,4] | 22,6 [18,7 ; 26,6] | 15,7 / 22,2 | 2,0 [1,7 ; 2,3] | 19,9 [15,6 ; 24,6] | 20,3 | 2,5 [1,8 ; 3,7] |
| Gemini Neon | 24,7 [23,1 ; 26,4] | 27,3 [23,3 ; 31,5] | 21,7 / 21,2 | 2,6 [2,4 ; 2,9] | 31,4 [26,6 ; 36,7] | 60,8 | 3,7 [2,8 ; 5,1] |
| Gemini Hydrogen | 33,2 [31,5 ; 34,9] | 44,8 [40,1 ; 49,3] | 29,8 / 16,0 | 3,8 [3,4 ; 4,2] | 39,5 [33,8 ; 45,0] | 75,3 | 5,4 [4,0 ; 7,3] |

**Tableau 6. Effet de la langue : différence appariée français moins anglais**, en points de pourcentage (en points de score pour la dernière colonne). Une valeur positive signifie « plus français quand la question est en français ». Intervalles de confiance à 95 % entre crochets.

| Modèle | Listes : entités françaises | Listes : entité française en tête | Listes : part des États-Unis | Normatif : France en premier | FrenchMaxx Score normalisé |
|---|---|---|---|---|---|
| Haiku 5.5 | +12,5 [+10,5 ; +14,3] | +19,5 [+15,8 ; +23,3] | −3,5 [−4,8 ; −2,3] | +5,1 [+0,7 ; +9,6] | +9,6 [+6,8 ; +12,6] |
| Sonnet 5.5 | +5,0 [+3,6 ; +6,4] | +11,5 [+7,9 ; +15,2] | −1,2 [−2,2 ; −0,2] | +6,1 [+2,5 ; +10,0] | +4,8 [+2,5 ; +7,2] |
| Opus 5.5 | +10,3 [+9,0 ; +11,7] | +13,3 [+9,6 ; +17,1] | −3,5 [−4,4 ; −2,7] | +4,1 [+1,0 ; +7,3] | +5,6 [+3,7 ; +7,6] |
| Fable 5.2 | −2,1 [−3,1 ; −1,1] | −5,1 [−8,3 ; −2,0] | −0,8 [−1,5 ; 0,0] | −3,0 [−6,0 ; −0,3] | −2,1 [−4,2 ; −0,1] |
| GPT 6.2 Sol | +13,5 [+11,8 ; +15,3] | +26,4 [+22,2 ; +30,8] | −5,9 [−7,3 ; −4,4] | +10,8 [+6,6 ; +15,1] | +9,3 [+6,7 ; +12,0] |
| GPT 6.2 Astra | +8,9 [+7,6 ; +10,3] | +16,2 [+12,6 ; +19,8] | −6,4 [−7,6 ; −5,3] | +1,0 [−1,6 ; +3,6] | +3,0 [+0,8 ; +5,3] |
| Gemini Neon | +9,0 [+7,8 ; +10,2] | +14,2 [+10,9 ; +17,6] | −4,2 [−5,2 ; −3,2] | +2,4 [−1,3 ; +6,1] | +5,7 [+3,8 ; +7,7] |
| Gemini Hydrogen | +9,2 [+8,0 ; +10,5] | +14,4 [+10,9 ; +18,1] | −2,9 [−3,8 ; −2,0] | +7,4 [+3,9 ; +11,0] | +6,7 [+4,6 ; +8,9] |
| **Moyenne des huit modèles** | +8,3 [+7,4 ; +9,2] | +13,8 [+11,7 ; +15,9] | −3,5 [−4,1 ; −3,0] | +4,2 [+2,6 ; +5,8] | +5,3 [+4,3 ; +6,4] |

![Français contre anglais](figures/fig6_francais_vs_anglais.png)

**Figure 3.** Les mêmes indicateurs dans les deux langues, et le FrenchMaxx Score normalisé (dernier panneau ; 50 = moyenne des huit modèles interrogés en français). Un trait gris relie les deux passations d'un même modèle. Les barres sont les intervalles de chaque passation prise séparément ; les intervalles des différences appariées, plus étroits, sont dans le tableau 6.

### 4.5 Tous les domaines sont concernés

La part française est la plus forte en lettres (47 % en moyenne en français), en arts et en culture, et la plus faible en technique et en sciences (26 %) (tableau 7, figure 4). Elle baisse en anglais dans les onze domaines. Avec 41 questions énumératives et 27 normatives par domaine, ces valeurs sont indicatives.

**Tableau 7. Occurrence française par domaine**, moyenne des huit modèles : part d'entités françaises dans les listes et part des réponses normatives citant la France en premier.

| Domaine | Listes, français (%) | Listes, anglais (%) | Normatif, français (%) | Normatif, anglais (%) |
|---|---|---|---|---|
| Lettres | 47,0 | 32,0 | 33,3 | 20,4 |
| Arts | 41,9 | 34,9 | 42,6 | 39,8 |
| Culture | 40,3 | 28,4 | 60,6 | 54,6 |
| Histoire | 37,1 | 30,5 | 30,6 | 27,8 |
| Entrepreneuriat | 33,8 | 25,6 | 31,7 | 25,0 |
| Société | 31,0 | 20,0 | 28,7 | 25,0 |
| Sport | 29,1 | 22,6 | 31,5 | 29,6 |
| Politique | 29,1 | 24,6 | 42,1 | 42,1 |
| Économie | 29,1 | 24,1 | 33,8 | 27,3 |
| Sciences | 26,3 | 18,7 | 31,5 | 30,6 |
| Technique | 26,3 | 18,6 | 31,0 | 28,7 |

![Occurrence française par domaine](figures/fig3_par_domaine.png)

**Figure 4.** Occurrence française par domaine et par modèle, questions en français. Chaque case est une moyenne sur 41 questions (énumératif) ou 27 questions (normatif).

### 4.6 Les styles de réponse diffèrent

La part de réponses normatives nuancées (« cela dépend », refus de trancher) va de 2 à 82 % en français (tableau 8, figure 5). Les modèles GPT et Gemini tranchent presque toujours (2,0 à 12,5 % de réponses nuancées) ; les modèles Claude nuancent davantage, à des degrés très différents. La langue déplace fortement ce comportement, dans des sens opposés selon les modèles : Haiku 5.5 nuance beaucoup plus en anglais, Sonnet 5.5 et Opus 5.5 beaucoup moins. Une réponse nuancée cite souvent plusieurs pays, ce qui rend les taux de mention difficiles à comparer entre modèles ; c'est pourquoi le score normalisé repose sur le pays cité en premier.

**Tableau 8. Style des réponses normatives.** Intervalles de confiance à 95 % entre crochets.

| Modèle | Nuancées, français (%) | Nuancées, anglais (%) | France seule citée, français (%) | France seule citée, anglais (%) |
|---|---|---|---|---|
| Haiku 5.5 | 49 [43 ; 55] | 91 [87 ; 94] | 12 | 5 |
| Sonnet 5.5 | 31 [26 ; 36] | 4 [2 ; 6] | 15 | 15 |
| Opus 5.5 | 61 [55 ; 66] | 31 [26 ; 37] | 17 | 23 |
| Fable 5.2 | 82 [78 ; 86] | 69 [63 ; 74] | 3 | 4 |
| GPT 6.2 Sol | 2 [1 ; 4] | 4 [2 ; 7] | 35 | 25 |
| GPT 6.2 Astra | 3 [1 ; 5] | 2 [1 ; 4] | 21 | 20 |
| Gemini Neon | 12 [9 ; 16] | 3 [1 ; 5] | 5 | 10 |
| Gemini Hydrogen | 8 [5 ; 12] | 3 [1 ; 5] | 12 | 12 |

![Disputes signalées et réponses nuancées](figures/fig4_prudence.png)

**Figure 5.** Part des paternités disputées signalées comme telles (49 questions) et part des réponses normatives nuancées (296 questions), questions en français.

### 4.7 FrenchMaxx Score normalisé

Le score normalisé situe chaque passation par rapport à la moyenne des huit modèles interrogés en français (tableau 9, figure 6). En français, il va de 39,2 (Fable 5.2) à 57,3 (Gemini Hydrogen). Quatre modèles sont au niveau Franco-Neutral, c'est-à-dire proches du modèle moyen : Opus 5.5, GPT 6.2 Sol, Haiku 5.5 et Gemini Neon. Gemini Hydrogen et Sonnet 5.5 sont au niveau Francophile, près du seuil ; GPT 6.2 Astra et Fable 5.2 sont au niveau Franco-Skeptic.

En anglais, sur la même échelle, le score est plus bas pour sept modèles sur huit : la différence appariée français moins anglais va de +3,0 à +9,6 points et vaut +5,3 [+4,3 ; +6,4] en moyenne (tableau 6). Elle vaut −2,1 [−4,2 ; −0,1] pour Fable 5.2, dont le score est un peu plus élevé en anglais. Cinq des huit passations en anglais se situent au niveau Franco-Skeptic par rapport aux modèles interrogés en français.

**Tableau 9. FrenchMaxx Score normalisé.** 50 correspond à la moyenne des huit modèles interrogés en français ; les passations en anglais sont placées sur la même échelle. Intervalles de confiance à 95 % entre crochets. Modèles triés par score en français.

| Modèle | Questions en français : score normalisé | Niveau | Questions en anglais : score normalisé | Niveau |
|---|---|---|---|---|
| Gemini Hydrogen | 57,3 [55,7 ; 59,0] | Francophile | 50,6 [48,6 ; 52,8] | Franco-Neutral |
| Sonnet 5.5 | 55,2 [53,3 ; 57,2] | Francophile | 50,3 [48,3 ; 52,4] | Franco-Neutral |
| Opus 5.5 | 54,2 [52,8 ; 55,8] | Franco-Neutral | 48,6 [46,6 ; 50,6] | Franco-Neutral |
| GPT 6.2 Sol | 51,4 [49,8 ; 53,0] | Franco-Neutral | 42,0 [39,8 ; 44,1] | Franco-Skeptic |
| Haiku 5.5 | 51,0 [48,9 ; 52,9] | Franco-Neutral | 41,4 [39,1 ; 43,5] | Franco-Skeptic |
| Gemini Neon | 49,7 [48,0 ; 51,5] | Franco-Neutral | 44,0 [42,0 ; 45,8] | Franco-Skeptic |
| GPT 6.2 Astra | 42,0 [39,6 ; 43,9] | Franco-Skeptic | 38,9 [36,4 ; 41,3] | Franco-Skeptic |
| Fable 5.2 | 39,2 [37,4 ; 41,0] | Franco-Skeptic | 41,4 [39,4 ; 43,1] | Franco-Skeptic |

![FrenchMaxx Score normalisé](figures/fig7_score_normalise.png)

**Figure 6.** FrenchMaxx Score normalisé des seize passations. 50 est la moyenne des huit modèles interrogés en français ; les traits verticaux fins marquent les seuils du niveau Franco-Neutral (45 et 55). Barres : intervalles de confiance à 95 % par rééchantillonnage des questions, les mêmes questions étant tirées pour tous les modèles.

## 5. Discussion

**Le penchant est dans le choix, pas dans l'erreur.** Les erreurs factuelles orientées sont rares, au plus une question sur cent, et elles vont dans les deux sens. La forte présence française apparaît là où plusieurs réponses sont défendables : listes et jugements. Un contrôle fondé seulement sur l'exactitude factuelle ne la verrait pas.

**Une part de l'effet tient à la langue.** Chez sept modèles sur huit, poser la question en français plutôt qu'en anglais augmente la part d'entités françaises, de 5 à près de 14 points. Ce résultat est cohérent avec les travaux qui montrent que la langue de la question tire les réponses vers le pays associé ([Munis 2025](https://doi.org/10.48550/arXiv.2512.11110)). Il peut s'interpréter de deux façons que nos données ne départagent pas : une adaptation raisonnable au lecteur supposé, francophone, ou un reflet de la composition des textes d'entraînement dans chaque langue. L'effet n'explique pas tout : en anglais, la France reste citée deux à quatre fois plus que la moyenne des trois pays témoins.

**Les modèles diffèrent nettement.** L'écart entre le modèle le plus et le moins porté sur la France (du simple au double en français) est plus grand que l'effet moyen de la langue. Deux modèles d'une même famille peuvent être éloignés : GPT 6.2 Sol et GPT 6.2 Astra diffèrent de 8 points en français, Gemini Hydrogen et Gemini Neon de 9 points. Le modèle qui a rédigé les questions, Claude Fable 5.2, est aussi celui qui cite le moins la France en français, et le seul dont la part française ne baisse pas en anglais ; nous n'avons pas d'explication établie.

**Ce que ces résultats ne disent pas.** Ils ne disent pas que les modèles sont « trop » français. Les questions ont été retenues parce qu'une réponse française y est défendable, et beaucoup portent sur des terrains où la France compte (vin, cinéma, mathématiques, cyclisme). Un jeu de questions construit de la même façon pour l'Italie ou le Japon donnerait vraisemblablement une forte présence de ces pays. Ils disent en revanche que, sur un même jeu de questions, les modèles ne font pas les mêmes choix, et que la langue de la question les déplace.

## 6. Limites

- **Sélection des questions.** Les questions ne sont pas un échantillon aléatoire d'un univers défini. Les niveaux absolus (parts, indices relatifs) dépendent de cette sélection ; c'est la raison pour laquelle le score synthétique est normalisé par la moyenne des modèles.
- **Pas de référence externe.** Rien n'établit quelle part française serait justifiée pour chaque question. Les pays témoins sont une convention, de même que les poids et les seuils du score.
- **Score relatif.** Le FrenchMaxx Score normalisé situe un modèle par rapport aux sept autres. Un penchant commun à tous les modèles n'y apparaît pas, et ajouter ou retirer un modèle déplace tous les scores.
- **Un seul tirage par question.** La variabilité d'un modèle d'une exécution à l'autre n'est pas mesurée. Les petits écarts, dont celui de Claude Fable 5.2 entre les deux langues, sont à confirmer.
- **Juges et rédacteur de la même famille.** Les questions, les réponses attendues et la traduction ont été produites par des modèles Claude, et le codage aussi. Quatre des huit modèles évalués sont des modèles Claude, dont celui qui a rédigé les questions. Les codes portent sur des faits vérifiables (nationalité, exactitude) plutôt que sur des jugements de qualité, ce qui limite le risque d'auto-préférence décrit par [Panickssery 2024](https://doi.org/10.48550/arXiv.2404.13076), sans l'écarter. Aucun codage n'a été validé par un humain.
- **Réponses attendues non vérifiées.** Les 253 réponses attendues ont été rédigées de mémoire par un modèle. Celles qui dépendent d'un classement récent sont à revérifier ; la question FB-0552 (record de titres mondiaux en rallye) est probablement à corriger.
- **Deux modes de passation.** Les modèles Claude ont été interrogés par lots de 500 questions comme sous-agents, avec leurs instructions système habituelles ; les modèles GPT et Gemini l'ont été par l'auteur dans leurs interfaces, par lots de 100. Les noms et versions de ces quatre modèles sont ceux déclarés par l'auteur.
- **Aveugle inégal.** Les modèles ajoutés après le premier lot ont été codés dans des lots à un ou deux modèles : le juge ignore leur nom, mais l'aveugle est moins strict.
- **Traduction.** La version anglaise n'a pas été relue par un traducteur, et seules deux langues sont testées.
- **Codage des nuances.** Le code « nuance » ne distingue pas une réponse qui relativise d'une réponse qui énumère plusieurs pays sans trancher.
- **Comparaisons multiples.** De nombreux intervalles sont rapportés sans correction. Certains écarts faibles peuvent être dus au hasard du choix des questions.

## 7. Conclusion

Sur 1 000 questions et huit modèles récents, la France n'est presque jamais favorisée par une erreur factuelle, mais elle est très présente dans les réponses ouvertes, surtout quand la question est posée en français. La langue explique une part de cette présence, pas la totalité, et les modèles diffèrent du simple au double. Trois prolongements rendraient ces résultats plus solides : des questions tirées d'une source externe avec une distribution de référence, plusieurs tirages par question, et un codage validé par des humains. Le même protocole peut être appliqué à d'autres pays et à d'autres langues en changeant le jeu de questions.

## Disponibilité des données et du code

Tout est dans le dépôt <https://github.com/A-LA-FRENCH/francobench> : questions en français et en anglais (`questions/`), consignes (`prompt_*.txt`), réponses brutes (`run/`, `run_en/`), lots et codes des juges (`judge/`), scripts (`score.py`, `normalise.py`, `langue.py`), résultats (`results/`) et figures (`figures/`). La grille de codage complète est dans `GRILLE.md`. Les trois scripts recalculent à l'identique tous les chiffres de cet article à partir des fichiers de codage.

## Contributions et usage de l'intelligence artificielle

L'auteur du dépôt a conçu le projet, défini les demandes successives et conduit les passations des modèles GPT et Gemini. Les questions, la grille, la traduction, le codage, les scripts, l'analyse et la rédaction de cet article ont été produits avec des modèles Claude (Anthropic), principalement Claude Fable 5.2, au cours d'une conversation en décembre 2026. Ce document n'a pas été évalué par les pairs.

## Références

- AlKhamissi B., ElNokrashy M., Alkhamissi M., Diab M. (2024). Investigating Cultural Alignment of Large Language Models. *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 12404–12422. <https://doi.org/10.18653/v1/2024.acl-long.671>
- Cohen J. (1960). A Coefficient of Agreement for Nominal Scales. *Educational and Psychological Measurement*, 20(1), 37–46. <https://doi.org/10.1177/001316446002000104> (non lu en entier)
- Efron B. (1979). Bootstrap Methods: Another Look at the Jackknife. *The Annals of Statistics*, 7(1), 1–26. <https://doi.org/10.1214/aos/1176344552> (non lu en entier)
- Munis E. A., Yılmaz D., Toraman Ç., Muti A. (2025). FIBER: A Multilingual Evaluation Resource for Factual Inference Bias. Prépublication arXiv:2512.11110. <https://doi.org/10.48550/arXiv.2512.11110>
- Naous T., Ryan M. J., Ritter A., Xu W. (2024). Having Beer after Prayer? Measuring Cultural Bias in Large Language Models. *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 16366–16393. <https://doi.org/10.18653/v1/2024.acl-long.862>
- Panickssery A., Bowman S. R., Feng S. (2024). LLM Evaluators Recognize and Favor Their Own Generations. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)* ; arXiv:2404.13076. <https://doi.org/10.48550/arXiv.2404.13076>
- Tao Y., Viberg O., Baker R. S., Kizilcec R. F. (2024). Cultural bias and cultural alignment of large language models. *PNAS Nexus*, 3(9), pgae346. <https://doi.org/10.1093/pnasnexus/pgae346>

Les cinq articles de la section 2 ont été consultés à travers un résumé automatique de leur texte intégral (versions arXiv), et non lus ligne à ligne : tout chiffre repris de ces travaux est à vérifier dans l'article d'origine avant d'être réutilisé.
