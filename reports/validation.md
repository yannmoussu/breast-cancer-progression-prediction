# Comment lire et vérifier les résultats

[Accueil](../README.md) · [Rapport PDF](rapport.pdf) · [Source LaTeX](rapport.tex) · [Scores par pli](scores.csv) · [Benchmarks](benchmarks.csv)

## Population et critère de jugement

La prédiction intervient au jour 99 (J99) chez les patients encore suivis et sans événement à cette date. La cible est le délai avant la première progression ou le décès. Le registre comporte 606 événements observés et 540 durées censurées à droite.

Une paire est comparable si l’événement observé chez l’un survient avant la dernière date connue pour l’autre. À durée identique, la convention de la compétition retient une paire événement–censure et écarte deux événements simultanés. Une paire bien classée rapporte un point et deux risques égaux rapportent un demi-point.

Le [règlement de la compétition](https://www.kaggle.com/competitions/novartis-breastcancer/rules) encadre l’accès aux données. Le [score Kaggle](https://www.kaggle.com/competitions/novartis-breastcancer/overview) est la moyenne des C-index calculés séparément dans le registre et dans l’essai clinique. Seul le registre est disponible pour l’entraînement.

## Du registre aux scores

1. **Découpage par patient.** Cinq répétitions de cinq plis, avec les graines 42, 137, 271, 409 et 811. La stratification croise le statut d’événement avec les terciles de durée calculés au sein de chaque statut.
2. **Préparation.** Les huit tables auxiliaires sont ramenées à une ligne par patient avec les informations disponibles à J99. Les statistiques d’imputation et de standardisation sont estimées dans le pli d’apprentissage. Les identifiants servent aux jointures.
3. **Prédiction hors pli.** Un risque plus élevé indique un événement attendu plus tôt. Pour les mélanges, on classe les prédictions de chaque modèle séparément dans le pli de validation. Les ex æquo reçoivent leur rang moyen. En soumission, les rangs sont calculés séparément par étude.
4. **Agrégation.** Chaque pli a le même poids. On calcule d’abord la moyenne des cinq plis par répétition, puis la moyenne et l’écart-type d’échantillon des cinq résultats. Les différences sont calculées sur les mêmes plis.

Le journal d’origine compte 252 configurations avec 25 résultats de validation sur le registre. L’analyse publique en reprend une sélection. Les deux fichiers ne contiennent que des agrégats. Dans les deux tableaux, la répétition 1 correspond à la graine 42, la deuxième à 137 et ainsi de suite.

## Scores par pli

Le fichier [scores.csv](scores.csv) contient 25 lignes, une par couple `repetition` et `pli`. Les 14 colonnes suivantes donnent les C-index de huit modèles ou combinaisons et de six scénarios de masquage, arrondis à douze décimales.

| Colonne | Modèle ou comparaison |
|:---|:---|
| `cox_j0` | Cox régularisé avec les informations initiales et les antécédents, sur la population encore à risque à J99. |
| `cox_j99` | Même pénalité avec les effets indésirables, les modifications de dose et les traitements concomitants jusqu’à J99. |
| `aft` | Modèle de temps accéléré sur le logarithme du temps résiduel, avec une erreur de Student à deux degrés de liberté. |
| `catboost` | CatBoost avec objectif de Cox, 170 arbres de profondeur deux. |
| `rangs_1_1` | Somme des rangs de CatBoost et de l’AFT à poids égaux. |
| `rangs_2_1` | Deux fois le rang de CatBoost plus le rang de l’AFT, modèle soumis. |
| `selection_interne` | Choix des groupes de variables et des poids sur trois sous-plis d’apprentissage, évaluation sur le pli externe. |
| `rangs_adaptatifs` | Poids égaux si l’historique médicamenteux contient au moins une ligne pour le patient, sinon CatBoost seul. |

Les trois combinaisons de rangs possèdent chacune deux variantes. Le suffixe `_sans_visites` retire les cinq tables de visites, y compris les mesures à J0. Le suffixe `_sans_medicaments` retire l’historique des médicaments antérieurs. La radiothérapie, la chirurgie et les traitements concomitants restent accessibles. Le masquage intervient à la prédiction, avant le calcul des variables, sans réentraînement.

## Benchmarks par répétition

Le fichier [benchmarks.csv](benchmarks.csv) contient 149 séries de cinq valeurs. Le champ `cle` identifie une série, `analyse` indique l’expérience et `configuration` décrit la variante. Les colonnes `rep_1` à `rep_5` suivent l’ordre des graines. Le champ `mesure` détermine comment les agréger.

| Mesure | Séries | Valeur par répétition | Résumé sur les cinq répétitions |
|:---|---:|:---|:---|
| `C_externe` | 112 | Moyenne des cinq plis réservés à l’évaluation | Moyenne |
| `C_interne` | 16 | Moyenne des résultats sur les sous-plis de validation | Moyenne |
| `C_apprentissage` | 8 | Moyenne sur les sous-plis utilisés pour ajuster les coefficients | Moyenne |
| `choix` | 13 | Nombre de plis externes ayant retenu le réglage | Somme |

Les 112 séries externes regroupent 102 configurations en conditions habituelles et dix scénarios de masquage. Chaque série externe résume 25 scores. Pour comparer deux séries, on soustrait leurs valeurs au sein de chaque répétition avant de calculer la moyenne et l’écart-type des cinq différences. Le nombre de plis en hausse exige les 25 valeurs d’origine.

### De sept jeux de variables à dix modèles

Les séries `v1` à `v7` suivent les ajouts successifs de variables avec un modèle de Cox ridge de pénalité 1. La référence à J0 (`cox_j0`) correspond à `v2`. L’ajout des données de sécurité à J99 (`cox_j99`) donne `v3`. Les dernières mesures constituent les 18 variables supplémentaires de `v4`. Le jeu enrichi conserve V3 et remplace ces 18 variables par 14 indicateurs.

Pour chaque ligne ci-dessous, le suffixe `_base` désigne V4 et `_enrichi` désigne le jeu enrichi. La série de base du Cox ridge est déjà présente sous le nom `v4`. Les hyperparamètres restent identiques entre les deux représentations.

| Préfixe | Modèle | Réglages du benchmark |
|:---|:---|:---|
| `ridge` | Cox ridge | Pénalité L2 de 1 |
| `elastic` | Cox elastic net | Pénalité de 0,025 et part L1 de 50 % |
| `cat` | CatBoost Cox | 140 arbres, profondeur 3, taux 0,04 et pénalité des feuilles de 4 |
| `xgb` | XGBoost AFT | 220 arbres, profondeur 1, taux 0,05, loi logistique d’échelle 1 |
| `rsf` | Forêt de survie | 100 arbres, au moins 15 observations par feuille, racine carrée du nombre de variables à chaque division |
| `gb` | Boosting de survie | Objectif de Cox, 100 arbres, profondeur 1, taux 0,05 et sous-échantillonnage à 80 % |
| `deepsurv` | DeepSurv | Une couche de 24 unités, désactivation à 25 %, taux 0,01, pénalité de 0,025 et 24 époques |
| `deephit` | DeepHit | Même couche et régularisation, 32 époques, 10 intervalles et poids de classement de 0,35 |
| `aft` | AFT de Student | Deux degrés de liberté, échelle 1, pénalité L2 de 0,5 |
| `kernel` | Cox à noyau gaussien | Largeur 0,5 et pénalité L2 de 0,01 |

La figure 5 du rapport mesure l’effet du retrait d’un seul groupe de variables à la fois, avec réentraînement. Les séries `cox_retrait_1` à `cox_retrait_17` et `cat_retrait_1` à `cat_retrait_17` suivent l’ordre de la figure. On soustrait le C-index du jeu complet, respectivement `v7` et `cat_v7`. Les groupes se recouvrent en partie.

## Recherche sur grille

**Cox elastic net.** La grille croise trois pénalités et trois parts L1 sur V4. La clé `coxnet_50_50` désigne 50 % de L1 et une pénalité de 50 millièmes. La case centrale réutilise `elastic_base`. Pour sept réglages sujets à des problèmes de convergence, l’ajustement commence à quatre fois la pénalité cible, puis passe au double avant d’atteindre la valeur visée. Les deux références utilisent cette procédure de secours en cas d’erreur numérique.

![C-index moyen des neuf combinaisons. Le maximum de 0,62828 correspond à une part L1 de 50 % et une pénalité de 0,050.](coxnet.svg)

L’avance moyenne sur le meilleur Lasso vaut 0,00047. Les cinq différences appariées varient de 0,00016 à 0,00083, avec un écart-type de 0,00026. Les mêmes patients contribuent aux cinq mesures.

**Autres grilles exploratoires.** Les séries `cat_grille_*` et `cat_enrichi` forment six combinaisons d’hyperparamètres sur le jeu enrichi. Les séries `aft_grille_*` et `aft_enrichi` donnent huit combinaisons pour l’AFT de Student. Les séries `ridge_l2_*` et `ridge_enrichi` donnent sept pénalités fixes pour Cox ridge sur ce même jeu. Ces comparaisons réutilisent les mêmes 25 plis pour examiner tous les candidats. Une évaluation indépendante serait nécessaire pour mesurer la performance du gagnant après sélection.

### Sélection imbriquée sur V4

Dans chacun des 25 plis externes, trois sous-plis d’apprentissage servent au choix de la pénalité de Cox ridge. Chaque procédure examine huit candidats, soit 600 évaluations internes par procédure. Certains contrôles réutilisent des scores déjà calculés. Le modèle est ensuite réajusté sur les quatre plis d’apprentissage externes et évalué sur le cinquième.

- `grille` utilise huit valeurs équidistantes sur l’échelle logarithmique de 0,01 à 100. La grille ne contient pas 1.
- `aleatoire` utilise huit tirages uniformes sur cette même échelle.
- `tpe` commence avec les trois premiers tirages puis adapte les cinq suivants avec Optuna.
- `grille_un` remplace la pénalité proche de 0,518 par 1.
- `tolerance` conserve 1 si l’écart entre le meilleur score interne de cette grille et le sien ne dépasse pas 0,002.

Le graphique de réglage soustrait `fixe_interne` aux séries `*_interne` et `v4` aux séries `*_externe` de ces cinq procédures. Les séries `l2_train_*`, `l2_valid_*` et `l2_choix_*` décrivent les huit valeurs de la grille initiale. La pénalité proche de 1,93 est retenue 13 fois sur 25.

## Combinaison des modèles

Les résultats des deux composants retenus sont `cat_final` et `aft_final`. Le mélange `mix_fixe` donne deux parts au rang de CatBoost et une à celui de l’AFT. Le mélange `mix_egal` leur attribue le même poids. Pour `mix_adaptatif`, la présence d’un historique médicamenteux détermine les poids. Les suffixes `aft`, `cat`, `egal`, `fixe` et `adaptatif` suivent le même ordre dans les scénarios `sans_visites_*` et `sans_medicaments_*`.

La sélection imbriquée `mix_imbrique` compare deux représentations par modèle et cinq poids pour CatBoost sur trois sous-plis. Sur 20 combinaisons, 16 donnent des règles distinctes, car un composant de poids nul n’intervient pas. Dans `poids_*`, le dernier chiffre représente le numérateur d’une fraction de dénominateur 6. Les cinq comptes totalisent 25. La procédure gagne 0,00094 en interne sur les poids fixes et perd 0,00127 en externe. Les candidats eux-mêmes ont été proposés après examen du registre.

## Portée de la reproduction

`python3 evaluation.py` reproduit les comparaisons principales. `python3 visualisations.py` régénère les cinq graphiques SVG à partir des agrégats par répétition. Les tests comparent les deux tableaux, contrôlent les calculs et vérifient que le rendu des graphiques est reproductible.

Deux types de résultats proviennent des travaux d’origine et nécessitent d’autres informations pour être recalculés.

- **Intervalles de confiance.** Le bootstrap apparié a rééchantillonné les patients avec remise 1 200 fois. Chaque tirage applique les mêmes multiplicités aux deux modèles et aux cinq répétitions, à prédictions fixes. Les quantiles à 2,5 % et 97,5 % du gain du mélange 2/1 sont −0,00002 et +0,00885 face à CatBoost, puis +0,00107 et +0,01956 face à l’AFT. Ceux de la règle adaptative face au mélange 2/1 sont −0,00124 et +0,00486. Ce calcul nécessiterait les prédictions individuelles hors pli.
- **Scores publics.** Les trois soumissions classées ont obtenu 0,66 (Cox), 0,67 (AFT) et 0,69 (ensemble, version 3). La version 6 a fait l’objet d’une vérification technique. Aucun score supplémentaire ne lui est attribué. Ces résultats ne donnent ni le score privé ni la performance propre à l’essai clinique.

## Compiler le rapport

La compilation utilise la classe standard `article`, la police par défaut de LaTeX (Computer Modern), `babel` en français, `amsmath`, TikZ, `hyperref` et `latexmk`. Depuis la racine du dépôt, avec TeX Live et les modules de français installés, exécuter la commande suivante.

```bash
latexmk -pdf -halt-on-error -outdir=reports reports/rapport.tex
```

Le [fichier LaTeX](rapport.tex) est autonome. Les 16 figures vectorielles sont intégrées avec TikZ. Les figures du PDF utilisent les valeurs du rapport et ne lisent pas les CSV à la compilation. Git ignore les fichiers auxiliaires.
