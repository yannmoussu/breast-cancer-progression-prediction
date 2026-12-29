# Cancer du sein · Analyse de survie à J99

**[Lire le rapport PDF](reports/rapport.pdf)** · [Protocole de validation](reports/validation.md) · [Scores par pli](reports/scores.csv) · [Novartis sur Kaggle](https://www.kaggle.com/competitions/novartis-breastcancer)

**Peut-on classer les patients par risque de progression ou de décès après 99 jours de suivi ?**

J’ai comparé des modèles de survie sur un registre de **1 146 patients** en combinant huit tables de suivi. Pour 540 patients, le suivi s’arrête sans événement observé. Ces durées sont *censurées à droite* et indiquent combien de temps au minimum le patient est resté sans événement.

## Résultats

| Modèle | C-index sur le registre | Kaggle public |
|:---|---:|---:|
| Cox régularisé | 0,62890 | 0,66 |
| AFT de Student | 0,63592 | 0,67 |
| CatBoost Cox | 0,64113 | — |
| **CatBoost + AFT** | **0,64561** | **0,69** |

Le C-index mesure la qualité du classement des patients dont on peut comparer les durées. La validation croisée porte sur le registre, avec cinq répétitions de cinq plis. Le score public Kaggle combine à parts égales le registre et un essai clinique absent de l’entraînement.

## Pourquoi combiner deux modèles ?

CatBoost apprend des interactions non linéaires. Le modèle à temps accéléré (AFT) estime le temps restant avant l’événement. Pour les combiner malgré leurs échelles différentes, j’ai classé les prédictions de chaque modèle dans chaque étude, puis donné deux fois plus de poids au rang de CatBoost.

![L’ensemble dépasse CatBoost dans les cinq répétitions, avec un gain moyen de C-index de 0,00448.](reports/comparaison.svg)

Le gain moyen est de **+0,00448** sur CatBoost seul, avec une amélioration dans **24 plis sur 25**. Les mêmes patients reviennent dans les cinq répétitions et l’intervalle de confiance à 95 % du gain inclut zéro. Une évaluation avec sélection des variables et des poids à l’intérieur des plis atteint **0,64434**.

## Ce que les expériences ont révélé

- **Apport du suivi.** À modèle de Cox identique, l’ajout des données de sécurité et de traitement recueillies jusqu’à J99 améliore le C-index de 0,00095 en moyenne, avec un gain sur trois répétitions sur cinq.
- **Données manquantes.** Masquer l’historique médicamenteux à la prédiction ramène le score de l’ensemble à 0,63532. La baisse est plus marquée que lorsqu’on masque les tables de visites (0,64015).

## Recalculer les comparaisons

Le [script Python](evaluation.py) recalcule les moyennes, les écarts-types et les différences appariées à partir de 25 lignes de scores agrégés. Il fonctionne depuis la racine du dépôt avec Python 3.10 ou plus récent, sans dépendance externe.

```bash
python3 evaluation.py
python3 -m unittest discover -s tests -v
```

Le [rapport LaTeX](reports/rapport.tex) et les [instructions de compilation](reports/validation.md#compiler-le-rapport) accompagnent le PDF. Cette version présente les résultats agrégés. Les données médicales, les prédictions individuelles et le code d’entraînement restent soumis aux [consignes de partage de Kaggle](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/768982).

*Yann MOUSSU · Projet de recherche en machine learning, sans validation pour un usage clinique.*
