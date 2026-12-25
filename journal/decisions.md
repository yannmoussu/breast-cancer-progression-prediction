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

## 2026-12-25T16:06:35+00:00 — EXP346 — Résultat public v3 et position

**Constat.** Le 25 décembre à 16 h 04 UTC, 0,69, rang affiché 3 238 sur 3 874 équipes, 625 équipes affichées à 0,69, médiane 0,70. Référence 60452877. Écart sur CV +0,04439, contre +0,03408 pour v2 et +0,03110 pour v1. Quota consommé 3/3.

**Interprétation.** Le rang public dépend du sous-échantillon et de la précision du classement. Trois valeurs arrondies ne suffisent pas à estimer les deux composantes ni la performance privée.

**Décision.** Conserver le mélange comme référence. Sélection finale inchangée. Aucun réglage guidé par le rang. Les trois exécutions privées CPU, Internet coupé, ont pris 6,41 s, 6,72 s et 12,46 s de calcul pour les six lignes visibles selon les journaux Kaggle.

**Prochaine expérience.** Contrôler le transfert à un suivi moins régulier et le coût de la sélection de représentation.

## 2026-12-25T16:06:35+00:00 — EXP351–354 — Sensibilité au calendrier et à la sélection

**Constat.** Retirer la moitié des jours après J0 donne 0,63418 pour Student, 0,63750 pour CatBoost et 0,64232 pour leur combinaison. Sélection conjointe dans 3 sous-plis, 20 configurations dont des extrémités redondantes, 1 500 évaluations internes. C externe 0,64434 ± 0,00139, gain +0,00321 sur EXP334, 4 répétitions sur 5.

**Interprétation.** La sélection reste intéressante, même si les variantes avaient été repérées sur le registre. La perturbation du calendrier fragilise tous les candidats finaux.

**Décision.** Conserver le mélange fixe et le contrôle de sélection imbriquée comme deux expériences séparées. La simulation ne mesure pas l’essai.

**Prochaine expérience.** Tester la compression logarithmique des récences et durées, une pénalité par bloc imbriquée et la sensibilité par horizon.

## 2026-12-25T16:06:35+00:00 — EXP002 — Contrôle Optuna sur la machine Kaggle

**Constat.** API officielle des pages et du forum consultée de nouveau, métrique et limites conformes aux références. Le notebook v3 classé ne charge aucun optimiseur en soumission.

**Interprétation.** Les versions locales et distantes diffèrent. L’import local ne garantit pas la disponibilité sur Kaggle.

**Décision.** Autoriser dans la prochaine copie privée uniquement le diagnostic isolé de recherche Optuna, sans créer de journal distant ni utiliser un essai pour prédire. Conserver le mode soumission pour le réentraînement et le même EXP346. Aucun envoi au classement supplémentaire.

**Prochaine expérience.** Vérifier le journal de sortie Kaggle, les trois essais et la présence du CSV. Repasser le drapeau de diagnostic à faux dans la version de travail.

## 2026-12-25T16:10:16+00:00 — EXP002 — Vérification Kaggle du diagnostic isolé

**Constat.** Version privée 4 terminée sur CPU sans Internet. Optuna 5.1.0, les trois essais synthétiques ont abouti. CSV relu par le notebook pour les six lignes en 12,0 secondes de calcul. Le modèle reste EXP346.

**Interprétation.** Contrôle de compatibilité indépendant des résultats prédictifs.

**Décision.** Drapeau désactivé dans la version locale. La ligne PRÊTE sans référence de soumission ni score signifie que le test privé est clos. Aucun quatrième envoi au classement.

**Prochaine expérience.** Recontrôler les versions après changement de l’image Kaggle.

## 2026-12-25T16:10:16+00:00 — EXP355–358, EXP361–362 — Neuf durées et récences, douze niveaux et évolutions

**Constat.** Sur échelle log1p, Student atteint 0,63381 et Cox 0,63156. Avec les 12 variables de suivi, 0,63177 et 0,62973. En durées brutes avec suivi, 0,63402 ± 0,00286 et 0,63149 ± 0,00305. Perte 5/5 contre les références 245 et 244 dans cette dernière comparaison.

**Interprétation.** Changer d’échelle n’explique pas la dégradation associée au bloc ajouté. Interaction des deux choix de −0,00014 et +0,00012 pour Student et Cox.

**Décision.** Conserver le suivi sous forme de détériorations dans ces deux modèles. Les niveaux isolés ou une autre régularisation sont des hypothèses distinctes.

**Prochaine expérience.** Étudier une contraction du suivi vers J0, en tenant compte du nombre de jours observés.

## 2026-12-25T16:10:16+00:00 — EXP359–360 — Pénalité de bloc et perte de visites

**Constat.** Choisir un facteur sur trois sous-plis dans {1, 2, 4, 8, 16} donne 0,63247, +0,00216 contre le facteur 2, gain 5/5. La borne 16 est sélectionnée 14 fois sur 25. Sous masquage de 50 % des jours après J0, le mélange perd 0,00449 avant J365, 0,00082 entre J365 et J729, puis 0,00470.

**Interprétation.** Le choix du facteur semble toucher un plateau. Les paires précoces représentent 45,6 % des paires admissibles et expliquent 61,3 % de la perte globale du mélange.

**Décision.** Isoler la recherche de pénalité et le diagnostic par horizon. Ne pas convertir ces diagnostics en pondérations choisies sur les plis externes.

**Prochaine expérience.** EXP363–366, mesurer la variabilité de la configuration de CatBoost. EXP367 étend la grille à 128. EXP368 mesure la complémentarité par horizon.

## 2026-12-25T16:12:47+00:00 — EXP363–368 — Stabilité des finalistes

**Constat.** CatBoost compact 0,64113. Cinq graines 0,64096, profondeur 1 ou 3 à 0,63851 et 0,63861, arrêt à 110 arbres à 0,63894. Pénalité Cox étendue à 128, 0,63178 contre 0,63247. Huit changements sur 25, sept pertes. Gain du mélange vs CatBoost positif 5/5 dans les trois intervalles de temps même après retrait de jours.

**Interprétation.** La variance observée entre plis n’est pas résolue par ces cinq graines. La meilleure pénalité interne peut surajuster les sous-plis. Dès J730, face à Student, le mélange passe de +0,00325 à −0,00085 sous retrait.

**Décision.** Garder les réglages actuels comme témoins. Ni le choix de profondeur ni le choix du poids n’ont été validés dans l’essai.

**Prochaine expérience.** Évaluer une perte de classement censurée, puis vérifier l’hétérogénéité du gain selon le recueil de PriorMED.

## 2026-12-25T16:12:47+00:00 — EXP369–374 — Apprentissage linéaire par paires

**Constat.** Sur les blocs de Student puis de CatBoost, 0,63545 et 0,63407 avec L2 de 0,5. À 0,1, 0,63033 et 0,63003. Poids égal par premier événement à 0,5, 0,63352 et 0,63388. Des avertissements de matmul sur le Mac ont motivé une réécriture avec np.dot. Les 150 plis réentraînés sans avertissement ont exactement les mêmes prédictions et concordent avec lifelines.

**Interprétation.** La perte lisse donne des résultats proches de Student sur sa représentation. La pénalité plus faible diminue les scores dans ce périmètre.

**Décision.** Conserver le code numérique vérifié et comparer à une version non linéaire. Les premières sorties ont été validées sans remplacement.

**Prochaine expérience.** EXP375–376, objectif par paires dans XGBoost.

## 2026-12-25T16:12:47+00:00 — EXP377 — Le mélange gagne-t-il pour tous les profils de recueil ?

**Constat.** 622 patients ont une ligne de traitement antérieur, 524 n’en ont pas. Contre CatBoost, le duo gagne 0,00999 lorsque les deux ont une ligne, perd 0,00299 lorsqu’aucun n’en a et gagne 0,00379 sur les paires croisées. Après masquage, les paires croisées expliquent 88,2 % de la perte globale.

**Interprétation.** Une absence de ligne ne prouve pas une absence de traitement. Les rangs relatifs du duo changent aussi quand le dossier individuel reste identique.

**Décision.** Comparer les poids CatBoost sur six avec et sans ligne, 4/6, 3/6 ou 3/4, au témoin 4/4. Rangs calculés dans le pli entier, sans séparer les deux groupes.

**Prochaine expérience.** EXP378 à EXP380, poids fixes. EXP381, sélectionner ces couples dans trois sous-plis du train uniquement.

## 2026-12-25T16:13:29+00:00 — EXP375–376 — Classement par paires dans XGBoost

**Constat.** À 170 arbres, taux 0,06 et L2 de 4, profondeur 1 à 0,63516 ± 0,00387 et profondeur 2 à 0,63397 ± 0,00434. Les deux objectifs ont une direction vérifiée. Le gradient et la majoration de courbure sont contrôlés par différences finies.

**Interprétation.** L’optimisation directe d’une approximation du C ne suffit pas à dépasser le Cox de CatBoost sur ces mêmes variables. Corrélations 0,930 et 0,902 avec celui-ci.

**Décision.** Tester la complémentarité du premier réglage et de la logistique linéaire avant toute conclusion sur leur utilité.

**Prochaine expérience.** EXP383 à EXP386, substitution ou troisième composante à poids fixes.

## 2026-12-25T16:14:26+00:00 — EXP378–381 — Faut-il moduler les poids selon PriorMED ?

**Constat.** Réduire le poids de Student à zéro en l’absence de ligne et l’augmenter à la moitié autrement donne 0,64731 ± 0,00407. Gain de 0,00170 sur EXP346, intervalle bootstrap conditionnel [−0,00124, +0,00486]. Sans visites, 0,64227. Sans PriorMED, 0,63561. La procédure choisissant dans trois sous-plis donne 0,64649 ± 0,00372, Δ +0,00088, 4/5 gains.

**Interprétation.** La formulation de la règle utilise un constat issu des mêmes plis. La dispersion est supérieure à celle du mélange fixe. Même la sélection imbriquée reste exploratoire.

**Décision.** Conserver le modèle v3 comme référence de soumission. EXP379 est une piste locale, non soumise et non confirmée.

**Prochaine expérience.** EXP382 mesure la perte partielle de dossiers. Rétablir l’équilibre entre familles en complétant les comparaisons de réductions et de stabilité.

## 2026-12-25T16:14:26+00:00 — EXP383–386 — Complémentarité du classement direct

**Constat.** Substitutions à 0,64473 et 0,64281. Ajout d’une composante à 0,64533 ou 0,64506. Témoin à 0,64561.

**Interprétation.** Les poids fixes ne font pas ressortir d’avantage moyen sur ce registre.

**Décision.** Garder les quatre comparaisons sans modifier le modèle de référence.

**Prochaine expérience.** Vérifier la stabilité des supports L1 ainsi que le choix interne d’une réduction temporelle.

## 2026-12-25T16:16:06+00:00 — EXP388–395 — Reprise des Coxnet après convergence incomplète

**Constat.** L’ajustement à une seule pénalité a atteint la limite de 100 000 itérations dans certaines partitions des configurations 388, 389, 391 et 393. Les réglages 390, 392, 394 et 395 ont été inclus dans la même série.

**Interprétation.** L’arrêt du solveur ne permet pas de classer ces réglages. Le contrôle sur les quinze premiers plis avec deux valeurs de pénalité montre que le chemin stabilise le problème.

**Décision.** Archiver les huit séries initiales, 200 lignes et 40 fichiers, puis repartir de quatre fois la pénalité cible, puis du double, puis de la cible. Exclure les précédentes de toute agrégation. Toute nouvelle alerte lève une erreur.

**Prochaine expérience.** Comparer à la référence et mesurer la stabilité des supports après vérification de chaque risque.

## 2026-12-25T16:16:53+00:00 — EXP382, EXP396 — Perte partielle et sélective de l’historique médicamenteux

**Constat.** Sur 100 masques uniformes à 25, 50 et 75 %, EXP379 devance EXP346 dans 98, 95 et 92 cas. À 50 %, C de 0,63887 contre 0,63688. À nombre constant de dossiers retirés, 311, la perte privilégiant les dossiers longs donne 0,63694 contre 0,63430, celle des courts 0,64144 contre 0,64012.

**Interprétation.** La quantité d’information supprimée varie selon le mécanisme. Les 100 tirages n’apportent pas 100 cohortes indépendantes et ne révèlent pas les pratiques de l’essai.

**Décision.** Garder les scénarios séparés du score nominal. Utiliser le gain d’EXP379 comme hypothèse à répliquer.

**Prochaine expérience.** Étendre le contrôle aux domaines du registre et à la sélection interne avec perturbations des historiques.

## 2026-12-25T16:16:53+00:00 — EXP387–395 — Réduction DeepHit et stabilité de la sélection Coxnet

**Constat.** DeepHit choisit 18 fois la moyenne des fonctions de répartition et 7 fois l’opposé de la survie intégrée. Ces 7 changements diminuent le C externe. Moyenne 0,59816 contre 0,59938. Pour les Coxnet sur V4, alpha de 0,015 à 0,05, L1 de 0,25 à 1. Le meilleur des sept nouveaux scores V4 est 0,62828. Lasso enrichi 0,63316 ± 0,00668, 37,24 coefficients non nuls en moyenne, 10 communs aux 25 plis, Jaccard 0,562.

**Interprétation.** L’importance des variables sélectionnées varie avec le découpage. Les mêmes risques ont été reproduits sur 250 plis pour contrôler les supports, après correction de la convergence.

**Décision.** Garder les configurations et leurs dispersions dans le journal. Préférer les témoins plus stables pour la soumission actuelle.

**Prochaine expérience.** Évaluer la sensibilité des coefficients retenus à la disparition de blocs sur un futur protocole défini avant l’analyse.

## 2026-12-25T16:19:06+00:00 — EXP027, 108, 361, 362, 365, 367, 376, 387 — Arbitrage sur les configurations mesurées

**Constat.** Ces huit variantes sont en recul dans au moins quatre répétitions et ne gagnent dans aucune. Couverture 25/25, comparateurs et écarts visibles dans le catalogue. Le cas le plus proche est l’extension de la grille de pénalité à −0,00069.

**Interprétation.** Critère descriptif pour choisir la suite de cette campagne. Les répétitions ne constituent pas cinq échantillons indépendants.

**Décision.** Écarter ces huit configurations précises du prochain envoi. Aucune exclusion générale d’une famille. Les OOF et tentatives sont conservées.

**Prochaine expérience.** Réouvrir la comparaison si le groupe de variables, la population ou le protocole change.

## 2026-12-25T16:19:06+00:00 — EXP193 — Consolider la reprise avant réutilisation

**Constat.** L’audit a reproduit une interruption entre la sauvegarde du détail et celle de la synthèse, suivie d’une mauvaise attribution des paramètres. Une modification du code seul pouvait également laisser passer le cache.

**Interprétation.** Les scores contrôlés ne suffisent pas à établir l’identité de la configuration.

**Décision.** Vérifier le paramétrage dès la première réussite, puis les données, le code enregistré, les versions et les fichiers OOF. L’adoption initiale des archives privées intervient après recalcul des scores et examen du code des agents.

**Prochaine expérience.** Valider le refus de paramètres modifiés, le redémarrage vierge et la réexécution depuis les archives. Sur un clone sans OOF privées, séparer le recalcul du journal original.

## 2026-12-25T16:19:35+00:00 — EXP346 — Vérifier la copie consolidée sans envoi au classement

**Constat.** Le journal et la CLI concordent sur les trois soumissions terminées. Aucun crédit restant. Les 13 825 scores de validation et 500 scores de diagnostic avec OOF ont été recalculés. Le mode soumission sans journal reproduit le CSV local à l’octet près.

**Interprétation.** Les cellules de recherche et les contrôles de reprise ont évolué depuis les versions 3 et 4. Le choix du modèle et la sortie restent inchangés.

**Décision.** Exécuter une seule fois la copie finale en privé sur CPU sans Internet. Aucun envoi au classement, même après un changement de date. Ne pas modifier la sélection finale.

**Prochaine expérience.** Vérifier succès du noyau, chemin du CSV et concordance de l’empreinte avec le notebook livré.

## 2026-12-25T16:22:31+00:00 — EXP193, EXP346 — Validation de la livraison après test d’interruption

**Constat.** La version 5, CPU Kaggle hors ligne, Python 3.13.18, CatBoost 1.2.10, a validé six lignes en 12,63 secondes. Reprise locale en 56,29 s. Un nouveau test de coupure a montré un résumé de robustesse vide après interruption entre la sauvegarde du détail et celle du catalogue.

**Interprétation.** Les OOF et les réglages soumis restent intacts. Le scénario de reprise et la mise à jour des contrôles dans un nouveau journal ont été corrigés. Double vérification sur un journal temporaire.

**Décision.** La livraison à 165 cellules diffère de la version 5 par quatre cellules dédiées à la recherche. Nouvelle vérification technique privée du fichier corrigé, sans soumission supplémentaire. CSV de soumission identique sur le Mac.

**Prochaine expérience.** Rapprocher le SHA de la livraison et de la copie gelée, vérifier le statut privé et la présence du fichier.

## 2026-12-25T16:24:29+00:00 — EXP190–193, EXP346 — Contrôles de livraison et reprise

**Constat.** Le 25 décembre 2026 à 16 h 22 UTC, 3 243 sur 3 881 équipes, 629 équipes à 0,69, médiane 0,70. Trois envois classés sur trois, terminés. La v6 privée correspond au SHA-256 du notebook local inscrit dans le suivi. Python 3.13.18, quatre CPU, un fil, CatBoost 1.2.10. Calcul du notebook en 13,15 s, test visible seulement. CSV téléchargés des v3 et v6 identiques à la sortie locale, 145 octets chacun malgré 831 octets affichés par la liste distante.

**Interprétation.** Le risque sur le test caché ne peut pas être contrôlé individuellement. Les v4, v5 et v6 sont des vérifications techniques closes, statut PRET sans envoi. Les 3 scores publics restent arrondis. Aucun retour propre à l’essai clinique.

**Décision.** Conserver le modèle v3 dans le notebook v6. Ne pas renvoyer les mêmes prédictions. Aucune sélection finale modifiée, aucune tâche planifiée. Les cellules ont été exécutées en mode recherche depuis les archives en 60,36 s. La recherche complète a été entraînée par vagues, pas relancée intégralement à vide. Le mode soumission est vérifié depuis un noyau vierge.

**Prochaine expérience.** À la reprise, lire les trois documents puis les journaux. Utiliser uv et le mode recherche depuis le dépôt avec le manifeste privé. Les 3 worktrees sont conservés à la base e4b9705. Les chemins et les responsabilités sont dans agents.csv. Vérifier la validité de l’autorisation pour une nouvelle session avant tout transfert.

## 2026-12-25T16:24:29+00:00 — EXP379, EXP381 — Bilan de campagne et priorités

**Constat.** 317 pistes documentées, 252 configurations à 25/25 plis et 65 analyses ou contrôles. Quatre références retenues dont la constante, huit variantes précises écartées après test, 240 résultats exploratoires à confirmer, zéro mesure partielle, zéro blocage, zéro hors règlement. 24 683 lignes dont 13 825 scores externes, 6 000 internes, 4 475 diagnostics et 383 tentatives en erreur, interrompues ou invalidées conservées. Au total, 2 865 OOF actives, contrôlées avant reprise.

**Interprétation.** Les petites différences de C estimées sur une cohorte unique ne démontrent pas un gain sur une autre étude. L’avance d’EXP379 vaut seulement 0,00004 et 0,00010 dans deux répétitions. L’interprétation du profil de recueil est centrale.

**Décision.** EXP379 reste le meilleur résultat local, EXP346 conserve le meilleur résultat public. Aucune variante n’est déclarée optimale. Aucun calcul n’est en cours. Les contrôles de reprise et les audits relatifs aux données n’impliquent aucune garantie sur un nouveau jeu.

**Prochaine expérience.** Priorité à la comparaison appariée des poids conditionnels et fixes sur des profils de suivi distincts. Préspécifier la perturbation simultanée des visites et des dossiers PriorMED, contrôler les choix dans les sous-plis et quantifier les inversions du classement par rééchantillonnage. Ensuite, étudier la contraction des niveaux de suivi vers J0 et la complémentarité du Lasso enrichi.
