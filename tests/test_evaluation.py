"""Invariants du calcul et contrôles sur le rapport publié."""

import csv
import tempfile
import unittest
from pathlib import Path
from statistics import mean, stdev
from xml.etree import ElementTree

from evaluation import COLONNES, SCORES, comparer, lire_scores, par_repetition
from visualisations import DOSSIER, TABLEAU, figures, lire_benchmarks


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


class BenchmarkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.series = lire_benchmarks()
        cls.scores = lire_scores()

    def test_coherence_des_deux_tableaux(self):
        cles = {
            "cox_j0": "v2", "cox_j99": "v3", "aft": "aft_final", "catboost": "cat_final",
            "rangs_1_1": "mix_egal", "rangs_2_1": "mix_fixe",
            "selection_interne": "mix_imbrique", "rangs_adaptatifs": "mix_adaptatif",
        }
        for scenario in ("sans_visites", "sans_medicaments"):
            for nom in ("rangs_1_1", "rangs_2_1", "rangs_adaptatifs"):
                cles[f"{nom}_{scenario}"] = f"{scenario}_{cles[nom].removeprefix('mix_')}"
        self.assertEqual(set(cles), set(COLONNES))
        self.assertEqual(len(self.series), 149)
        for modele, cle in cles.items():
            moyennes = par_repetition(self.scores, modele)
            for a, b in zip(self.series[cle], moyennes, strict=True):
                with self.subTest(modele=modele):
                    # Chaque fichier arrondit séparément à douze décimales.
                    self.assertAlmostEqual(a, b, delta=1.1e-12)

    def test_comparaisons_appariees(self):
        paires = [
            ("v4" if cle == "ridge" else f"{cle}_base", f"{cle}_enrichi")
            for cle in ("ridge", "elastic", "cat", "xgb", "gb", "rsf",
                        "deephit", "deepsurv", "kernel", "aft")
        ]
        gains = [mean(self.series[b]) - mean(self.series[a]) for a, b in paires]
        self.assertEqual(sum(d > 0 for d in gains), 9)
        self.assertAlmostEqual(max(gains), 0.00834, places=5)
        ecarts = [
            x - y for x, y in zip(
                self.series["coxnet_50_50"], self.series["coxnet_100_25"], strict=True
            )
        ]
        self.assertAlmostEqual(mean(ecarts), 0.00047, places=5)
        self.assertAlmostEqual(stdev(ecarts), 0.00026, places=5)

    def test_selection_interne_et_evaluation_externe(self):
        scores = {cle: mean(v) for cle, v in self.series.items()}
        for methode in ("grille", "aleatoire", "tpe", "grille_un", "tolerance"):
            with self.subTest(methode=methode):
                self.assertGreater(scores[f"{methode}_interne"], scores["fixe_interne"])
                self.assertLess(scores[f"{methode}_externe"], scores["v4"])
        self.assertAlmostEqual(scores["grille_externe"] - scores["v4"], -0.00245, places=5)
        self.assertAlmostEqual(scores["grille_interne"] - scores["fixe_interne"], 0.00310, places=5)
        self.assertAlmostEqual(scores["mix_imbrique"] - scores["mix_fixe"], -0.00127, places=5)

    def test_un_choix_par_pli_externe(self):
        for prefixe, indices, totaux in (
            ("poids_", (0, 2, 3, 4, 6), [0, 2, 10, 12, 1]),
            ("l2_choix_", range(1, 9), [0, 0, 0, 2, 13, 9, 1, 0]),
        ):
            choix = [self.series[f"{prefixe}{i}"] for i in indices]
            self.assertEqual([sum(v) for v in choix], totaux)
            self.assertEqual([sum(r) for r in zip(*choix, strict=True)], [5] * 5)

    def test_rejet_des_series_invalides(self):
        with TABLEAU.open(encoding="utf-8", newline="") as fichier:
            en_tete, premiere, *_ = csv.reader(fichier)
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "benchmarks.csv"
            for mesure, valeur in (
                ("C_externe", "nan"), ("C_interne", "4"), ("choix", "1.5"),
                ("choix", "6"), ("inconnue", "0"),
            ):
                donnees = [*premiere[:3], mesure, valeur, "0", "0", "0", "0"]
                with chemin.open("w", encoding="utf-8", newline="") as fichier:
                    csv.writer(fichier).writerows([en_tete, donnees])
                with self.subTest(mesure=mesure, valeur=valeur), self.assertRaises(ValueError):
                    lire_benchmarks(chemin)

    def test_graphiques_reproductibles_et_accessibles(self):
        sorties = figures(self.series)
        self.assertEqual(set(sorties), {
            "modeles.svg", "comparaison.svg", "reglage.svg", "coxnet.svg", "robustesse.svg",
        })
        for nom, svg in sorties.items():
            with self.subTest(nom=nom):
                self.assertEqual((DOSSIER / nom).read_text(encoding="utf-8"), svg)
                racine = ElementTree.fromstring(svg)
                self.assertEqual(racine.get("role"), "img")
                for identifiant in racine.attrib["aria-labelledby"].split():
                    self.assertTrue(racine.find(f".//*[@id='{identifiant}']").text)
