# Novartis · Soumettre depuis une session Codex dans VS Code

Travaille à la racine du projet sur le Mac. Les consignes se trouvent dans [brain/context.md](context.md), [brain/trame.md](trame.md) et ce fichier, `brain/setup-kaggle.md`. Tous les chemins de travail ci-dessous partent de la racine. Le notebook principal est `novartis.ipynb`.

**Quand envoyer un modèle ?** Pendant une session active, examine les résultats à la fin de chaque série d’expériences. Une première référence validée, une amélioration reproductible, une meilleure robustesse ou une hypothèse distincte documentée peuvent justifier une soumission. Inscris le motif dans `journal/decisions.md`. Si aucun candidat ne convient, poursuis la recherche locale.

**Autorisation.** Ce fichier décrit la procédure. Applique l’autorisation explicite donnée par l’utilisateur pour un candidat ou pour la session en cours. Si elle couvre déjà l’envoi privé et la soumission envisagée, continue dans ses limites sans redemander confirmation. Sinon, prépare le candidat localement et présente-le avant le transfert. Un accord pour un essai privé seul s’arrête à l’étape 3. Garde le notebook privé et laisse la sélection finale à l’utilisateur.

Le règlement Novartis fixe un plafond de trois soumissions par jour pour l’équipe. Tiens compte des envois manuels et des autres membres. N’utilise le quota que pour des comparaisons utiles. Le test visible contient six patients synthétiques. Kaggle réexécute le notebook soumis sur les données cachées pour calculer le score.

## 1. Vérifier l’accès depuis VS Code

Une fois le [règlement](https://www.kaggle.com/competitions/novartis-breastcancer/rules) accepté sur le compte concerné, ouvre le terminal intégré du projet. Si la CLI Kaggle manque et que `uv` est installé, utilise `uv tool install kaggle`. Si une mise à jour est nécessaire pour une installation gérée par `uv`, utilise `uv tool upgrade kaggle`. Lors de la première connexion, lance `kaggle auth login` et termine la connexion OAuth dans le navigateur. Garde les identifiants hors du projet, du chat et du notebook.

Vérifie depuis la session Codex qui effectuera les envois que le client est accessible et authentifié.

```bash
command -v kaggle
kaggle --version
kaggle competitions submissions novartis-breastcancer --format json
kaggle competitions submission-limits novartis-breastcancer --json
```

Une liste vide est normale au premier lancement si la commande réussit. Si `submission-limits` est indisponible, vérifie le quota sur [la page des soumissions](https://www.kaggle.com/competitions/novartis-breastcancer/submissions). Si l’accès ou le quota reste incertain, poursuis le travail local et consigne le blocage. Seul le client du Mac accède au réseau. Le notebook Kaggle doit s’exécuter hors ligne.

## 2. Sélectionner et figer un candidat

1. Lis `journal/experiences.csv`, les exécutions associées et les dernières décisions. Vérifie le C-index hors pli sur le registre, les comparaisons appariées, les contrôles de fuite, la robustesse et le format du CSV. Écarte du processus d’envoi les essais incomplets ou uniquement synthétiques. Garde-les dans le journal de recherche.
2. Rapproche `journal/suivi-kaggle.csv` de l’historique Kaggle avant tout nouvel envoi. Reprends d’abord les opérations inachevées selon l’étape 5. Vérifie que le même candidat n’a pas déjà été soumis, même si son nom a changé.
3. Dans `kaggle-submit/`, place uniquement une copie figée de `novartis.ipynb` en mode `soumission` et le fichier `kernel-metadata.json` ci-dessous. Remplace `PSEUDO` par le nom d’utilisateur Kaggle et vérifie que l’identifiant est celui du projet. Un envoi vers un identifiant existant crée une version de ce notebook.

```json
{
  "id": "PSEUDO/novartis-pfs",
  "title": "Novartis PFS",
  "code_file": "novartis.ipynb",
  "language": "python",
  "kernel_type": "notebook",
  "is_private": true,
  "enable_gpu": false,
  "enable_internet": false,
  "competition_sources": ["novartis-breastcancer"],
  "dataset_sources": [],
  "kernel_sources": [],
  "model_sources": []
}
```

4. Efface les sorties des cellules de la copie. Vérifie l’absence de données individuelles, de secrets et de chemins propres au Mac. L’exécution doit réentraîner la configuration choisie à partir du train monté, lire dynamiquement le test et contrôler `/kaggle/working/submission.csv` en moins de neuf heures. Elle doit fonctionner sans `brain/`, sans `journal/` et sans étude Optuna en mémoire.
5. Calcule l’empreinte SHA-256 de la copie prête à envoyer avec `shasum -a 256 kaggle-submit/novartis.ipynb`. Inscris l’expérience, l’empreinte, le modèle, le score local, la robustesse, le statut `PREPARE` et la date UTC dans le fichier de suivi. Actualise `maj_utc` à chaque changement d’état. Utilise le même identifiant stable que dans le journal, par exemple `EXP001`.

## 3. Exécuter une version privée

Avec l’autorisation de transfert, lance la commande suivante une seule fois pour cette copie, depuis la racine du projet.

```bash
kaggle kernels push -p ./kaggle-submit
```

Conserve immédiatement le propriétaire, le nom et le numéro de version renvoyé. Passe la ligne à `EXECUTION_PRIVEE`. Remplace les valeurs d’exemple suivantes par celles de cette version.

```bash
KERNEL="PSEUDO/novartis-pfs"
VERSION=3
kaggle kernels status "$KERNEL/$VERSION"
```

Attends que cette version soit terminée avec succès, puis vérifie la présence de `submission.csv` à la racine des sorties.

```bash
kaggle kernels files "$KERNEL/$VERSION" --csv
```

En cas d’échec, consigne `ECHEC_PRIVE` et la cause. Corrige le problème, puis prépare une nouvelle version. En cas de succès, inscris `PRET`. Un essai privé peut s’arrêter ici sans soumission au classement.

## 4. Soumettre la version vérifiée

Contrôle à nouveau le quota disponible et l’historique. Vérifie l’autorisation, la concordance entre l’expérience, l’empreinte et la version, ainsi que l’absence de doublon ou d’envoi incertain. Si le quota est épuisé, conserve la version prête pour une prochaine session. Ne modifie pas les paramètres en fonction du seul score public.

```bash
kaggle competitions submission-limits novartis-breastcancer --json
kaggle competitions submissions novartis-breastcancer --format json
```

Dans le même terminal, définis le véritable identifiant de l’expérience. Si le terminal a changé, restaure aussi `KERNEL` et `VERSION` à partir de la ligne vérifiée.

```bash
EXP_ID="EXP001"
MESSAGE="${EXP_ID}-v${VERSION}"
```

**Avant l’appel**, inscris le message exact, l’heure UTC et le statut `INTENTION_ENVOI` dans la ligne correspondante du journal. Vérifie que cette écriture a réussi. Exécute ensuite une seule fois la commande suivante.

```bash
kaggle competitions submit novartis-breastcancer \
  -k "$KERNEL" -v "$VERSION" -f submission.csv -m "$MESSAGE"
```

Le nom `submission.csv` désigne la sortie de la version Kaggle indiquée par `-k` et `-v`. Note immédiatement la référence numérique retournée dans `submission_ref` et passe à `SOUMIS`. Le numéro de version du notebook et la référence de soumission sont distincts.

## 5. Récupérer le score et reprendre une session

Pendant la session, consulte le résultat en remplaçant la référence d’exemple par celle de Kaggle.

```bash
REF=12345678
kaggle competitions submission "$REF"
```

- **Évaluation terminée.** Mets à jour la même ligne avec le score public et `TERMINE`, ou `ECHEC_SCORE` et le motif en cas d’erreur. Compare le résultat à la validation locale dans `journal/decisions.md`. Poursuis ensuite les expériences pertinentes.
- **Calcul encore en cours.** Continue les travaux locaux indépendants. Avant de quitter, enregistre l’état, la version et la référence disponible dans le suivi. Précise la prochaine action dans `journal/decisions.md`. À la prochaine ouverture du projet, reprends la consultation de cette version ou de cette référence.
- **Coupure après une tentative d’envoi.** Consulte d’abord l’historique et recherche le message exact. Si la soumission existe, récupère sa référence. Si l’état reste incertain, marque `A_VERIFIER` et ne renvoie rien avant d’avoir clarifié la situation. Un délai dépassé ne prouve pas l’échec.

Le suivi est commun avec [l’étape 11 de la trame](trame.md). Conserve ces colonnes dans `journal/suivi-kaggle.csv`.

```csv
date_utc,experience,empreinte_notebook,modele,cv_registre,robustesse,kernel,version,statut,submission_ref,score_public,message,maj_utc,erreur
```

## Consignes à copier dans Codex

**Vérification en lecture seule**

> Lis brain/context.md, brain/trame.md et brain/setup-kaggle.md depuis la racine. Vérifie l’accès à Kaggle, l’historique, le quota, les expériences locales et la configuration du notebook. Indique le candidat que tu choisirais et pourquoi. Ne transfère aucun fichier, ne lance aucun notebook distant et ne soumets rien.

**Exemple d’autorisation limitée à la session, à utiliser seulement si l’utilisateur souhaite l’accorder**

> Pour cette session VS Code, je t’autorise à envoyer des versions privées de PSEUDO/novartis-pfs et à soumettre les candidats validés à novartis-breastcancer selon brain/setup-kaggle.md. Respecte le quota restant de l’équipe, consigne chaque tentative et son résultat, puis poursuis la recherche. Ne publie rien et ne change pas la sélection finale.

## Documentation officielle

- [Installation et authentification Kaggle](https://github.com/Kaggle/kaggle-cli/blob/main/docs/README.md)
- [Métadonnées](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md) et [exécution des notebooks](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels.md)
- [Quotas](https://github.com/Kaggle/kaggle-cli/blob/main/skills/references/competitions.md) et [soumission d’une version](https://github.com/Kaggle/kaggle-cli/blob/main/docs/competitions.md)
