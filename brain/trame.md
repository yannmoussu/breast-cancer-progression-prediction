# Novartis — Consignes de travail pour Codex

Depuis la racine du projet, lis [brain/context.md](context.md) en entier, puis suis les étapes de `brain/trame.md` dans l’ordre. Pour les opérations Kaggle, consulte [brain/setup-kaggle.md](setup-kaggle.md). Travaille dans un seul notebook Python autonome, `novartis.ipynb`, avec des explications en français. Exécute les expériences, confronte les résultats et produis un `submission.csv` vérifié. Le notebook doit pouvoir tourner sur Kaggle sans lire les fichiers de `brain/` ni le journal local.

**Objectif.** Maximiser le classement des patients selon leur risque de progression précoce ou de décès, mesurer ce que les 99 premiers jours ajoutent aux informations initiales et identifier les prédicteurs dont l’apport résiste à des conditions de suivi différentes.

## Règles de travail à appliquer dès la première cellule

1. **Ne rejette jamais une option avant de l’avoir testée.** Inscris au journal chaque piste de cette trame, chaque hypothèse expérimentale pertinente de `brain/context.md` et chaque nouvelle idée que tu proposes. La priorité indique l’ordre des essais. Une faible priorité, un a priori théorique, un résultat communautaire ou la petite taille de l’échantillon ne justifient aucune suppression.
2. **Remets cette trame en cause dès que tu identifies une voie plus pertinente.** Tu peux ajouter une méthode, revenir en arrière ou modifier l’ordre si une dépendance ou un résultat le justifie. Consigne le constat, le changement, l’expérience comparative et sa conclusion. Teste aussi l’option initiale. Si tu modifies les plis, la métrique ou les données, réévalue les références concernées et sépare les séries de résultats.
3. **Distingue faisabilité et performance.** Un import réussi, un essai synthétique, un entraînement interrompu ou un score obtenu sur les données d’apprentissage ne suffisent jamais à écarter une piste. Une option prédictive doit avoir produit des prédictions hors pli sur les données réelles et avoir été comparée à sa référence. Une analyse descriptive doit avoir été exécutée, examinée et commentée. Distingue la couverture des méthodes de celle des réglages. Teste chaque méthode et chaque variante explicitement prévue. Pour les hyperparamètres continus, consigne le domaine et les valeurs effectivement explorées.
4. **Résous les blocages et poursuis les essais indépendants.** Reproduis l’erreur, recherche sa cause, essaie une solution hors ligne fidèle à la méthode et relance. Si l’obstacle persiste, note la tentative, la cause précise, la condition de reprise et le test restant. Une option bloquée reste ouverte. À chaque reprise, vérifie si le blocage a disparu et relance les essais devenus possibles. Une méthode de remplacement a son propre identifiant.
5. **Respecte les règles et les données.** Les consignes officielles du concours priment. N’exécute aucune piste interdite, consigne le motif et teste une variante conforme si elle existe. Garde le notebook et les résultats individuels privés. Ne tente aucune désanonymisation, aucun décodage des champs masqués et aucune attribution manuelle des cibles. Ne publie et ne soumets rien sans demande explicite.

Dès la première cellule du mode recherche, initialise le journal décrit à l’étape 11. Mets-le à jour après chaque exécution, puis résume les résultats à la fin de chaque étape. Vérifie le résultat attendu avant de passer à la suite. Si un contrôle invalide des résultats antérieurs, marque-les comme tels, corrige la cause et rejoue les expériences touchées.

## 1. Comprendre le problème et valider la métrique

Tous les patients sont encore suivis et sans événement à J99. Utilise uniquement les informations disponibles au plus tard à cette date. `PROGRESS = 1` indique une progression ou un décès, selon le premier événement. Avec `PROGRESS = 0`, la durée observée s’arrête à la censure. Garde ces observations. Un risque prédit élevé doit correspondre à un événement plus précoce.

Le score officiel est la moyenne à poids égaux des deux C-index de Harrell calculés séparément dans l’essai clinique (`STUDYTYPE = 1`) et le registre (`STUDYTYPE = 2`). Les 1 146 patients annoncés dans le train proviennent tous du registre. N’affiche localement que le **C-index du registre**. Les six patients de test synthétiques permettent de vérifier le schéma et l’exécution. Le test caché est substitué lors de la réexécution.

Reproduis `lifelines.utils.concordance_index(PROGRESSDAY, -prediction, PROGRESS)` par étude. Écris aussi une version de référence par paires, indépendante des bibliothèques de survie. Compare les deux implémentations dès que possible. Le signe moins concerne l’appel à cette fonction. Dans le CSV, écris directement le risque.

| Test unitaire | Résultat attendu |
|---|---|
| A a un événement à J120, B est censuré à J150 | A doit avoir le risque le plus élevé |
| A a un événement à J180, B est censuré à J150 | Paire exclue |
| A a un événement à J150, B est censuré à J150 | A doit avoir le risque le plus élevé |
| Deux événements le même jour ou deux censures | Paire exclue |
| Deux risques égaux sur une paire comparable | Contribution de 0,5 |
| Risques parfaitement ordonnés, inversés puis constants | Respectivement 1, 0 et 0,5 sur un exemple comparable |
| Aucune paire comparable | Résultat indéfini signalé explicitement |
| Deux études fictives de tailles différentes | Moyenne simple des deux scores sans comparaison entre études |

**Contrôle de sortie.** Vérifie tous les cas synthétiques. Dès que les fichiers sont chargés à l’étape 2, vérifie le nombre de paires comparables sur le registre. Les comptages communautaires de `brain/context.md` servent à enquêter sur un écart. Recalcule-les toujours à partir des fichiers présents.

## 2. Vérifier l’environnement et auditer les données

### 2.1. Exécution sans Internet

Définis dans le même notebook deux modes. En mode `recherche`, exécute l’exploration, les comparaisons et les optimisations par lots reproductibles. En mode `soumission`, réutilise la configuration sélectionnée, réentraîne la solution et génère le CSV depuis les fichiers montés. Garde le code de recherche disponible et désactivable. Le mode final doit fonctionner sans cache de session, sans accès réseau et sans dépendance exclusive à la recherche.

Affiche les versions de Python et des paquets, les ressources, les graines, le mode et les durées. Teste les imports et une opération minimale des dépendances utilisées, notamment `lifelines`, `sksurv`, `catboost`, `xgboost`, `optuna`, `umap`, `torch` et `pycox`. Isole les dépendances facultatives dans les branches correspondantes. Vérifie les compatibilités et les licences. Évite les installations en ligne, les services distants et les téléchargements implicites.

**Optuna fonctionne hors ligne avec le stockage en mémoire.** Dans un noyau Kaggle vierge avec Internet désactivé, exécute ce contrôle en mode recherche. Il ne valide que le fonctionnement de la bibliothèque.

```python
def verifier_optuna():
    import math
    import optuna
    print("Optuna", optuna.__version__)
    etude = optuna.create_study(
        direction="maximize", storage=None,
        sampler=optuna.samplers.TPESampler(seed=42, n_startup_trials=1),
    )
    def objectif(essai):
        x = essai.suggest_float("x", -1.0, 1.0)
        return -(x - 0.25) ** 2

    etude.optimize(objectif, n_trials=3, n_jobs=1)
    assert len(etude.trials) == 3
    assert all(t.state == optuna.trial.TrialState.COMPLETE for t in etude.trials)
    assert math.isfinite(etude.best_value)
    return etude.best_params

optuna_disponible = False
try:
    print(verifier_optuna())
except Exception as erreur:
    import traceback
    print("Échec du contrôle Optuna", type(erreur).__name__, str(erreur))
    traceback.print_exc()
else:
    optuna_disponible = True
```

Isole ce contrôle dans une cellule de diagnostic du mode recherche. Utilise le booléen obtenu pour activer la branche Optuna. Enregistre le résultat dans le journal. Si le test échoue, conserve la trace, diagnostique l’erreur et continue la recherche par grille et par tirage aléatoire pendant la résolution. Réessaie Optuna dans un environnement autorisé où les dépendances sont disponibles. Reporte la configuration retenue dans le notebook, car la mémoire disparaît au redémarrage. Vérifie que le mode soumission fonctionne même si Optuna n’est pas chargé.

### 2.2. Données et jointures

- Centralise les chemins. Recherche les fichiers montés, notamment sous `/kaggle/input/competitions/novartis-breastcancer`, et prévois un chemin local. Lis dynamiquement les deux tables principales, leurs tables auxiliaires et `sample_submission.csv`. Ne code en dur aucun effectif ni identifiant.
- Lis `USUBJID` en texte. Vérifie unicité, doublons, lignes orphelines, types, dates, catégories et plages de valeurs. Des jours négatifs sont possibles. Contrôle `PROGRESSDAY > 99`, le statut binaire et l’absence d’information postérieure à J99 dans les prédicteurs.
- Agrège chaque table par patient avant toute jointure à gauche. Contrôle les identifiants, les effectifs et les cibles après chaque fusion. Conserve une ligne par patient, même sans visite. Écarte des prédicteurs l’identifiant et les deux cibles. Garde `STUDYTYPE` pour la séparation des populations et l’évaluation.
- Produis un dictionnaire des variables avec table, signification documentée, unité, disponibilité à J0 ou J99, type, cardinalité, fréquence des valeurs nulles et manquantes, quantiles et anomalies. Distingue zéro, code inconnu, absence de visite, champ masqué et mesure manquante. Vérifie notamment `HISTGRAD = 99`, les détails manquants malgré un `SAECOUNT` positif et l’absence de ligne dans `PriorMED`.
- Si les fichiers officiels sont inaccessibles, teste les cas limites en mémoire sur des exemples synthétiques. Identifie les mesures restant à faire sur le registre. Aucun résultat synthétique ne permet de classer les modèles.

**Contrôle de sortie.** Documente chaque anomalie et sa résolution. Vérifie que le pipeline conserve exactement la population de départ, sans multiplication de lignes ni perte de patients.

## 3. Explorer et comparer les données

Pour chaque analyse, produis le graphique ou le tableau, décris le constat et indique l’expérience qu’il motive. Les associations observées sur l’ensemble du registre restent exploratoires. Réserve toute sélection guidée par la cible aux données d’entraînement de la validation interne.

| Analyse à exécuter | Ce qu’il faut vérifier |
|---|---|
| Histogrammes et boîtes à moustaches | Distribution, asymétrie, valeurs extrêmes et codes spéciaux |
| Kaplan–Meier globale puis par sous-population, avec effectifs à risque | Survie conditionnelle après J99, évolution des effectifs, stabilité des groupes |
| Histogrammes séparés des durées observées selon le statut | Répartition des événements et des censures |
| Heatmap des valeurs manquantes par patient et par table | Absences simultanées et profils de suivi |
| Nombre de visites par patient, jours et intervalles entre mesures | Part des patients avec 0, 1, 2 ou au moins 3 mesures par variable |
| Heatmaps de Spearman par bloc numérique avec effectifs observés par paire | Redondance et corrélations fragiles |
| ACP et courbe de variance cumulée | Structure des blocs homogènes et lien avec l’intensité du suivi |
| K-Means et classification hiérarchique | Stabilité des groupes, silhouette, taille et profils des groupes |
| UMAP avec plusieurs graines | Stabilité des voisinages et rôle des valeurs manquantes |

Compare les groupes selon le nombre de visites, les caractéristiques initiales et la survie. Ne donne aucune interprétation causale à ces associations. Évite toute conclusion sur la fréquence des variables dans l’essai caché à partir du test synthétique.

**Contrôle de sortie.** Ajoute au journal les hypothèses issues de l’exploration. Une faible variance expliquée, un groupe peu visible ou une corrélation faible ne suffisent pas à éliminer une option prédictive.

## 4. Figer la validation avant les comparaisons

1. Crée cinq plis par patient. Équilibre le statut d’événement et, si les effectifs le permettent, les terciles de temps observé au sein de chaque statut. Vérifie l’absence d’intersection entre apprentissage et validation. Fige les identifiants des plis et les graines pour tous les candidats.
2. Pour **chaque option prédictive**, exécute au minimum une validation complète sur les cinq plis communs, avec une configuration viable et un budget consigné. Une passe rapide sur un sous-échantillon sert au débogage. Avant une décision définitive, compare sur cinq répétitions avec les mêmes partitions pour les deux variantes. Si le coût est élevé, répartis les expériences sur plusieurs exécutions.
3. Dans chaque pli, ajuste sur l’entraînement uniquement imputations, encodages, standardisation, seuils de rareté, transformations, sélection, ACP, clustering, UMAP et toute transformation des cibles. Les agrégations déterministes propres à un patient peuvent précéder le découpage. Vérifie que le prétraitement n’a jamais accès aux patients de validation lors de son ajustement.
4. Conserve une prédiction hors pli (OOF) par patient, par variante et par répétition. Vérifie la couverture et les valeurs finies. Calcule le C-index dans chaque pli, puis la moyenne des cinq plis par répétition. Rapporte moyenne, dispersion, nombre de paires comparables et écarts appariés `ΔC = C(variante) − C(référence)`. Évite de comparer des risques bruts issus de plis dont les échelles diffèrent.
5. Pour évaluer la sélection, fige les candidats et le budget. Utilise une validation croisée imbriquée avec, par exemple, trois plis internes. Sélectionne les variables, le modèle, les hyperparamètres, l’arrêt anticipé et les poids d’ensemble dans la boucle interne. Le pli externe sert uniquement à évaluer la procédure choisie. Si l’examen de résultats externes a déjà inspiré des décisions, indique la limite et qualifie l’estimation d’exploratoire.

**Contrôle de sortie.** Vérifie par assertions la séparation des patients, l’unicité des prédictions OOF et l’identité des plis entre variantes. Les répétitions partagent des patients. Ne transforme pas les 25 scores de plis en 25 observations indépendantes pour conclure à une différence significative.

## 5. Établir la référence puis mesurer l’apport du suivi

Garde d’abord un Cox Ridge et le même protocole de réglage. Compare chaque ligne à la précédente, puis évalue directement le gain entre la meilleure version J99 et la référence complète J0.

| ID | Expérience à exécuter |
|---|---|
| V0 | Risque constant pour contrôler le C-index de 0,5 |
| V1 | Informations initiales certaines, dont âge par classe, stade, sites métastatiques et mesures de départ |
| V2 | V1 avec antécédents et traitements connus à J0, référence complète J0 |
| V3 | V2 avec effets indésirables, actions sur les doses et médicaments observés jusqu’à J99 |
| V4 | V3 avec les dernières mesures disponibles entre J1 et J99 |
| V5 | V4 avec les trajectoires et les variations |
| V6 | V5 avec dates, fréquence des visites et indicateurs d’absence, en testant aussi chaque famille séparément |
| V7 | V6 avec les codes détaillés rares, à comparer également à une version compacte |

**Piège à éviter.** `train.csv` contient déjà des agrégats de suivi. Réserve `AEACNRIB`, `SAE*`, `CTC*` et `CM*` à J99. Pour les traitements antérieurs, vérifie que la fin, la réponse ou la raison d’arrêt étaient connues à la date retenue. Garde la même cohorte sélectionnée à J99 pour toutes les comparaisons. Ne présente pas le résultat J0 comme une performance sur l’ensemble des patients au début du traitement.

**Contrôle de sortie.** Produis un tableau de V0 à V7 avec effectifs, variables, C-index par pli, dispersion, ΔC et durée. Pour la première passe, utilise les définitions de l’étape 6. Implémente ces définitions au fur et à mesure des besoins. Passe à la variante suivante même si la précédente n’a pas progressé.

## 6. Construire et sélectionner les variables

Crée un identifiant par transformation et par bloc. Compare chaque ajout isolément à une référence commune, puis en combinaison. Réentraîne également le modèle enrichi en retirant successivement chaque bloc et chacune des huit tables auxiliaires. Répète les ablations importantes sur un modèle linéaire et un modèle d’arbres.

| Groupe de tests | Variantes à mesurer |
|---|---|
| Mesures longitudinales | Sur `VS`, `ECOG`, `ECG`, `QS1` et `QS2`, teste première et dernière valeur, moyenne, médiane, minimum, maximum, écart-type, variations absolue et relative, pente selon les jours réels, moyennes par fenêtre et nombre de détériorations lorsque le sens est documenté. |
| Disponibilité du suivi | Nombre de mesures, jours distincts, intervalle entre visites, ancienneté de la dernière mesure et indicateurs d’absence. Compare un modèle avec les mesures seules, un avec les indicateurs seuls et un avec les deux, à socle J0 identique. |
| Variables synthétiques | IMC, nombre de sites métastatiques renseignés comme positifs, ancienneté du diagnostic, diversité des antécédents, évolution de l’ECOG et des scores de qualité de vie. Respecte le sens propre de chaque questionnaire. |
| Traitements et interventions | Sur `PriorMED`, `PriorRAD` et `PriorSUR`, compare présence documentée, nombres, récence, durées observables et catégories disponibles à la date de référence. |
| Prétraitement | Compare imputation adaptée au type de variable, ajout d’indicateurs, prise en charge native des valeurs manquantes quand elle existe et gestion robuste des extrêmes. Garde une version sans écrêtage. |
| Sélection | Compare ensemble complet exploitable, filtrage des quasi-constantes et des variables rares, réduction des redondances, Cox Lasso, Elastic Net, importance par permutation et ablations par groupe. |
| Réduction et groupes | Compare variables originales, composantes seules, originales avec composantes, distances aux centres K-Means, distances aux représentants des groupes hiérarchiques et projection UMAP. Teste notamment une ACP à 95 % de variance expliquée. Définis la transformation des nouveaux patients sans réajuster sur eux. |

Pour les mesures de qualité de vie, une hausse de SCORE1, SCORE2 ou SCORE5 indique une amélioration et une hausse de SCORE3 ou SCORE4 indique davantage de symptômes. Définis le minimum de mesures nécessaire. Pour une pente, exige deux dates distinctes au minimum. Si le poids passe de 70 à 65 kg, la variation est de −7,1 %. S’il manque le poids initial, garde la variation manquante. Vérifie les unités, les dénominateurs et les doublons de dates. Pour les indicateurs rares, calcule les seuils dans le pli d’entraînement.

**Contrôle de sortie.** Identifie les blocs qui améliorent le classement, ceux qui se remplacent et ceux dont l’apport dépend du modèle. Distingue clairement importance prédictive et causalité.

## 7. Comparer les familles de modèles

Teste toutes les lignes sur les mêmes plis avec le même socle de variables, puis avec les représentations adaptées à chaque famille. Contrôle les conventions de censure, de durée et de signe pour chaque implémentation sur un petit exemple avant les comparaisons réelles.

| ID | Modèle | Points à faire varier |
|---|---|---|
| M01 | Cox Ridge | Pénalité L2 sur grille logarithmique |
| M02 | Cox Elastic Net et Cox Lasso | Intensité et part de L1, stabilité des variables retenues |
| M03 | CatBoost Cox | Profondeur, régularisation, taux d’apprentissage, itérations |
| M04 | XGBoost AFT | Profondeur dont 1, loi et échelle du bruit, taux d’apprentissage, itérations |
| M05 | Random Survival Forest | Nombre d’arbres, taille minimale des feuilles, variables candidates |
| M06 | Gradient Boosting Survival | Objectif de survie, profondeur, sous-échantillonnage, taux et itérations |
| M07 | DeepSurv | Taille du réseau, pénalisation, dropout, graines et arrêt anticipé |
| M08 | DeepHit à événement unique | Discrétisation des durées, pondération de la perte de classement, architecture et graines |
| M09 | AFT linéaire à erreurs de Student | Échelle et degrés de liberté, dont 2, en intégrant la censure |
| M10 | Cox à noyau | Choix du noyau, largeur et pénalisation |

Pour un modèle de durée, fixe explicitement l’origine du temps, notamment si tu utilises le temps résiduel après J99. Pour AFT, représente un événement par une durée exacte et une censure à droite par une borne inférieure avec borne supérieure infinie. Inverse le sens des prédictions de durée pour obtenir un risque. Pour les courbes de survie, définis la réduction à un risque scalaire et compare les choix dans les plis internes.

**Contrôle de sortie.** Chaque modèle doit avoir sa propre ligne de résultats ou un blocage documenté et ouvert. L’échec d’une implémentation ne permet pas de condamner toute une famille.

## 8. Optimiser les hyperparamètres hors ligne

Exécute les trois méthodes et compare leur efficacité sur au moins un même problème avec des plis, un espace de recherche et des budgets comparables.

1. **GridSearch** pour une grille compacte, notamment les pénalités du Cox.
2. **RandomizedSearch** pour explorer les interactions entre paramètres.
3. **Optuna** avec `TPESampler(seed=42)`, `direction="maximize"`, `storage=None`, essais séquentiels et graines fixées. Utilise un budget dépassant la phase d’initialisation aléatoire du TPE. Vérifie le nombre d’essais réellement terminés.

Maximise le C-index moyen des plis internes. Dans chaque essai, réapprends toutes les transformations nécessaires. Contrôle l’arrêt anticipé sur des données internes. Fixe avant lancement les espaces, le nombre d’essais et le budget de calcul. Conserve les essais échoués et les courbes d’apprentissage. Compare score, stabilité, temps et écart entraînement-validation. Réserve un budget à chaque famille avant d’approfondir les meilleures.

**Contrôle de sortie.** Confirme les gains par validation externe imbriquée. Consigne les valeurs retenues et vérifie qu’un réentraînement avec ces paramètres fonctionne indépendamment du moteur de recherche.

## 9. Analyser les erreurs et la robustesse

Examine les paires comparables mal classées avec les prédictions OOF. Compare les résultats par âge, stade, nombre de visites et disponibilité des cinq tables longitudinales. Indique les effectifs, événements et paires comparables de chaque groupe. Signale les groupes trop petits pour conclure.

| Test à exécuter | Protocole |
|---|---|
| ECG incomplet dans l’essai | Masque `QRSINTERV` et `PRINTERV` en validation. Compare aussi à un réentraînement sans ces deux variables. |
| Visites manquantes | Masque les visites après J0 pour 25 % puis 50 % des patients de validation. Répète les tirages avec les mêmes masques pour chaque modèle. Teste aussi l’absence totale de visites. |
| Table indisponible | Masque chacune des tables à l’inférence, modèle figé. Compare aux ablations avec réentraînement de l’étape 6. |
| Changement de population | Rééchantillonne les mêmes patients pour tous les candidats, d’abord uniformément puis en surreprésentant les patients peu suivis. |
| Changement de schéma | Simule catégories inédites, colonnes constantes dans le train mais actives dans le test, colonnes entièrement manquantes et identifiants réordonnés. |
| Fuite d’information | Permute conjointement les couples `(PROGRESSDAY, PROGRESS)` entre patients à plusieurs reprises. Relance la procédure complète, sélection comprise. Le C-index moyen doit se rapprocher de 0,5. En cas d’écart persistant, enquête avant de poursuivre. |

Masque les observations brutes avant de recalculer tous les agrégats dérivés, y compris les dates et les indicateurs de présence. Pour chaque scénario, donne le score dégradé et le ΔC face à la même référence soumise au même scénario. Ces simulations sur le registre ne fournissent aucune mesure directe du score de l’essai clinique.

**Contrôle de sortie.** Pour toute fragilité, formule une correction, reviens à l’étape concernée et compare la nouvelle version à l’ancienne. Conserve les résultats négatifs.

## 10. Combiner les modèles et choisir la solution

1. Examine la matrice de corrélation des rangs OOF et le chevauchement des erreurs sur les paires comparables. Teste aussi des candidats moins performants individuellement qui corrigent des erreurs différentes.
2. Compare le meilleur modèle individuel, la moyenne simple des rangs et une moyenne pondérée. Évalue les combinaisons par paires puis à plusieurs modèles. Oriente d’abord tous les scores dans le sens du risque et traite les ex æquo avec des rangs moyens.
3. Construis les rangs dans chaque pli de validation. Pour l’inférence finale, calcule-les séparément par `STUDYTYPE`. Apprends les éventuels poids sur des prédictions OOF internes, puis évalue l’ensemble figé sur les patients externes.
4. Compare le gain moyen, son signe par répétition, son incertitude et sa tenue sous masquage. Utilise si possible un bootstrap apparié par patient, avec les mêmes poids pour les modèles et les répétitions. Distingue l’incertitude conditionnelle sur les prédictions de celle liée au réentraînement.

**Décision.** Choisis selon les résultats appariés et la robustesse. Si le classement dépend d’un pli ou d’un scénario, approfondis et signale l’incertitude. À performances indiscernables, privilégie la solution la plus stable et reproductible. Évite de régler les paramètres sur le classement public. Il ne couvre que 35 % du test et mélange les deux études.

## 11. Tenir le journal des expériences et afficher les résultats

**Le journal permet de reprendre la recherche après chaque interruption.** En mode `recherche`, crée `journal/` à la racine du projet, au même niveau que `brain/` et `novartis.ipynb`. Initialise les fichiers absents avec leurs en-têtes sans écraser un journal existant. Au début de chaque session, relis les dernières décisions, vérifie les exécutions incomplètes et rapproche les soumissions en attente de l’historique Kaggle.

| Emplacement | Unité de suivi | Utilisation |
|---|---|---|
| `journal/experiences.csv` | Une ligne par hypothèse ou variante | Suivre les essais prévus et comparer leurs résultats |
| `journal/executions.csv` | Une ligne par tentative sur un pli, une répétition et un scénario | Retrouver les paramètres, les scores et les erreurs |
| `journal/decisions.md` | Une entrée datée par décision ou modification du plan | Expliquer les choix et préparer la suite |
| `journal/suivi-kaggle.csv` | Une ligne par version candidate, mise à jour jusqu’au résultat | Relier la validation locale au score public |
| `journal/oof/` | Un fichier de prédictions hors pli par expérience, protocole, répétition et scénario | Rejouer les analyses d’erreurs et les combinaisons sans réentraîner |

**Conventions communes.** Utilise les mêmes identifiants partout. Attribue à chaque expérience un identifiant stable comme `EXP001` et garde le code de la trame, par exemple `V2` ou `M03`, dans `option`. Un changement d’hypothèse, de variables ou de configuration à comparer crée une nouvelle expérience. Une reprise à l’identique conserve son identifiant et ajoute une tentative. Stocke les CSV en UTF-8, avec virgule comme séparateur, point décimal, dates ISO 8601 en UTC et champs JSON correctement échappés. Laisse vide toute mesure indisponible. Préserve un zéro réellement mesuré.

### 11.1. Catalogue et synthèse · `journal/experiences.csv`

```csv
experience,creation_utc,etape,option,hypothese,reference,modele,modification,variables,parametres_json,protocole,source,etat,n_plis_valides,n_plis_prevus,cv_registre,ecart_type,delta_c,robustesse,duree_s,preuve,conclusion,prochaine_action
```

Inscris chaque piste **avant** de la tester, y compris les analyses descriptives, les contrôles et les nouvelles idées. Décompose les options regroupant plusieurs méthodes. Renseigne `reference` avec l’identifiant exact du comparateur. La référence constante V0 n’a pas de parent. Donne à `protocole` un identifiant qui relie la cohorte, la métrique et les partitions utilisées. Distingue dans `source` le registre réel, les données synthétiques et les résultats communautaires. Seules les mesures personnelles sur le registre alimentent le classement local.

Le tableau de synthèse du notebook doit afficher en premier les colonnes suivantes. Les deux lignes illustrent le format avant toute mesure. Ne les injecte pas automatiquement comme résultats.

| ID | Modèle | Modification | C-index CV | Écart-type | ΔC | Décision |
|---|---|---|---|---|---|---|
| EXP001 | Cox Ridge | Caractéristiques initiales | — | — | — | À tester |
| EXP002 | Cox Ridge | Ajout des antécédents à EXP001 | — | — | — | À tester |

Conserve dans `preuve` le lien vers les exécutions ou la cellule de contrôle. Précise la conclusion, sa portée et la prochaine action. Pour une analyse descriptive, garde les champs de score vides.

| État | Condition |
|---|---|
| À tester | Hypothèse enregistrée, aucun essai exploitable |
| En cours | Calcul commencé ou couverture partielle |
| Bloquée | Échec documenté après tentative de résolution, avec condition de reprise |
| À confirmer | Mesure préliminaire, comparaison incomplète ou instable |
| Réalisée | Analyse descriptive ou contrôle exécuté et commenté |
| Retenue | Comparaison complète et choix justifié par les mesures |
| Écartée après test | Comparaison complète, résultat défavorable documenté et périmètre précisé |
| Hors règlement | Restriction officielle identifiée et référencée, aucune exécution interdite |

### 11.2. Résultats détaillés · `journal/executions.csv`

```csv
execution,experience,reference,date_utc,protocole,version_code,version_donnees,environnement,source,phase,repetition,pli,seed_partition,seed_modele,scenario,tentative,variables,parametres_json,n_patients,n_evenements,n_paires,c_index,delta_c,duree_s,statut,erreur,fichier_oof
```

- Crée un identifiant `execution` unique. Enregistre la configuration réelle du pli, y compris les hyperparamètres retenus dans la boucle interne. Distingue les phases de débogage, d’optimisation interne et de validation externe. Une tentative échouée garde sa durée, le motif et un score vide.
- Pour chaque scénario, cinq plis répétés cinq fois donnent **25 résultats externes attendus** par expérience complète. Contrôle les couples (répétition, pli) et les patients couverts. Une exécution interrompue reprend les plis manquants. Conserve les tentatives antérieures et n’inclus qu’une réussite valide par couple et scénario. Si plusieurs réussites divergent, explique et résous l’écart avant de les agréger.
- Recalcule `cv_registre` sur le scénario `nominal` à partir des moyennes des plis de chaque répétition complète. Donne le même poids aux répétitions. `ecart_type` est l’écart-type empirique de ces moyennes, vide avec une seule répétition. Montre la couverture, par exemple 5/25, pour tout résultat provisoire. Ne présente pas cette dispersion comme un intervalle de confiance.
- Pour `delta_c`, calcule `C(candidat) − C(référence)` sur les mêmes patients. Vérifie protocole, partition, répétition, pli et scénario, y compris le tirage du masque. Agrège ces écarts appariés comme le C-index. Laisse le champ vide si la comparaison est impossible.
- Conserve les scénarios de robustesse séparés du score nominal. Résume dans `robustesse` les scores et les écarts sous masquage par scénario. Indique dans `duree_s` du catalogue le temps cumulé des exécutions nominales retenues. Garde les autres coûts dans le détail.

### 11.3. Prédictions hors pli · `journal/oof/`

Enregistre les risques de validation externe dans `journal/oof/{experience}/{protocole}/rep-{repetition}-{scenario}.csv.gz`. Donne un nom distinct à chaque tirage de masquage. Utilise les colonnes suivantes.

```csv
experience,protocole,repetition,pli,scenario,execution,USUBJID,risque
```

Conserve les identifiants en texte et vérifie exactement une prédiction finie par patient admissible, expérience, protocole, répétition et scénario complet. Aligne les prédictions par identifiant et par pli avant de comparer ou de combiner les modèles. Pour les analyses, rattache les cibles au train local sans les dupliquer dans les fichiers OOF. Ces fichiers restent strictement privés.

### 11.4. Décisions et changements de direction · `journal/decisions.md`

Ajoute une entrée en français après chaque comparaison significative, échec, blocage ou modification du plan. Conserve les conclusions antérieures et explique les éventuelles révisions. Utilise ce canevas.

```markdown
## [Date UTC] — [EXP…] — [Question ou modification]

**Constat.** Résultats mesurés, référence, dispersion, robustesse et limites.
**Interprétation.** Hypothèse expliquant le résultat et incertitudes restantes.
**Décision.** Choix motivé, écart éventuel à la trame et expériences affectées.
**Prochaine expérience.** Comparaison à réaliser, critère de décision et condition de reprise.
```

### 11.5. Soumissions · `journal/suivi-kaggle.csv`

```csv
date_utc,experience,empreinte_notebook,modele,cv_registre,robustesse,kernel,version,statut,submission_ref,score_public,message,maj_utc,erreur
```

Reprends exactement le schéma de `brain/setup-kaggle.md`. Crée la ligne avec l’expérience, l’empreinte de la copie figée et `date_utc`, puis complète-la à chaque changement d’état en actualisant `maj_utc`. Utilise les statuts définis dans le guide Kaggle. Conserve le C-index local et la robustesse mesurés au moment du choix. Identifie la version par le couple `kernel` et `version`. La référence de soumission `submission_ref` est distincte. Un essai privé sans classement garde sa référence de soumission et son score public vides.

Avant l’appel de soumission, enregistre l’intention et un message unique, par exemple `EXP002-v3`. En cas de coupure, recherche d’abord ce message dans l’historique. Ne renvoie pas une soumission incertaine. Dans la vue Kaggle du notebook, affiche **expérience, version, C-index local, score public, écart et statut**. Calcule l’écart comme `score_public − cv_registre` seulement si les deux valeurs sont présentes. Les populations diffèrent. Cet écart ne permet pas de déduire le score de l’essai clinique.

### 11.6. Tableau de bord dans `novartis.ipynb`

Au début du mode recherche, affiche une synthèse des essais passés. Actualise-la après chaque série de résultats à partir du journal. Sépare les protocoles non comparables. Si une vue manque de données, indique ce qui reste à mesurer et continue les autres analyses.

| Vue | Contenu à afficher |
|---|---|
| Progression | C-index de chaque expérience dans l’ordre des essais et meilleur score confirmé à cette date |
| Classement | Score moyen par modèle, dispersion entre répétitions, gain apparié, référence et couverture |
| Modèles et variables | Heatmap du C-index par famille de modèles et groupe de variables, avec les cases non testées laissées vides |
| Complémentarité | Heatmap des corrélations de Spearman des rangs OOF sur les mêmes patients, calculées par pli puis résumées |
| Ablations | Effet du retrait de chaque bloc après réentraînement, avec convention de signe et référence explicites |
| Validation et Kaggle | Nuage de points du score public en fonction du C-index local, annoté par expérience et version |
| Coût de calcul | C-index en fonction du temps, à budget de validation et environnement comparables |
| Avancement | Nombre de pistes par état, expériences à reprendre, erreurs à résoudre et prochaine action |

### 11.7. Reprise, confidentialité et contrôles

- Écris les mises à jour de façon atomique et évite les écritures concurrentes. Vérifie les en-têtes et les identifiants avant toute fusion. Si le format d’un journal existant diffère, conserve son historique et documente la migration.
- Ajoute `journal/oof/`, les données brutes, les secrets et tout résultat individuel au `.gitignore`. Garde les journaux agrégés dans le projet privé. Ne transfère aucun de ces fichiers dans `kaggle-submit/`. Le mode `soumission` doit pouvoir s’exécuter avec un répertoire de recherche entièrement absent.
- Vérifie le démarrage avec un journal vide, la reprise après interruption, les doublons, les erreurs, les scores absents ou nuls, les changements de protocole et l’absence de soumissions. Exclus les mesures invalidées, les essais internes et les scores fictifs des comparaisons finales.

Automatise le rapprochement entre le catalogue prévu et les résultats. Vérifie que chaque piste a un état. Pour une décision de sélection ou de rejet, exige les scores réels de la variante et de sa référence sur les mêmes couples (répétition, pli), la couverture de toutes les répétitions prévues, les écarts appariés et la justification. La référence constante V0 se vérifie directement par sa valeur attendue. Affiche les identifiants manquants et les blocages à chaque reprise. Corrige tout écart avant d’annoncer une couverture complète.

**Contrôle de sortie.** Donne le nombre de pistes prévues, mesurées, retenues, écartées après test, incomplètes, bloquées et hors règlement. Ne conclus jamais que toutes les pistes ont été testées s’il en reste une admissible sans mesure. Distingue l’état du plan de recherche et l’état de préparation du CSV.

## 12. Vérifier la réexécution Kaggle et le livrable

La limite de neuf heures s’applique à l’exécution du notebook soumis. Répartis l’exploration sur plusieurs sessions si nécessaire. Mesure les coûts et prévois une marge pour le test caché. Ne transforme pas la limite du mode soumission en motif d’abandon d’une méthode sans essai.

- [ ] Fige la représentation, les hyperparamètres, les graines et les poids effectivement validés. Vérifie la méthode de réentraînement sur tout le registre ou d’agrégation des modèles de plis.
- [ ] Sélectionne par défaut le mode `soumission`. Relance toutes les cellules depuis un noyau vierge avec Internet désactivé. Vérifie **Save & Run All** sur Kaggle si accessible et note l’environnement réellement testé, CPU ou GPU, les versions et le temps total.
- [ ] Lis les fichiers de test à chaque exécution. Vérifie les cas sans visite, les colonnes inédites ou absentes et la taille variable du test. N’utilise aucun identifiant codé en dur.
- [ ] Aligne les prédictions sur `sample_submission.csv` par `USUBJID`. Vérifie que les identifiants correspondent exactement à ceux de `test.csv`.
- [ ] Écris puis relis `/kaggle/working/submission.csv` en UTF-8. Vérifie les deux colonnes `USUBJID,prediction` dans cet ordre, une ligne par patient, aucun doublon, aucune valeur manquante ou infinie et le sens du risque.
- [ ] Termine par le tableau des modèles, l’apport J0–J99, les ablations, les résultats sous masquage, les choix justifiés, les limites, les écarts à la trame et la liste des essais encore ouverts. Indique où le notebook a réellement tourné.
- [ ] En mode `soumission`, vérifie l’exécution sans les dossiers `brain/` et `journal/`. Retire de la copie transférée les sorties de cellules, les artefacts de recherche et les prédictions individuelles.
- [ ] Pendant la session Codex dans VS Code, applique `brain/setup-kaggle.md` pour tout envoi explicitement autorisé. Garde le notebook privé. Enregistre le numéro de version, la référence de soumission et le score public dès qu’ils sont disponibles. Si une opération reste en cours, consigne la prochaine action avant de terminer.

## Références de vérification

Ces liens servent à la préparation. Le notebook doit pouvoir s’exécuter sans les consulter.

- [Présentation et métrique du concours](https://www.kaggle.com/competitions/novartis-breastcancer/overview), [données](https://www.kaggle.com/competitions/novartis-breastcancer/data), [règlement](https://www.kaggle.com/competitions/novartis-breastcancer/rules) et [précisions sur l’événement](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769535), repris dans `brain/context.md`.
- [C-index dans lifelines](https://lifelines.readthedocs.io/en/latest/lifelines.utils.html#lifelines.utils.concordance_index), [modèles de Cox pénalisés](https://scikit-survival.readthedocs.io/en/stable/user_guide/coxnet.html) et [XGBoost AFT](https://xgboost.readthedocs.io/en/stable/tutorials/aft_survival_analysis.html).
- [Prévention des fuites](https://scikit-learn.org/stable/common_pitfalls.html) et [validation imbriquée](https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html).
- [Stockage en mémoire d’Optuna](https://optuna.readthedocs.io/en/stable/reference/generated/optuna.create_study.html), [reproductibilité](https://optuna.readthedocs.io/en/stable/faq.html), [dépendances de Kaggle](https://github.com/Kaggle/docker-python/blob/main/kaggle_requirements.txt) et [versions des images CPU et GPU](https://github.com/Kaggle/docker-python/releases).
