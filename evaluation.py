"""Recalcul des comparaisons à partir des C-index agrégés par pli.

Exécuter avec python3 evaluation.py depuis la racine du dépôt.
Aucun accès aux observations, aux prédictions individuelles ou au réseau.
"""

import csv
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from statistics import mean, stdev

SCORES = Path(__file__).resolve().parent / "reports" / "scores.csv"
REPETITIONS = range(1, 6)
PLIS = range(1, 6)
MODELES = {
    "cox_j0": "Cox ridge (données J0)",
    "cox_j99": "Cox ridge (données J99)",
    "aft": "AFT de Student",
    "catboost": "CatBoost Cox",
    "rangs_1_1": "Rangs à poids égaux",
    "rangs_2_1": "Rangs pondérés 2/1",
    "selection_interne": "Sélection interne",
    "rangs_adaptatifs": "Rangs adaptatifs",
}
ENSEMBLES = ("rangs_1_1", "rangs_2_1", "rangs_adaptatifs")
SCENARIOS = ("sans_visites", "sans_medicaments")
COLONNES = tuple(MODELES) + tuple(f"{m}_{s}" for s in SCENARIOS for m in ENSEMBLES)
Grille = dict[tuple[int, int], dict[str, float]]


def lire_scores(chemin: Path = SCORES) -> Grille:
    """Vérifie le schéma et l'unicité de chaque paire (répétition, pli)."""
    scores = {}
    with chemin.open(encoding="utf-8", newline="") as fichier:
        lignes = csv.DictReader(fichier)
        if lignes.fieldnames != ["repetition", "pli", *COLONNES]:
            raise ValueError("Colonnes inattendues dans le tableau de scores")
        for ligne in lignes:
            if None in ligne or None in ligne.values():
                raise ValueError(f"Ligne {lignes.line_num} de longueur incorrecte")
            cle = int(ligne["repetition"]), int(ligne["pli"])
            if cle in scores:
                raise ValueError(f"Pli dupliqué {cle}")
            valeurs = {nom: float(ligne[nom]) for nom in COLONNES}
            if not all(isfinite(v) and 0 <= v <= 1 for v in valeurs.values()):
                raise ValueError(f"C-index invalide au pli {cle}")
            scores[cle] = valeurs
    if set(scores) != {(r, p) for r in REPETITIONS for p in PLIS}:
        raise ValueError("La grille attendue comprend cinq répétitions de cinq plis")
    return scores


def par_repetition(scores: Grille, modele: str) -> list[float]:
    """Chaque pli a le même poids, quel que soit le nombre de paires comparables."""
    return [mean(scores[r, p][modele] for p in PLIS) for r in REPETITIONS]


@dataclass(frozen=True)
class Comparaison:
    ecarts: tuple[float, ...]
    plis_positifs: int

    @property
    def gain(self) -> float:
        return mean(self.ecarts)

    @property
    def repetitions_positives(self) -> int:
        return sum(d > 0 for d in self.ecarts)


def comparer(scores: Grille, candidat: str, reference: str) -> Comparaison:
    """Apparie les modèles sur les mêmes découpages avant toute moyenne."""
    ecarts = {cle: s[candidat] - s[reference] for cle, s in scores.items()}
    moyennes = tuple(mean(ecarts[r, p] for p in PLIS) for r in REPETITIONS)
    return Comparaison(moyennes, sum(d > 0 for d in ecarts.values()))


def rapport(scores: Grille) -> str:
    """Décrit la dispersion entre répétitions, sans test d'indépendance."""
    lignes = [f"{'Modèle':<24} {'C-index':>10} {'Écart-type':>12}"]
    for modele, libelle in MODELES.items():
        valeurs = par_repetition(scores, modele)
        lignes.append(f"{libelle:<24} {mean(valeurs):10.5f} {stdev(valeurs):12.5f}")

    lignes.extend(["", "Écarts appariés sur le registre"])
    for candidat, reference in (
        ("cox_j99", "cox_j0"),
        ("rangs_2_1", "catboost"),
        ("selection_interne", "catboost"),
        ("rangs_adaptatifs", "rangs_2_1"),
    ):
        bilan = comparer(scores, candidat, reference)
        lignes.append(
            f"{MODELES[candidat]} − {MODELES[reference]}  {bilan.gain:+.5f}  "
            f"({bilan.repetitions_positives}/5 répétitions, "
            f"{bilan.plis_positifs}/25 plis en hausse)"
        )

    lignes.extend(["", f"{'Données masquées':<24} {'Visites':>10} {'Médicaments':>12}"])
    for modele in ENSEMBLES:
        visites, medicaments = (
            mean(par_repetition(scores, f"{modele}_{s}")) for s in SCENARIOS
        )
        lignes.append(f"{MODELES[modele]:<24} {visites:10.5f} {medicaments:12.5f}")
    return "\n".join(lignes).replace(".", ",")


if __name__ == "__main__":
    print(rapport(lire_scores()))
