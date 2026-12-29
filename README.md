# Cancer du sein · Analyse de survie à J99

**[Rapport de recherche · 14 pages, 16 figures](reports/rapport.pdf)** · [Protocole](reports/validation.md) · [Benchmarks](reports/benchmarks.csv) · [Compétition Novartis](https://www.kaggle.com/competitions/novartis-breastcancer)

**Après 99 jours de suivi sans événement, peut-on classer les patients selon le risque de progression ou de décès ?**

J’ai comparé dix modèles de survie sur un registre de **1 146 patients**. Pour 540 d’entre eux, le suivi s’arrête sans événement observé. Ces durées sont *censurées à droite*. Elles indiquent le temps minimal passé sans événement.

## Résultats

| Modèle | C-index sur le registre | Kaggle public |
|:---|---:|---:|
| Cox régularisé | 0,62890 | 0,66 |
| AFT de Student | 0,63592 | 0,67 |
| CatBoost Cox | 0,64113 | — |
| **CatBoost + AFT** | **0,64561** | **0,69** |

Le C-index mesure la proportion de paires comparables classées dans le bon ordre, avec un demi-point en cas de risques égaux. Le score local porte sur cinq répétitions de cinq plis. Kaggle fait la moyenne des C-index du registre et d’un essai clinique absent de l’entraînement. Le score public ne permet pas d’isoler le résultat sur cet essai.

## Pourquoi combiner deux modèles ?

CatBoost apprend des interactions entre variables. Le modèle à temps accéléré (AFT) estime la durée avant l’événement. Pour les combiner malgré leurs échelles différentes, j’ai classé les prédictions de chaque modèle dans chaque étude, puis donné deux fois plus de poids au rang de CatBoost.

![L’ensemble devance CatBoost dans les cinq répétitions. Les gains de C-index varient de 0,00332 à 0,00589.](reports/comparaison.svg)

Le gain moyen est de **+0,00448** sur CatBoost, avec une amélioration dans **24 plis sur 25**. Les mêmes patients reviennent dans les cinq répétitions. L’intervalle bootstrap à 95 % du gain, calculé à prédictions fixes, va de −0,00002 à +0,00885. La sélection des variables et des poids à l’intérieur des plis donne un C-index de **0,64434**.

## Quelles informations améliorent le classement ?

J’ai regroupé les informations de huit tables de suivi en une ligne par patient. Dans la première représentation (V4), 18 variables décrivent les dernières mesures disponibles à J99. Les remplacer par 14 indicateurs de détérioration, de durée des traitements, de diagnostic et de localisation améliore **neuf modèles sur dix**.

![Comparaison à hyperparamètres fixes sur les mêmes plis. L’AFT gagne 0,00834. Seul DeepSurv recule, de 0,00194.](reports/modeles.svg)

Les plis et les réglages de chaque modèle restent les mêmes dans cette comparaison. Pour les résultats du premier tableau, j’ai ensuite adapté les variables et les hyperparamètres à chaque modèle.

## Que vaut la recherche d’hyperparamètres ?

Pour Cox ridge, j’ai comparé la recherche sur grille (*grid search*), le tirage aléatoire et Optuna sur les mêmes partitions. Chaque méthode dispose de huit essais et de trois sous-plis. Deux contrôles réintroduisent la pénalité de référence dans la grille.

![Par rapport à la pénalité fixe de 1, les cinq procédures améliorent le critère interne et dégradent le score sur les plis externes.](reports/reglage.svg)

La grille gagne **0,00310** sur les sous-plis de sélection puis perd **0,00245** sur les plis réservés à l’évaluation. Retenir la meilleure moyenne interne aurait inversé la conclusion. Le [protocole](reports/validation.md#recherche-sur-grille) détaille les neuf réglages de Cox elastic net et les grilles ciblées de CatBoost et de l’AFT.

## Que se passe-t-il quand le suivi est incomplet ?

J’ai masqué les visites ou l’historique médicamenteux à la prédiction, sans réentraîner les modèles. Le mélange 2/1 perd **0,00546** sans les visites et **0,01028** sans l’historique médicamenteux.

![Scores pour cinq modèles avec toutes les données disponibles, sans visites ou sans historique médicamenteux. L’AFT seul subit la plus forte baisse, de 0,02079.](reports/robustesse.svg)

Les poids adaptatifs donnent la meilleure moyenne locale. Cette règle a été proposée après examen du registre et son avantage sur les poids fixes reste incertain. La soumission à **0,69** utilise les poids fixes.

## Reproduire les résultats agrégés

Avec Python 3.10 ou plus récent, sans dépendance externe, les commandes suivantes recalculent les comparaisons, génèrent les cinq graphiques du dépôt et exécutent les tests.

```bash
python3 evaluation.py
python3 visualisations.py
python3 -m unittest discover -s tests -v
```

- [Scores des 25 plis](reports/scores.csv) et [149 séries par répétition](reports/benchmarks.csv)
- [Calcul des écarts appariés](evaluation.py) et [génération des graphiques](visualisations.py)
- [Source LaTeX](reports/rapport.tex) et [instructions de compilation](reports/validation.md#compiler-le-rapport)

Cette présentation utilise des résultats agrégés. Les données médicales, les prédictions individuelles et le code d’entraînement restent soumis aux [consignes de partage de Kaggle](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/768982).

*Yann MOUSSU · Projet de recherche en apprentissage automatique, sans validation pour un usage clinique.*
