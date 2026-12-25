# Décisions de recherche

## 2026-12-25T15:42:28+00:00 — EXP001–005 — Population et contrôle temporel

**Constat.** 606 événements et 540 censures du registre, J100–2515. 24 lignes ont une réponse ou un motif sans fin. Six fins MED et deux RAD précèdent le début.

**Interprétation.** Un renseignement sans date de disponibilité peut contaminer J0. Absence de ligne et absence de traitement diffèrent.

**Décision.** Garder tous les patients. Ne compter les débuts datés que jusqu’à la borne. Masquer fins invalides, réponses et motifs associés. Agréger les doublons journaliers par médiane. J0 exclut les agrégats de suivi.

**Prochaine expérience.** Comparer les blocs datés sur les mêmes plis et isoler la dépendance au suivi.

## 2026-12-25T15:43:03+00:00 — EXP006–014 — Le suivi structure-t-il les groupes ?

**Constat.** S(365) estimée depuis J99 à 0,765 pour 680 dossiers sur cinq tables, 0,768 pour 466 autres. Recouvrement UMAP 55 %.

**Interprétation.** La proximité des deux courbes à un an ne tranche pas la valeur des mesures. Les groupes sont peu séparés.

**Décision.** Comparer projections et mesures originales dans chaque pli. Ne réutiliser aucun objet ajusté sur la cohorte pour prédire.

**Prochaine expérience.** Cinq répétitions de cinq plis, pénalité Cox moyenne par événement fixée à 1, aucun choix selon les plis externes pour V0–V7.

## 2026-12-25T15:45:02+00:00 — EXP020–027 — Apport à J99

**Constat.** V0–V7 sur 25 plis chacun. V1 0,61337, V2 0,62795, V3 0,62890, V4 0,62596, V5 0,62535, V6 0,62184, V7 0,61418. V3 moins V2 = +0,00095, positif sur 3 répétitions sur 5.

**Interprétation.** Gain modeste de la sécurité. L’accumulation de mesures peut diluer le signal. Les alertes BLAS sur Mac ont motivé un recalcul par produit scalaire, identique à 1e-10 pour les risques.

**Décision.** Examiner V3 comme référence à soumettre après contrôles de robustesse, sans conclure qu’elle est supérieure à V2. Avancer les tests nécessaires à l’envoi avant l’étape 9 complète.

**Prochaine expérience.** Ablations sur V7. Pour nombre, récence et catégories déjà dans V2, comparer à V2 sans tables antérieures. Tester les masques et les permutations.

## 2026-12-25T15:46:02+00:00 — EXP023 — Première référence privée

**Constat.** C-index registre 0,62890 ± 0,00353 entre répétitions, 0,62944 sans PR/QRS et 0,62819 sans aucune visite. Douze permutations donnent 0,49866. Sans PriorMED à l’inférence, 0,61239.

**Interprétation.** L’historique est déterminant. V3 ne dépend pas du calendrier des visites de suivi. Le gain sur J0 est fragile.

**Décision.** Envoyer V3 pour mesurer le transfert de cette référence simple avec risque continu. Autorisation limitée à la session. Trois envois disponibles au premier contrôle.

**Prochaine expérience.** Vérifier le résultat public. Comparer à une famille non linéaire et à des trajectoires ciblées sans régler sur le score public.

## 2026-12-25T15:49:04+00:00 — EXP022–023 — Noms de scénarios sur APFS

**Constat.** Les chemins ecg et ECG coïncident sur un disque insensible à la casse. Les scores du premier scénario restaient enregistrés.

**Interprétation.** Les risques archivés du premier masque devaient être régénérés. Le scénario nominal et la soumission sont indépendants.

**Décision.** Invalider les 50 tentatives concernées, réécrire sous ecg_intervalles puis vérifier les scores identiques et les identifiants d’exécution.

**Prochaine expérience.** Relecture systématique de toutes les OOF avant intégration.

## 2026-12-25T15:50:49+00:00 — EXP030–141 — Valeur des blocs et choix des familles

**Constat.** Cox V2 avec détériorations 0,63061, maximum 0,63027, durées antérieures 0,63016. Cox V7 perd 0,01212 sans PriorMED. CatBoost V7 0,63033, baisse de 0,00688 sans PriorMED et de 0,00403 sans VS. Les cinq projections sur V4 ont des Δ de −0,00290 à +0,00031.

**Interprétation.** Les constantes vitales aident davantage les arbres dans cette configuration. Une élimination générale serait injustifiée. La sélection par permutation gagne 0,00052 sur V4.

**Décision.** Comparer un noyau clinique enrichi restreint. Erreur Coxnet pli 4 résolue avec chemin décroissant à alpha terminal identique. Pour les moyennes neuronales utiliser les sommes de rangs avant division, les anciennes tentatives sensibles aux arrondis sont invalidées.

**Prochaine expérience.** Évaluer les modèles sur le transfert simulé. Le choix du bloc enrichi à partir des plis externes rend son estimation exploratoire.

## 2026-12-25T15:50:49+00:00 — EXP102–236 — Familles et transfert

**Constat.** Sur V4, CatBoost 0,62886, forêt 0,62139, AFT XGBoost 0,62034, DeepSurv 0,60778 et DeepHit 0,59938. AFT Student passe de 0,62550 à 0,63385 sur le bloc enrichi, CatBoost de 0,62886 à 0,63285.

**Interprétation.** La représentation modifie le classement. Les réseaux compacts progressent, sans rattraper les modèles réguliers. Le gain V3 contre V2 change de signe avant J730.

**Décision.** Explorer à la fois les poids de pénalisation et la sensibilité de la représentation aux données manquantes.

**Prochaine expérience.** Comparer la combinaison de scores de risques hétérogènes avec pondération apprise sans cible externe.

## 2026-12-25T15:53:18+00:00 — EXP023 — Résultat public v1

**Constat.** Soumission 60452323 acceptée, public 0,66. Écart affiché avec le registre +0,03110. Score arrondi.

**Interprétation.** Deux domaines et un sous-échantillon public. Impossible de reconstituer la composante essai.

**Décision.** Conserver le modèle comme point de comparaison. Ne pas adapter le réglage à ce score.

**Prochaine expérience.** Tester une distribution de temps à queues épaisses et retirer les mesures brutes initiales sensibles aux pratiques de recueil.

## 2026-12-25T15:53:18+00:00 — EXP150–152 — Réglage interne

**Constat.** Huit essais par moteur dans chacun des 25 plis, trois sous-plis. Grille 0,62351, aléatoire 0,62329, TPE 0,62411, contre 0,62596 fixe.

**Interprétation.** La sélection peut ajouter de la variance et la grille n’incluait pas exactement 1.

**Décision.** Conserver le réglage de départ comme référence. Une grille recentrée reste à comparer.

**Prochaine expérience.** Examiner les procédures ancrées à 1 et les tests nuls.

## 2026-12-25T15:53:18+00:00 — EXP245 — Deuxième candidature

**Constat.** Student à deux degrés de liberté, échelle 1 et L2 0,5. C registre 0,63592 ± 0,00228, gain sur EXP023 +0,00702 dans cinq répétitions. Sous suivi incomplet ×4, gain moyen +0,00410. Sans visites 0,63316. Sans PriorMED 0,61513. Douze permutations 0,49594.

**Interprétation.** L’intervalle bootstrap conditionnel de Δ [−0,00343, +0,01735] recouvre zéro. Choix exploratoire après examen des plis. Les variations ordinales peuvent mieux se transférer que les mesures brutes.

**Décision.** Soumettre cette hypothèse distincte après vérification privée, sans prétendre à un gain certain.

**Prochaine expérience.** Tester les rangs avec CatBoost, qui semble moins sensible à la perte de PriorMED.

## 2026-12-25T16:00:01+00:00 — EXP245 — Résultat public v2

**Constat.** Référence 60452519, score public 0,67, écart +0,03408 avec le registre. V1 était à 0,66.

**Interprétation.** L’arrondi et le mélange des études empêchent une inférence par domaine. L’ordre ne garantit pas celui du classement privé.

**Décision.** Poursuivre la comparaison des ensembles selon la robustesse locale.

**Prochaine expérience.** Privilégier les composants moins sensibles au manque de détails PriorMED.

## 2026-12-25T16:00:01+00:00 — EXP202–229 — Contrôles négatifs et variantes

**Constat.** Sous bruit, une sélection globale produit +0,0070 et +0,0051 sur deux partitions alors que la sélection réapprise perd 0,0029 et 0,0037. Les six premières permutations de la grille donnent 0,49033, puis 0,49945 sur les 24 suivantes. La double pénalité des historiques détaillés et mesures atteint 0,63031 contre 0,62596. Le contraste de grade atteint 0,62853.

**Interprétation.** Le signal de sélection invalide persiste en changeant les plis. Un réglage de pénalités distinctes pourrait améliorer la stabilité.

**Décision.** Séparer strictement les contrôles du classement. Aucun champ masqué décodé. Le HR de grade, issu du tableau 2 d’Aliyev et coll., DOI 10.3390/medicina62030488 sous CC BY 4.0, reste un diagnostic exploratoire sans effet sur la soumission.

**Prochaine expérience.** Tester une pénalité par bloc imbriquée sur les représentations finalistes, en conservant le comparateur fixe.

## 2026-12-25T16:00:01+00:00 — EXP300–336 — Réduire les détails des traitements

**Constat.** CatBoost enrichi profondeur 2 donne 0,63441. Remplacer les codes de traitement antérieur par une synthèse temporelle donne 0,63916. Retirer les mesures brutes initiales donne 0,64113 ± 0,00343. Sans PriorMED à l’inférence, 0,63561. Les cinq graines EXP336 donnent 0,63877 sur la version avec mesures initiales.

**Interprétation.** La récence et les fins attestées peuvent être plus transportables que les détails. Le nombre de débuts documentés diffère du dénominateur de la proportion de fins connues, lequel inclut aussi six fins seules.

**Décision.** Conserver le résumé à J0 et les détériorations pour le composant CatBoost. Après 125 faux départages de paires comparables sur rangs normalisés, sommer les rangs avant division. Recalcul des 25 plis de 336, tentatives précédentes archivées.

**Prochaine expérience.** Analyser la complémentarité avec EXP245.

## 2026-12-25T16:00:01+00:00 — EXP340–350 — Troisième candidature

**Constat.** EXP346 0,64561 ± 0,00281. Rangs 2/1 vs parts égales 0,64558. Retrait de PriorMED 0,63532 contre 0,63271, absence totale de visites 0,64015 contre 0,64095. Gain contre CatBoost seul positif 5/5, bootstrap [−0,00002, +0,00885]. Gain contre Student +0,00969, bootstrap [0,00107, 0,01956]. Douze permutations 0,49705. Recalcul de tous les rangs à l’identique.

**Interprétation.** Les poids fixes ont été comparés sur les plis externes. Le gain sur CatBoost est incertain. La recherche interne des poids reste proche à 0,64500.

**Décision.** Soumettre EXP346 au titre de la complémentarité et de la résistance au manque de traitements antérieurs. Cette décision ne concerne pas la sélection finale.

**Prochaine expérience.** Vérifier la réexécution privée. Suivre le score sans reconstituer celui de l’essai.

## 2026-12-25T16:02:56+00:00 — EXP193 — Intégrité de la recherche

**Constat.** Reprise depuis 20 308 tentatives, sans ajout de doublon. Contrôle de 12 575 scores externes par relecture OOF. Nouvelle exécution du mode recherche en 55,62 s avec ce journal. Démarrage à vide et reprise V0 5 puis 25 vérifiés séparément.

**Interprétation.** Le temps de reprise ne représente pas le coût d’un réentraînement complet. Les tentatives invalidées restent conservées.

**Décision.** Conserver le code autonome et le verrou uv. Les OOF et les plis demeurent privés et exclus de Git.

**Prochaine expérience.** Relire le journal avant toute reprise, vérifier les nouvelles tentatives et l’historique de soumission.
