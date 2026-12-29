# Comment lire et vérifier les résultats

[Accueil](../README.md) · [Rapport PDF](rapport.pdf) · [Source LaTeX](rapport.tex) · [Scores agrégés](scores.csv)

## Population et critère de jugement

La prédiction intervient au jour 99 (J99) chez les patients encore suivis et sans événement à cette date. La cible est le délai avant la première progression ou le décès. Le registre comporte 606 événements observés et 540 durées censurées à droite.

Une paire est comparable si l’événement observé chez l’un survient avant la dernière date connue pour l’autre. À durée identique, la convention de la compétition retient une paire événement–censure et écarte deux événements simultanés. Une paire bien classée rapporte un point et deux risques égaux rapportent un demi-point.

Le [règlement de la compétition](https://www.kaggle.com/competitions/novartis-breastcancer/rules) encadre l’accès aux données. Le [score Kaggle](https://www.kaggle.com/competitions/novartis-breastcancer/overview) est la moyenne des C-index calculés séparément dans le registre et dans l’essai clinique. Seul le registre est disponible pour l’entraînement.

## Du registre aux scores

1. **Découpage par patient.** Cinq répétitions de cinq plis, avec les graines 42, 137, 271, 409 et 811. La stratification croise le statut d’événement avec les terciles de durée calculés au sein de chaque statut.
2. **Préparation.** Les huit tables auxiliaires sont ramenées à une ligne par patient avec les informations disponibles à J99. Les statistiques d’imputation et de standardisation sont estimées dans le pli d’apprentissage. Les identifiants servent aux jointures.
3. **Prédiction hors pli.** Un risque plus élevé indique un événement attendu plus tôt. Les prédictions de chaque modèle sont classées séparément dans le pli de validation. Les ex æquo reçoivent leur rang moyen. En soumission, les rangs sont calculés séparément par étude.
4. **Agrégation.** Chaque pli a le même poids. On calcule d’abord la moyenne des cinq plis par répétition, puis la moyenne et l’écart-type d’échantillon des cinq résultats. Les différences sont calculées sur les mêmes plis.

Au 25 décembre 2026, le journal comptait 252 configurations avec 25 scores de validation chacune. Les huit configurations présentées ici permettent de comparer le modèle soumis à ses composantes, à la référence et aux variantes exploratoires.

## Dictionnaire des scores

Le [tableau](scores.csv) contient une ligne par couple `repetition` et `pli`. Les 14 colonnes suivantes contiennent des C-index arrondis à douze décimales. Aucune ligne ne représente un patient.

| Colonne | Modèle ou comparaison |
|:---|:---|
| `cox_j0` | Cox régularisé avec les informations initiales et les antécédents, sur la population encore à risque à J99. |
| `cox_j99` | Même pénalité avec les effets indésirables, les modifications de dose et les traitements concomitants jusqu’à J99. |
| `aft` | Modèle de temps accéléré sur le logarithme du temps résiduel, avec une erreur de Student à deux degrés de liberté. |
| `catboost` | CatBoost avec objectif de Cox, 170 arbres de profondeur deux. |
| `rangs_1_1` | Somme des rangs de CatBoost et de l’AFT à poids égaux. |
| `rangs_2_1` | Deux fois le rang de CatBoost plus le rang de l’AFT, modèle soumis. |
| `selection_interne` | Choix des groupes de variables et des poids sur trois sous-plis d’apprentissage, évaluation sur le pli externe. |
| `rangs_adaptatifs` | Poids égaux si la table des traitements antérieurs contient au moins une ligne pour le patient, sinon CatBoost seul. |

Les trois combinaisons de rangs possèdent chacune deux variantes. Le suffixe `_sans_visites` retire les cinq tables de visites, y compris les mesures à J0. Le suffixe `_sans_medicaments` retire uniquement les traitements antérieurs. Les traitements concomitants restent accessibles. Le masquage intervient à la prédiction, avant le calcul des variables, sans réentraînement.

## Quel gain retenir ?

- **Comparaison principale.** L’ensemble 2/1 atteint 0,64561 contre 0,64113 pour CatBoost seul. Le gain varie de +0,00332 à +0,00589 entre répétitions. Les mêmes patients réapparaissent dans les cinq répétitions.
- **Choix des poids.** L’ensemble à poids égaux atteint 0,64558. La différence en conditions habituelles est minime. En l’absence d’historique médicamenteux, le score passe à 0,63271 avec les poids égaux et à 0,63532 avec les poids 2/1.
- **Sélection.** La variante adaptative atteint 0,64731 en exploration. Elle gagne 0,00170 en moyenne sur le modèle soumis, mais moins de 0,00011 dans deux répétitions. Le contrôle avec sélection interne atteint 0,64434. Il limite le risque d’optimisme lié à la sélection des variables et des poids, mais les candidats ont été proposés après examen du même registre.

## Portée de la reproduction

La commande `python3 evaluation.py` reproduit les comparaisons à partir des C-index par pli. Les tests contrôlent la grille, l’appariement, les valeurs admissibles et les principaux résultats. Deux éléments du rapport proviennent des travaux d’origine et nécessitent d’autres informations pour être recalculés.

- **Intervalle de confiance.** Le bootstrap apparié a rééchantillonné les patients avec remise 1 200 fois. Chaque tirage réutilisait les mêmes multiplicités pour les deux modèles et les cinq répétitions, sans réentraînement. Les quantiles à 2,5 % et 97,5 % du gain sur CatBoost sont −0,00002 et +0,00885. Il faudrait les prédictions individuelles hors pli pour le recalculer.
- **Scores publics.** Les trois soumissions classées ont obtenu 0,66 (Cox), 0,67 (AFT) et 0,69 (ensemble, version 3). La version 6 a fait l’objet d’une vérification technique. Aucun score supplémentaire ne lui est attribué. Ces résultats ne donnent ni le score privé ni la performance propre à l’essai clinique.

## Compiler le rapport

La compilation s’effectue depuis la racine du dépôt avec TeX Live, les modules de français, `titlesec`, `titletoc`, TikZ et `latexmk`. Le rapport utilise la police par défaut de LaTeX, Computer Modern.

```bash
latexmk -pdf -halt-on-error -outdir=reports reports/rapport.tex
```

Le [fichier LaTeX](rapport.tex) est autonome. Le graphique vectoriel est tracé avec TikZ et les fichiers auxiliaires de compilation sont ignorés par Git.
