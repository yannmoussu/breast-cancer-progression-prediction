# Novartis - Breast Cancer Progression Prediction

**Rank relative risk of earlier disease worsening from early clinical records**

Novartis Pharma GmbH · Kaggle Featured Code Competition · 2026-12-25  
[Overview](https://www.kaggle.com/competitions/novartis-breastcancer/overview) · [Data](https://www.kaggle.com/competitions/novartis-breastcancer/data) · [Rules](https://www.kaggle.com/competitions/novartis-breastcancer/rules) · [Discussion](https://www.kaggle.com/competitions/novartis-breastcancer/discussion)

## Mission pour Codex

**Livrable attendu** — Crée ou complète un seul notebook Python autonome, `novartis.ipynb`, prêt à importer dans Kaggle. Va jusqu’à une exécution complète qui produit et vérifie `submission.csv`. Le but est de classer les patients par risque de progression précoce ou de décès et d’identifier les variables qui améliorent ce classement.

Ces consignes décrivent le travail demandé. Le texte du concours commence à [Overview](#overview). Les règles et les précisions des organisateurs priment sur les pistes de la communauté.

### Environnement et données

- Garde tout le code dans le notebook. Organise-le en cellules courtes, avec des fonctions réutilisables et des explications en français. Évite Docker, les modules locaux `.py` et les installations en ligne.
- Utilise l’environnement Python de Kaggle comme référence. Pour travailler dans VS Code avec les mêmes bibliothèques, le noyau Jupyter distant de Kaggle convient. Un noyau local peut aussi servir aux essais. Affiche la version de Python et des bibliothèques utilisées, fixe les graines aléatoires et mesure le temps d’exécution.
- Repère les données de `novartis-breastcancer` dans les entrées Kaggle ou dans le dossier local du projet. Centralise les chemins dans une cellule. Lis les fichiers à chaque exécution, y compris `test.csv`, les tables de `test/` et `sample_submission.csv`. Déduis les identifiants et les effectifs des fichiers présents.
- Si les données officielles sont inaccessibles, avance sur le code et les tests avec des exemples synthétiques en mémoire. Indique les vérifications qui restent à faire sur les vraies données. N’intègre aucune donnée patient ni aucun secret dans le notebook.

### Travail à réaliser

1. **Contrôler les données.** Lis `USUBJID` comme du texte. Vérifie les doublons, les valeurs manquantes et les dates. Agrège les tables auxiliaires par patient avant les jointures à gauche. Conserve une ligne par patient, y compris en l’absence de visite. Utilise uniquement les informations disponibles au jour 99. Exclus l’identifiant et les deux cibles des variables prédictives.
2. **Vérifier la métrique.** Reproduis le [C-index officiel](#evaluation). Teste la censure, les égalités de dates et de risques, et le sens des prédictions. Une paire correctement classée vaut 1, une égalité de risque vaut 0,5 et un ordre inversé vaut 0. Le train permet d’estimer uniquement le C-index du registre (`STUDYTYPE = 2`). Les six patients fictifs servent à tester l’exécution.
3. **Construire et comparer.** Commence par un modèle de survie simple qui tient compte de la censure, par exemple un Cox régularisé. Compare sur les mêmes plis une version avec les données initiales et une version enrichie des observations jusqu’au jour 99. Sépare les patients avant tout ajustement. Apprends les imputations, transformations et sélections de variables dans chaque pli d’entraînement. Présente les scores par pli, leur dispersion et l’apport des groupes de variables.
4. **Tester la généralisation.** Vérifie le comportement du modèle en l’absence de visites, avec des colonnes inédites ou constantes, et lorsque `QRSINTERV` et `PRINTERV` manquent. Distingue ces simulations d’une mesure sur les patients de l’essai clinique, dont les cibles restent cachées.
5. **Générer les prédictions.** Entraîne la solution retenue sur le train complet ou combine les modèles des plis. Un risque élevé doit correspondre à un événement plus précoce. Réaligne les prédictions sur les identifiants du fichier exemple et contrôle leur correspondance exacte avec `test.csv`.

### Vérification finale

- Relance toutes les cellules dans l’ordre depuis un noyau vierge, Internet désactivé. Respecte la limite de 9 h sur CPU ou GPU. Si Kaggle est accessible, vérifie une exécution complète avec **Save & Run All**. Précise où les tests ont réellement tourné.
- Relis `/kaggle/working/submission.csv` après écriture. Vérifie les deux colonnes `USUBJID,prediction` dans cet ordre, une ligne par identifiant du test, aucun doublon et uniquement des risques numériques finis. Prévois une sortie locale équivalente pour les essais dans VS Code.
- Termine par un bilan concis des résultats mesurés, des limites et des contrôles effectués. Garde le notebook privé et prêt à soumettre. Attends une demande explicite avant toute publication ou soumission au classement.

---

## Overview

Your challenge is to predict whether and when breast cancer that has spread will get worse, and find what drives it, using data from just the first 99 days of treatment.

Finding the right therapeutic approach is often trial and error. If care teams could tell early that one approach is failing, this could potentially support earlier treatment decisions.

### Description

When breast cancer spreads, care teams often can't tell for months whether a treatment is working. Progression-free survival (PFS) tracks how long a patient lives before the disease gets worse. It’s one of the main ways to evaluate new therapies.

Today, PFS is estimated with statistical models built on established clinical and biomarker factors. These traditional methods may be time-consuming and miss nuances in patient responses. Newer approaches have the potential to uncover more complex patterns and interactions within the data.

In this competition, your task is to predict PFS early, using a patient's history plus their first 99 days of treatment, including the first follow-up visit. That's when the answer matters most, and when there's the least to go on. Bring any method, from classic survival analysis to modern machine learning.

You'll train your model on rarely shared real-world data from routine care, then test how well it generalizes across both real-world patients and tightly controlled clinical trials. The two sources differ sharply in completeness and structure, so a strong solution must bridge that gap. The dataset spans medical history, demographics, prior therapies, adverse events, and patient-reported outcomes.

Accuracy is only part of the goal. You also want to learn which predictors matter most. New early stage indicators of progression could inform how future trials are designed and how real-world evidence is used to treat breast cancer.

Can a patient's first few months of treatment reveal what comes next? Help them find out.

### [Open questions from the Novartis team](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769689)

- Generalization: Trial data and real-world data differ in quality, completeness and patient mix. Can one model work well on both?
- Early signal: How much does the first follow-up visit add to what we know at baseline? What is the best way to use the early data over time?
- Survival modeling: How do classic survival models, tree-based ensembles and deep learning compare, especially with censored outcomes?
- Messy clinical data: How do you handle missing values, sparse questionnaires and coded medical terms?

Use any method you like, from Cox models to the latest machine learning.

## Evaluation

Submissions are evaluated using **Domain-Stratified Harrell's Concordance Index (C-index)** across the two clinical study settings in the test set.

$$
\mathrm{Score} = \frac{1}{2} C(\mathrm{STUDYTYPE}=1) + \frac{1}{2} C(\mathrm{STUDYTYPE}=2)
$$

Within each `STUDYTYPE` stratum, concordance is computed identically to `lifelines.utils.concordance_index(PROGRESSDAY, -prediction, PROGRESS)`. Higher predicted values in `prediction` represent higher risk of disease progression (shorter expected `PROGRESSDAY`). Higher scores are better, up to 1.0.

Let $T_i=\mathrm{PROGRESSDAY}_i$, $E_i=\mathrm{PROGRESS}_i\in\{0,1\}$, and $\hat r_i=\mathrm{prediction}_i$ for subjects $i,j$ in the same study stratum.

- A pair $(i,j)$ is permissible if $T_i<T_j$ with $E_i=1$, or if $T_i=T_j$ with $E_i=1$ and $E_j=0$. Equal-time event pairs ($T_i=T_j$ and $E_i=E_j=1$) are excluded.
- Each permissible pair contributes 1.0 if $\hat r_i>\hat r_j$, 0.5 if $\hat r_i=\hat r_j$, and 0.0 if $\hat r_i<\hat r_j$.
- The stratum C-index $C$ equals the sum of pair contributions divided by the total number of permissible pairs in that stratum.

Computing Harrell's C-index separately inside each `STUDYTYPE` makes the competition score invariant to arbitrary additive or monotone shifts applied across study types while weighing clinical trial and observational ranking performance equally. Both the Public Leaderboard (35% of test subjects) and Private Leaderboard (65% of test subjects) contain stratified subsets of both `STUDYTYPE = 1` and `STUDYTYPE = 2`.

### Submission Format

Submit a UTF-8 CSV file with exactly two columns, `USUBJID` and `prediction`, containing one row for every patient in `test.csv`.

```csv
USUBJID,prediction
001234abcd567890,0.0
00abcd1234ef5678,0.0
```

- `USUBJID` values must match `test.csv` with no missing or duplicate identifiers (row order is aligned automatically).
- `prediction` must contain finite numeric values (no missing strings, booleans, NaN, or Inf).

### Code Requirements

Submissions to this competition must be made through Notebooks. In order for the "Submit" button to be active after a commit, the following conditions must be met.

- CPU Notebook <= 9 hours run-time
- GPU Notebook <= 9 hours run-time
- Internet access disabled
- Freely & publicly available external data is allowed, including pre-trained models
- Submission file must be named `submission.csv`

[Code Competition FAQ](https://www.kaggle.com/docs/competitions#notebooks-only-FAQ) · [Code debugging doc](https://www.kaggle.com/code-competition-debugging)

## Dataset Description

[Data](https://www.kaggle.com/competitions/novartis-breastcancer/data)

This dataset covers advanced breast cancer patients treated on Ribociclib-based regimens across an observational registry (`STUDYTYPE = 2`) and an interventional clinical trial (`STUDYTYPE = 1`). All training and test patients belong to the Day-99 landmark risk set (`PROGRESSDAY > 99`): every patient remained under observation past Day 99, and all features stop at Day 99.

### Code Competition & Hidden Test Set

- **Training** (`train.csv`, `train/<TABLE>.csv`): 1,146 observational patients (`STUDYTYPE = 2`) with survival outcomes (`PROGRESS`, `PROGRESSDAY`), identical during interactive development and rerun scoring.
- **Test** (`test.csv`, `sample_submission.csv`, `test/<TABLE>.csv`): The download contains 6 synthetic placeholder patients (3 `STUDYTYPE = 1`, 3 `STUDYTYPE = 2`) exercising the schema, sparsity, and missingness edge cases below. During rerun scoring, `test.csv`, `test/`, and `sample_submission.csv` are replaced by the hidden test cohort of ≈920 patients (≈574 `STUDYTYPE = 2`, ≈346 `STUDYTYPE = 1`). Read test files dynamically without hardcoding row counts or IDs.
- **Train vs. test study shift**: Because training contains only `STUDYTYPE = 2`, `THERAPY5` and 59 other study-specific alias columns are all-zero in `train.csv` yet active for `STUDYTYPE = 1` in the hidden test set. Conversely, `QRSINTERV` and `PRINTERV` in `test/ECG.csv` are always missing for `STUDYTYPE = 1`.

### Shared Conventions

- `USUBJID`: Deterministic 16-character lowercase hex patient ID present in every table, linking records within each split.
- `*DAY` columns: Days relative to treatment start (Baseline, Day 0). Negative values precede Baseline. All feature `*DAY` values are `<= 99`.
- **Binary & masked fields**: Binary indicators use 0 = No, 1 = Yes unless noted otherwise. Columns marked "masked" use anonymized indices with consistent clinical semantics across train and test.

### Files

#### `train.csv`

Patient-level baseline characteristics, observation-window safety/history counts, and survival targets (295 columns total, including `USUBJID`).

- `STUDYTYPE` - 1 = interventional trial, 2 = observational registry (always 2 in `train.csv`).
- `ETHNIC` - race/ethnicity (1 = Caucasian, 2 = Black, 3 = Asian, 97 = Unknown, 98 = Other).
- `MENOSTAT` - baseline menopausal status (1 = pre-/perimenopausal, 2 = postmenopausal).
- `AGEGROUP` - baseline age bracket (1 = <50, 2 = 50–<60, 3 = 60–<70, 4 = 70–<80, 5 = >=80 years).
- `STAGEINIT`, `STAGEBSL` - AJCC breast cancer stage at initial diagnosis and Baseline (0 = Stage 0, 1 = IA, 2 = IB, 3 = IIA, 4 = IIB, 5 = IIIA, 6 = IIIB, 7 = IIIC, 8 = IV).
- `STAGEINITDAY` - day of initial diagnosis staging.
- `META`, `LOC` - baseline metastatic and locally advanced disease indicators.
- `METALOC[1-6]` - metastatic involvement across 6 masked anatomical sites.
- `RECSTATUS[1-3]` - masked tumor receptor statuses (0 = Negative, 1 = Positive).
- `HISTGRAD` - histological tumor grade (1 = well differentiated, 2 = moderately differentiated, 3 = poorly differentiated, 4 = undifferentiated, 99 = Unknown).
- `AEACNRIB` - masked Ribociclib adverse-event dose action (1, 2, or blank if none recorded).
- `SAECOUNT`, `SAESOC_[1-17]`, `SAEHLG_[1-41]` - observation-window Serious Adverse Event (SAE) total and masked MedDRA System Organ Class (SOC) / High Level Group (HLG) counts (HLG indices 13 and 22 absent). SOC/HLG columns are blank when a patient has no retained coded SAEs, including a small subset with `SAECOUNT > 0` whose SAEs fell under rare MedDRA terms pruned during de-identification.
- `CTCCOUNT`, `CTCSOC_[1-17]`, `CTCHLG_[1-25]` - observation-window CTCAE Grade >= 3 adverse event total and masked MedDRA SOC / HLG counts (SOC/HLG blank when `CTCCOUNT == 0`).
- `MHCOUNT`, `MHSOC_[1-24]`, `MHHLG_[1-72]` - baseline medical history total and masked MedDRA SOC / HLG counts (SOC/HLG blank when `MHCOUNT == 0`).
- `CMCOUNT`, `CMATC_[1-70]` - observation-window concomitant medication total and masked WHO Anatomical Therapeutic Chemical (ATC) counts (index 65 absent).
- `THERAPY[1-5]` - baseline antineoplastic combination therapies. `THERAPY1` = SERD (Fulvestrant), `THERAPY2` = non-steroidal aromatase inhibitor (Anastrozole/Letrozole), `THERAPY3` = steroidal aromatase inhibitor (Exemestane), `THERAPY4` = chemotherapy, `THERAPY5` = GnRH analogue (Goserelin).
- `PROGRESS` - target event indicator (1 = documented disease progression, 0 = right-censored without documented progression). `train.csv` only.
- `PROGRESSDAY` - target days from Baseline to progression or censoring (> 99). `train.csv` only.

**Endpoint clarification.** See the [host’s definition of progression or death](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769535) in the organizer clarifications below.

#### `test.csv`

Same 293 feature columns as `train.csv`, excluding `PROGRESS` and `PROGRESSDAY`.

#### `sample_submission.csv`

Baseline submission aligned with `test.csv`, filled with `0.0`.

- `USUBJID` - patient ID matching `test.csv`.
- `prediction` - predicted progression risk score (higher = shorter expected progression-free survival).

### Longitudinal & Prior-Therapy Tables

Each `[train/test]/<TABLE>.csv` pair shares the schema below, links via `USUBJID`, and contains only records through Day 99. Patients may have zero, one, or multiple rows in any table.

#### `[train/test]/VS.csv`

Longitudinal vital signs, keyed by (`USUBJID`, `VSTESTDAY`).

- `VSTESTDAY` - assessment day.
- `HRTRATE` - sitting heart rate (bpm).
- `DIABP` - diastolic blood pressure (mmHg).
- `SYSBP` - systolic blood pressure (mmHg).
- `WEIGHT` - body weight (kg).
- `HEIGHT` - body height (cm).

#### `[train/test]/ECOG.csv`

Longitudinal Eastern Cooperative Oncology Group (ECOG) performance status assessments.

- `ECOGDAY` - assessment day.
- `ECOG` - performance grade (0 = fully active through 4 = completely disabled).

#### `[train/test]/ECG.csv`

Longitudinal 12-lead ECG recordings.

- `ECGDAY` - recording day.
- `QTCFTIME` - Fridericia heart-rate-corrected QT interval, QTcF (ms). A few extreme outliers remain unclipped as recorded.
- `QTINTERV` - uncorrected QT interval (ms).
- `QTINTERCAT` - QT interval category (1 = <480 ms, 2 = 480–500 ms, 3 = >500 ms).
- `QRSINTERV`, `PRINTERV` - QRS duration and PR/PQ interval (ms). Always missing in `STUDYTYPE = 1`.
- `RRINTERV` - RR interval between consecutive beats (ms).
- `EGHEARTRAT` - ECG-derived ventricular heart rate (bpm).

#### `[train/test]/QS1.csv`

Longitudinal general cancer quality-of-life scores (EORTC QLQ-C30, 0–100 scale).

- `QSDAY` - questionnaire completion day.
- `SCORE[1-3]` - `SCORE1` = global health / quality of life (higher is better), `SCORE2` = functional summary (higher is better), `SCORE3` = symptom burden (higher = more symptoms).

#### `[train/test]/QS2.csv`

Longitudinal breast-cancer-specific quality-of-life scores (EORTC QLQ-BR23, 0–100 scale).

- `QSDAY` - questionnaire completion day.
- `SCORE[4-5]` - `SCORE4` = breast-cancer symptom summary (higher = more symptoms), `SCORE5` = disease-specific functional summary (higher is better).

#### `[train/test]/PriorMED.csv`

Confirmed prior systemic antineoplastic therapy regimens.

- `PTMEDNAM` - masked prior systemic drug class (1–6).
- `PTMEDSTARTDAY`, `PTMEDENDDAY` - regimen start and end days (`PTMEDENDDAY`, `PTMEDBRESP`, and `PTMEDREAS` are masked to blank when `PTMEDENDDAY > 99`).
- `PTMEDSET` - clinical setting (1 = adjuvant, 2 = neoadjuvant, 3 = other).
- `PTMEDBRESP` - best tumor response (1 = Complete Response, 2 = Partial Response, 3 = Stable Disease, 4 = Progressive Disease).
- `PTMEDREAS` - discontinuation reason (1 = progression-induced, 2 = non-progression-induced).

#### `[train/test]/PriorRAD.csv`

Confirmed prior antineoplastic radiotherapy courses.

- `RADIOSTARTDAY`, `RADIOENDDAY` - radiotherapy start and end days.
- `RADIOSET` - clinical setting (1 = adjuvant, 2 = neoadjuvant, 3 = other).
- `RADIOLOC` - irradiated anatomical site (1 = Lymph nodes, 2 = Breast, 3 = Brain, 4 = Thorax, 5 = Abdomen, 6 = Other).

#### `[train/test]/PriorSUR.csv`

Confirmed prior cancer-related surgical procedures.

- `SURGERYDAY` - surgery day.
- `SURGERYRESIDIS` - post-surgical residual disease status (0 = No, 1 = Yes, 98 = Not applicable, 99 = Unknown).

## Organizer clarifications

The following excerpts are from Christoph, marked *Competition Host* on Kaggle. Each heading links to the original discussion. The team accepts questions through the [forum](https://www.kaggle.com/competitions/novartis-breastcancer/discussion) or at [competition.host@novartis.com](mailto:competition.host@novartis.com).

### [Progression, death and assessment timing](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769535)

The Data page describes `PROGRESS = 1` as documented progression. The host explicitly includes death from any cause in the PFS endpoint.

> in the clinical trial this is usually RECIST 1.1, in the real-world data the treating physician assessed progression as part of normal clinical practice (which could also be RECIST).
>
> The outcome follows the standard PFS definition: progression or death from any cause, whichever came first, counts as an event.
>
> In the clinical trial, patients had protocol-defined assessment visits. In the routine-care study, the timing and method of assessment followed normal clinical practice. Both studies record the same type of endpoint, but the way it was measured, and how often, may differ. This is part of the challenge here.

On the censoring date, the host gave a **provisional** answer.

> this should be the last follow-up date, but I will need to confirm.

### [Tumour markers, laboratory values and the first response assessment](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769664)

> The short answer: some of the information you describe is in the data. We deliberately masked which variable is which, so you won't find columns labelled with these variables. Unfortunately we cannot provide additional data.

### [Masked columns and feature engineering · C(13)(c)](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/771591)

> Section C(13)(c) is aimed at protecting patient privacy. It prohibits any attempt to de-anonymize the Competition Data, including by linking it with other information or in any other way, for example to identify patients or to reverse the masking of fields. If you find that the data permits identifying individuals, you must inform us immediately and stop using the data.
>
> General modeling work, such as feature engineering, is not covered by this rule in itself, as long as it does not involve re-identifying patients or linking the data with external sources. Masked columns are masked on purpose, so please do not try to recover their original meaning or values. If you are unsure whether a specific approach is acceptable, please contact us before using it. The final assessment is made by the Sponsor.

### [Scope of de-anonymization](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769748)

> any attempts to de-anonymize the data are strictly prohibited. Using external data is allowed in accordance with section C(7). While the competition dataset has not been published in its current form, it may resemble data from existing metastatic breast cancer studies, including those conducted by Novartis or other organizations.

*Section reference.* This reply cites C(7). The published [rules](https://www.kaggle.com/competitions/novartis-breastcancer/rules) address external data in B(7) and ranking in C(7).

### [Unsupervised use of test features and pseudo-labels](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/771221)

> The relevant restriction is Section C(4)(b): Submissions may not use information from hand labeling or human prediction of validation or test records. Using test features in an unsupervised way or using the model's own predictions as labels is therefore generally acceptable, as long as everything runs inside the submission notebook, uses only the data provided at rerun, uses no manual labeling or external data in violation of the Rules, and is fully reproducible.
>
> Please note that the Sponsor retains the right under Section C(8)(d) to disqualify submissions it considers unfair practices, and that the final assessment is made during the winner review.

### [External datasets, published literature and licensing](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769844)

> External data is covered by Section B(7) of the Rules.
>
> In general, external data is acceptable if it is publicly available and equally accessible to all participants at no cost, or if it meets the Reasonableness Standard. Third-party materials must also permit the Sponsor's internal research, development, evaluation, and other internal business use (Section B(10)). Winners must identify all such materials and their license terms.
>
> Free data that needs an account and click-through agreement is generally acceptable if it is open to all participants. Please make sure you comply with the access terms. We would advise against using data under a non-commercial license, because it likely does not permit the required use. Using published literature, including digitized curves, is generally acceptable. Please cite your sources. Correct, controlled-access data generally does not meet the requirements.
>
> Please also note Section C(13)(c): the Competition Data must not be de-anonymized or linked with other information. The final assessment is made by the Sponsor.

## Rules relevant to implementation

Selected provisions from the [competition rules](https://www.kaggle.com/competitions/novartis-breastcancer/rules). Section references follow Kaggle’s numbering.

### Data access and privacy

**B(5)(a)** You may access and use the Competition Data only for participating in the Competition and on Kaggle.com forums. The Competition Sponsor reserves the right to disqualify any Participant who uses the Competition Data other than as permitted by the Competition Website and these Rules.

**B(5)(b)** Data Security. You agree to use reasonable and suitable measures to prevent persons who have not formally agreed to these Rules from gaining access to the Competition Data. You agree not to transmit, duplicate, publish, redistribute or otherwise provide or make available the Competition Data to any party not participating in the Competition. You agree to notify Kaggle immediately upon learning of any possible unauthorized transmission of or unauthorized access to the Competition Data and agree to work with Kaggle to rectify any unauthorized transmission or access.

**C(13)(c)** You are not entitled to de-anonymize or attempt to de-anonymize Competition Data provided by Competition Sponsor, may it be by linking the Competition Data with other information or in any other way. If you discover that the Competition Data permits the identification of natural persons or contains personal information, you are obliged to inform Competition Sponsor immediately and to cease using the Competition Data.

### Validation and test records

**C(4)(b)** Submissions may not use or incorporate information from hand labeling or human prediction of the validation dataset or test data records.

### Code sharing

**C(5)(d)** Private Sharing. No private sharing outside of Teams. Privately sharing code or data outside of Teams is not permitted. It's okay to share code if made available to all Participants on the forums.

**C(6)(a)** Private Code Sharing. Unless otherwise specifically permitted under the Competition Website or Competition Specific Rules above, during the Competition Period, you are not allowed to privately share source or executable code developed in connection with or based upon the Competition Data or other source or executable code relevant to the Competition (“Competition Code”). This prohibition includes sharing Competition Code between separate Teams, unless a Team merger occurs. Any such sharing of Competition Code is a breach of these Competition Rules and may result in disqualification.

[Ashley Oldacre, Kaggle Staff](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/768982)

> Code sharing must always be done publicly through the Kaggle forums/notebooks.

### External data, models and tools

**B(7)(a)** Subject to Subsection (b) below, you may use data other than the Competition Data (“External Data”) to develop and test your Submissions. However, you will ensure the External Data is either publicly available and equally accessible to use by all Participants of the Competition for purposes of the competition at no cost to the other Participants, or satisfies the Reasonableness Standard as described in Subsection (b) below. The ability to use External Data under this Section does not limit your other obligations under these Competition Rules, including but not limited to Section B(8) (Winners’ Obligations).

**B(7)(b)** The use of External Data and models is acceptable unless specifically prohibited by the Competition Host. Because of the potential costs or restrictions (e.g., territorial restrictions or “geo restrictions”) associated with obtaining rights to use External Data or certain software and associated tools, their use must meet the Reasonableness Standard as described below. Also, regardless of the cost challenges as they might affect all Participants during the course of the competition, the costs of potentially procuring a license for software used to generate a Submission must also be considered. The Competition Host will employ an assessment of whether or not the following criteria can exclude the use of the particular LLM, dataset(s), or tool(s).

**B(7)(b)(i)** The Competition Host will assess the excessive cost concern by applying a “reasonableness” standard (the “Reasonableness Standard”). The Reasonableness Standard will be determined by the Competition Host in consultation with Kaggle and applied by the Competition Host in light of certain criteria, including but not limited to, cost thresholds and accessibility. By way of example only, purchasing a license to use a proprietary dataset that exceeds the cost of a prize in the competition may not be considered reasonable.

**B(7)(c)(i)** Individual Participants and Teams may use automated machine learning tool(s) (“AMLT”) (e.g., Google AutoML, H2O Driverless AI, etc.) to create a Submission, provided that the Participant or Team ensures that they have an appropriate license to the AMLT such that they are able to comply with the Competition Rules.

### Third-party materials and reproducibility

**B(10)** This Section B(10) supersedes Section C(6)(b) (Open Source) below. Because the Winner License Type for this Competition is Non-Exclusive, the Open Source licensing obligation in Section C(6)(b) does not apply. Instead, winning Submissions and the source code used to generate them are licensed to Competition Sponsor in accordance with Section B(6) (Winners’ License) above. Input data, pretrained models, or other third-party materials are excluded from the license grant in Section B(6) to the extent that you do not own them or their applicable license terms do not permit such licensing, provided that if you are a Competition winner you must identify all such third-party materials and their applicable license terms, and any third-party materials incorporated into or required to use or reproduce the winning Submission must at least permit Competition Sponsor’s internal research, development, evaluation, and other internal business use.

**B(6)(c)** You may be required by the Sponsor to provide a detailed description of how the winning Submission was generated, to the Competition Sponsor’s specifications, as outlined in Section B(8) (Winners’ Obligations). This may include a detailed description of methodology, where one must be able to reproduce the approach by reading the description, and includes a detailed explanation of the architecture, preprocessing, loss function, training details, hyper-parameters, etc. The description should also include a link to a code repository with complete and detailed instructions so that the results obtained can be reproduced.

**B(8)(a)(i)** Deliver to the Competition Sponsor the final model's software code as used to generate the winning Submission and associated documentation and other materials as required. The delivered software code should follow [these documentation guidelines](https://www.kaggle.com/WinningModelDocumentationGuidelines), must be capable of generating the winning Submission, and contain a description of resources required to build and/or run the executable code successfully. For avoidance of doubt, delivered software code should include training code, inference code, and a description of the required computational environment.

## Submissions and deadlines

- **Team size** · The maximum Team size is five (5).
- **Daily limit** · You may submit a maximum of three (3) Submissions per day.
- **Final selection** · You may select up to two (2) Final Submissions for judging. [Kaggle](https://www.kaggle.com/competitions/novartis-breastcancer/submissions) automatically fills any unselected slots from the best scoring submissions.
- **Ranking** · The potential winner(s) are determined solely by the leaderboard ranking on the Private Leaderboard, subject to compliance with these Rules. In the event of a tie, the Submission that was entered first to the Competition will be the winner.

The [prizes](https://www.kaggle.com/competitions/novartis-breastcancer/overview/prizes) are USD 12,000, 10,000 and 8,000 for the first three places, and USD 5,000 each for places four through seven. B(7) refers to prize amounts when discussing external licensing costs.

### [Timeline](https://www.kaggle.com/competitions/novartis-breastcancer/overview/timeline)

- December 17, 2026 - Start Date.
- March 11, 2027 - Entry Deadline. You must accept the competition rules before this date in order to compete.
- March 11, 2027 - Team Merger Deadline. This is the last day participants may join or merge teams.
- March 18, 2027 - Final Submission Deadline.

All deadlines are at 11:59 PM UTC on the corresponding day unless otherwise noted. The competition organizers reserve the right to update the contest timeline if they deem it necessary.

### Eligibility clarifications

- [Kaggle Staff](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/768982) specifies that participants under 18 cannot enter this competition.
- [Novartis](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769636) confirms that Government Officials as defined in B(4)(b) may participate but cannot receive a prize. [Healthcare professionals](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769664) are referred to B(4) for prize eligibility and compliance requirements.

### Citation

Christoph Kurz, Justina De Cesare, Paula Andrea, Ferenc Kiss, Ryan Holbrook, Addison Howard, and Ashley Oldacre. [*Novartis - Breast Cancer Progression Prediction*](https://www.kaggle.com/competitions/novartis-breastcancer), 2026. Kaggle.

## Community experiments and implementation notes (unofficial)

Selected Kaggle discussions, 2026-12-25. Participants reported the numbers below. They have not been independently reproduced here. Treat them as checks and hypotheses to test. The official metric, rules and host clarifications above take precedence. In particular, keep masked codes anonymous even when a community example assigns them clinical meanings.

### Data and metric checks

| Check | Participant report | How to use it |
| --- | --- | --- |
| Patient-level join | [RamPurmessur](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/770394) counted 606 events and 540 censored observations among 1,146 patients. Observed times ranged from 100 to 2,515 days. | Aggregate each auxiliary table by `USUBJID` before left-joining it. Check unique IDs, patient count and target counts before and after the join. |
| Comparable pairs | [shinya](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769726) counted 424,721 comparable pairs on the entire training registry. Of these, 183,163 were event–event and 241,558 were event–censor (56.9% of all pairs), including 171 same-day event–censor pairs. | Test the pair counter on the full training file. A strict time inequality alone misses those 171 pairs. Keep censored patients. Constant risks should score 0.5 when comparable pairs exist. |
| Prior treatment | [Sandeep Das](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/771332) found no `PriorMED` row for 524 patients. Whether some histories went unrecorded remains unresolved. | Distinguish no recorded regimen from a recorded regimen with a blank end date. Preserve the Day-99 masking of response and discontinuation fields. A missing row cannot establish that the patient was treatment-naive. |

### What local validation can establish

The training labels support a **registry C-index only**. Keep this score separate from the public leaderboard (LB) and leave the trial score unavailable. The six synthetic test patients support schema and execution checks. They cannot establish how common a feature will be in the hidden trial.

- **Paired cross-validation (CV).** [Adil Tajdar](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/772391) ran five-fold CV with five seeds, stratifying by event status and time tertile. Split by patient. Fit imputation, scaling, feature selection and any target-derived transformation, including cumulative hazards for martingale residuals, inside each training fold. Save one out-of-fold (OOF) risk per patient per repeat. Compare models on identical folds and report the change by repeat, together with the number of comparable pairs.
- **Leakage control.** [Stanislav Obrazcoff](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/772146) selected four of 80 random columns. Mean apparent improvement was +0.0112 on the same folds and +0.0090 with new folds. Repeating selection inside each training fold gave −0.0045. As a separate check, shuffle the paired `(PROGRESSDAY, PROGRESS)` outcomes across patients and rerun the full pipeline. Average C should approach 0.5 over multiple permutations.
- **Uncertainty.** In [the discussion of simulated leaderboards](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769795), Subashanan Nair reported OOF ranges across three split seeds of 0.0069 for L2 Cox and 0.0208 for CatBoost Cox. Georgy Mamarin suggested comparing within-fold changes using the same patient bootstrap weights across repeats. [Daban Sherwani](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/770055) found a simulated +0.003 advantage lost roughly one draw in three when registry patients stood in for both public strata.
- **Rank reversals.** [s00u7a](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/770836) reported 0.6247 CV / 0.70 LB for a reproduction and 0.6335 CV / 0.69 LB for a blend. [Antonina Dolgorukova](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/772141) observed reversals even with trial predictions held fixed. The public registry score is unknown. Substituting local CV into the leaderboard formula cannot recover a measured trial score.

### Experiments worth reproducing

| Question | Reported result | Paired experiment |
| --- | --- | --- |
| Do sparse indicators help? | In [SBDN’s thread](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/770148), Subashanan Nair reported that shrinking a Breslow Cox feature set from 329 to 125 by dropping 204 sparse indicators raised mean fold C from 0.6089 to 0.6252, winning 14 of 15 registry folds. Adding visit counts gave 0.6249. | Compare compact and full models on fixed folds. Test visit frequency and missingness indicators as separate blocks. |
| What if visits are missing? | [Georgy Mamarin](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769562) reported that adding visit measurements to a core Cox model improved C by 0.0049 with visits as recorded. Hiding the visit block for 25% and 50% of held-out patients reduced the change to +0.0007 and −0.0009. | Freeze the fitted models, use the same patient masks for each variant and repeat the masks. Separately test the known trial pattern by blanking `QRSINTERV` and `PRINTERV` at validation time. |
| Does removing a table help? | [Roman M](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/770214) reported CatBoost C of 0.62525 with vital signs, 0.62765 after refitting without them, and 0.62165 when masking them only at validation. In a [separate Cox check](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769702), masking prior treatment history reduced C from 0.6316 to 0.6167. | Refit to measure the incremental value of a table. Mask only at inference to measure dependence on its availability. Repeat by model family. |
| Does a gain depend on the patient mix? | [CS一哥](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/771733) compared two sets of OOF predictions in 1,200 draws of 80 patients per fold. The compact variant gained on average but lost 12.3% of uniform draws and 21.0% when sparsely monitored patients received four times the sampling weight. | Resample the same patients for both models. Also compare patients with records in all five visit tables (`VS`, `ECOG`, `ECG`, `QS1`, `QS2`) against those with sparse follow-up. These remain registry stress tests, as [participants caution](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/771403). |

### Model comparisons and execution

- [Shinichi Monden](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/770786) identified depth-1 boosted accelerated failure time (AFT) as the strongest single model in their own comparison. [Naji](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769858) tested linear Student-t AFT with two degrees of freedom on 96 features and reported 0.6543 versus 0.6521 for kernel Cox in repeated registry CV. Compare these with a regularized Cox baseline using identical splits. Check risk direction before blending ranks within each study.
- [Kajita Akane](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/769465) reported that shrinking Cox coefficients toward published log-hazard ratios reduced registry C by 0.008 at λ = 0.3. The post includes assumptions about masked codes that conflict with the host's guidance. Do not copy those mappings.
- [SBDN’s trajectory experiment](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/770193) used **synthetic data**. Window means, slopes and deterioration counts are candidates to compare against last observed values. Its reported gains do not establish an improvement on the competition data.
- [Diogo R. Ferreira](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/772074) suggested checking `/kaggle/input/competitions/novartis-breastcancer`. Verify the mounted path and discover test IDs dynamically. The [dependency discussion](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/772024) reports that imports working in an interactive session can still fail during a saved run. Check the [dependency setup](https://www.kaggle.com/competitions/novartis-breastcancer/discussion/772090) and test a clean saved version with Internet disabled.
