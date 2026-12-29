"""Invariants du calcul et contrôles sur le rapport publié."""

import csv
import tempfile
import unittest
from pathlib import Path
from statistics import mean, stdev

from evaluation import SCORES, comparer, lire_scores, par_repetition


class ComparaisonTests(unittest.TestCase):
    def test_comparaison_appariee_et_egalites(self):
        # Un pli en baisse peut coexister avec une répétition en hausse.
        grille = {
            (r, p): {"a": 0.5, "b": 0.5}
            for r in range(1, 6)
            for p in range(1, 6)
        }
        grille[2, 1]["b"] = 0.75
        grille[2, 2]["b"] = 0.375
        bilan = comparer(grille, "b", "a")
        self.assertEqual(bilan.plis_positifs, 1)
        self.assertEqual(bilan.repetitions_positives, 1)
        self.assertAlmostEqual(bilan.ecarts[1], 0.025)
        self.assertAlmostEqual(bilan.gain, 0.005)
        self.assertAlmostEqual(comparer(grille, "a", "b").gain, -bilan.gain)

    def test_resultats_du_registre(self):
        scores = lire_scores()
        valeurs = par_repetition(scores, "rangs_2_1")
        self.assertAlmostEqual(mean(valeurs), 0.64561, places=5)
        self.assertAlmostEqual(stdev(valeurs), 0.00281, places=5)
        gain = comparer(scores, "rangs_2_1", "catboost")
        self.assertAlmostEqual(gain.gain, 0.00448, places=5)
        self.assertEqual((gain.repetitions_positives, gain.plis_positifs), (5, 24))
        self.assertEqual(comparer(scores, "cox_j99", "cox_j0").repetitions_positives, 3)

    def test_selection_et_masquage(self):
        scores = lire_scores()
        for modele, attendu in (
            ("selection_interne", 0.64434),
            ("rangs_2_1_sans_visites", 0.64015),
            ("rangs_2_1_sans_medicaments", 0.63532),
            ("rangs_1_1_sans_medicaments", 0.63271),
            ("rangs_adaptatifs", 0.64731),
        ):
            with self.subTest(modele=modele):
                self.assertAlmostEqual(mean(par_repetition(scores, modele)), attendu, places=5)

    def test_donnees_incompletes_ou_dupliquees(self):
        with SCORES.open(encoding="utf-8", newline="") as fichier:
            entete, *lignes = csv.reader(fichier)
        for modification in (lignes[:-1], [*lignes, lignes[0]], [lignes[0][:-1], *lignes[1:]]):
            with self.subTest(taille=len(modification)), self.assertRaises(ValueError):
                self.relire([entete, *modification])

    def test_scores_invalides(self):
        with SCORES.open(encoding="utf-8", newline="") as fichier:
            lignes = list(csv.reader(fichier))
        for valeur in ("-0.1", "1.1", "NaN", "inf", ""):
            lignes[1][2] = valeur
            with self.subTest(valeur=valeur), self.assertRaises(ValueError):
                self.relire(lignes)

    def test_ordre_des_lignes_indifferent(self):
        with SCORES.open(encoding="utf-8", newline="") as fichier:
            entete, *lignes = csv.reader(fichier)
        self.assertEqual(self.relire([entete, *reversed(lignes)]), lire_scores())

    @staticmethod
    def relire(lignes):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "scores.csv"
            with chemin.open("w", encoding="utf-8", newline="") as fichier:
                csv.writer(fichier).writerows(lignes)
            return lire_scores(chemin)
