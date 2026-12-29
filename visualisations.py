"""Figures vectorielles du dépôt, calculées sur les seuls résultats agrégés.

Exécuter avec python3 visualisations.py. La bibliothèque standard suffit.
"""

import csv
from html import escape
from pathlib import Path
from statistics import mean

DOSSIER = Path(__file__).resolve().parent / "reports"
TABLEAU = DOSSIER / "benchmarks.csv"
REPETITIONS = [f"rep_{i}" for i in range(1, 6)]
BLEU, VERT, OCRE = "#3956a0", "#087669", "#a14e1f"
ENCRE, GRIS, AXE = "#18324a", "#476074", "#d0dbe5"


def lire_benchmarks(chemin: Path = TABLEAU) -> dict[str, tuple[float, ...]]:
    """Contrôle les cinq répétitions de chaque série avant tout tracé."""
    series = {}
    with chemin.open(encoding="utf-8", newline="") as fichier:
        lignes = csv.DictReader(fichier)
        if lignes.fieldnames != ["cle", "analyse", "configuration", "mesure", *REPETITIONS]:
            raise ValueError("En-tête inattendu")
        for ligne in lignes:
            if None in ligne or not all(ligne.values()):
                raise ValueError(f"Ligne {lignes.line_num} incomplète ou trop longue")
            cle, mesure = ligne["cle"], ligne["mesure"]
            if cle in series:
                raise ValueError(f"Série dupliquée {cle}")
            valeurs = tuple(float(ligne[r]) for r in REPETITIONS)
            if mesure == "choix":
                valide = all(v.is_integer() and 0 <= v <= 5 for v in valeurs)
            else:
                valide = mesure in {"C_externe", "C_interne", "C_apprentissage"}
                valide = valide and all(0 <= v <= 1 for v in valeurs)
            if not valide:
                raise ValueError(f"Mesure ou valeur invalide pour {cle}")
            series[cle] = valeurs
    return series


def nombre(x, signe=False, decimales=5):
    formatage = "+" if signe else ""
    return f"{x:{formatage}.{decimales}f}".replace(".", ",").replace("-", "−")


def texte(x, y, contenu, ancre="start", couleur=ENCRE, taille=21, gras=False):
    poids = ' font-weight="bold"' if gras else ""
    return (
        f'<text x="{x:.1f}" y="{y}" text-anchor="{ancre}" fill="{couleur}" '
        f'font-size="{taille}"{poids}>{escape(str(contenu))}</text>'
    )


def cadre(titre, description, hauteur, dessin):
    """Associe un titre et une description lisibles par les lecteurs d'écran."""
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1056" height="{hauteur}" '
        f'viewBox="0 0 1056 {hauteur}" role="img" aria-labelledby="titre description">',
        f'<title id="titre">{escape(titre)}</title>',
        f'<desc id="description">{escape(description)}</desc>',
        f'<rect x="1" y="1" width="1054" height="{hauteur - 2}" rx="16" '
        f'fill="#f8fafc" stroke="{AXE}" stroke-width="2"/>',
        '<g font-family="Arial, Helvetica, sans-serif">',
        texte(34, 47, titre, taille=26, gras=True),
        f'<path d="M34 73h988" stroke="{AXE}"/>',
        *dessin, "</g>", "</svg>", "",
    ])


def comparaisons(paires, par_modele):
    """Place les deux C-index sur le même axe et affiche leur différence."""
    if par_modele:
        titre, gauche, droite = "Dix modèles de survie", "V4 · 106 variables", "Jeu enrichi · 102 variables"
        depart, pas, entete = 0.600, 0.010, "Modèle"
        description = "Score moyen sur les mêmes 25 plis, par ordre décroissant du score enrichi."
    else:
        titre, gauche, droite = "C-index sur le registre", "CatBoost Cox", "CatBoost + AFT"
        depart, pas, entete = 0.636, 0.004, "Répétition"
        description = "Comparaison par répétition. Chaque répétition réutilise les mêmes patients."

    def position(score):
        return 282 + (score - depart) * 142 / pas

    dessin = [
        f'<circle cx="488" cy="39" r="7" stroke="{BLEU}" stroke-width="3" fill="white"/>',
        texte(506, 46, gauche, taille=20),
        f'<path d="M731 31h16v16h-16Z" fill="{VERT}"/>',
        texte(760, 46, droite, taille=20),
        texte(34, 112, entete, couleur=GRIS, taille=19, gras=True),
        texte(1018, 112, "Écart", "end", GRIS, 19, True),
    ]
    for j in range(5):
        x = 282 + j * 142
        dessin.append(f'<path d="M{x} 129v{len(paires) * 48}" stroke="{AXE}"/>')
        dessin.append(texte(x, 112, nombre(depart + j * pas, False, 3), "middle", GRIS, 18))
    for i, (nom, a, b) in enumerate(paires):
        x1, x2, y = position(a), position(b), 153 + 48 * i
        ecart = nombre(b - a, True)
        description += f" {nom}, {nombre(a)} puis {nombre(b)}."
        dessin.extend([
            texte(34, y + 7, nom),
            f'<path d="M{x1:.1f} {y}H{x2:.1f}" stroke="#8195a6" stroke-width="3"/>',
            f'<circle cx="{x1:.1f}" cy="{y}" r="7" stroke="{BLEU}" stroke-width="3" fill="white"/>',
            f'<path d="M{x2-8:.1f} {y-8}h16v16h-16Z" fill="{VERT}"/>',
            texte(1018, y + 7, ecart, "end", VERT if b >= a else OCRE, 21, True),
        ])
    return cadre(titre, description, 155 + 48 * len(paires), dessin)


def reglage(scores):
    """Comparer chaque méthode à la pénalité fixe dans le bon jeu de plis."""
    methodes = [
        ("grille", "Grille"), ("aleatoire", "Tirage aléatoire"), ("tpe", "Optuna TPE"),
        ("grille_un", "Grille incluant 1"), ("tolerance", "Avec tolérance"),
    ]
    description = "Variations du C-index de Cox ridge par rapport à la pénalité fixe de 1."
    dessin = [
        texte(34, 114, "Recherche", couleur=GRIS, taille=19, gras=True),
        texte(409, 114, "Évaluation externe", "middle", OCRE, 20, True),
        texte(812, 114, "Sélection interne", "middle", VERT, 20, True),
        texte(608, 114, "0", "middle", GRIS, 18),
        f'<path d="M608 130V374" stroke="{GRIS}" stroke-width="2"/>',
    ]
    for i, (cle, nom) in enumerate(methodes):
        y = 154 + 49 * i
        dessin.append(texte(34, y + 7, nom))
        description += f" {nom}."
        for phase, base, couleur in (
            ("externe", "v4", OCRE), ("interne", "fixe_interne", VERT),
        ):
            ecart = scores[f"{cle}_{phase}"] - scores[base]
            description += f" Écart {phase} de {nombre(ecart, True)}."
            x = 608 + ecart * 90000
            dessin.append(f'<path d="M608 {y}H{x:.1f}" stroke="{couleur}" stroke-width="20"/>')
            dessin.append(texte(
                x + (14 if ecart >= 0 else -14), y + 7, nombre(ecart, True),
                "start" if ecart >= 0 else "end", couleur, 20, True,
            ))
    return cadre("Variation du C-index par rapport à λ = 1", description, 402, dessin)


def matrice(titre, entetes, lignes):
    """Échelle commune à toutes les cases d'une figure. Les valeurs sont inscrites."""
    valeurs = [v for _, ligne in lignes for v in ligne]
    bas, haut = min(valeurs), max(valeurs)
    description = "C-index moyen sur les 25 plis. Les scores élevés sont plus foncés."
    dessin = [texte(34, 114, entetes[0], couleur=GRIS, taille=19, gras=True)]
    for j, colonne in enumerate(entetes[1:]):
        mots = colonne.splitlines()
        for k, ligne in enumerate(mots):
            y = 113 + 26 * k - 13 * (len(mots) - 1)
            dessin.append(texte(376 + j * 258, y, ligne, "middle", GRIS, 19, True))
    for i, (nom, ligne) in enumerate(lignes):
        y = 160 + i * 54
        dessin.append(texte(34, y + 7, nom))
        description += f" {nom}."
        for j, valeur in enumerate(ligne):
            x = 376 + j * 258
            intensite = 0.06 + 0.41 * (valeur - bas) / (haut - bas) if haut > bas else 0.06
            colonne = " ".join(entetes[j + 1].splitlines())
            description += f" {colonne}, {nombre(valeur)}."
            dessin.extend([
                f'<rect x="{x-127}" y="{y-25}" width="254" height="50" '
                f'fill="{VERT}" fill-opacity="{intensite:.3f}"/>',
                texte(x, y + 8, nombre(valeur), "middle", taille=22, gras=valeur == haut),
            ])
    return cadre(titre, description, 155 + len(lignes) * 54, dessin)


def figures(series):
    """Associe chaque tracé à ses séries de résultats."""
    scores = {
        cle: mean(v) for cle, v in series.items()
        if not cle.startswith(("poids_", "l2_choix_"))
    }
    paires = [
        (f"Répétition {i}", a, b)
        for i, (a, b) in enumerate(zip(series["cat_final"], series["mix_fixe"], strict=True), 1)
    ]
    modeles = []
    for cle, nom in (
        ("ridge", "Cox ridge"), ("elastic", "Cox elastic net"), ("cat", "CatBoost Cox"),
        ("xgb", "XGBoost AFT"), ("rsf", "Forêt de survie"), ("gb", "Boosting de survie"),
        ("deepsurv", "DeepSurv"), ("deephit", "DeepHit"), ("aft", "AFT de Student"),
        ("kernel", "Cox à noyau"),
    ):
        base = "v4" if cle == "ridge" else f"{cle}_base"
        modeles.append((nom, scores[base], scores[f"{cle}_enrichi"]))
    modeles.sort(key=lambda p: p[2], reverse=True)

    robustesse = []
    for nom, cle, reference in (
        ("AFT de Student", "aft", "aft_final"), ("CatBoost Cox", "cat", "cat_final"),
        ("Poids égaux", "egal", "mix_egal"), ("Poids 2/1", "fixe", "mix_fixe"),
        ("Poids adaptatifs", "adaptatif", "mix_adaptatif"),
    ):
        robustesse.append((nom, [
            scores[reference], scores[f"sans_visites_{cle}"], scores[f"sans_medicaments_{cle}"],
        ]))

    # Le couple (50 %, 0,025) figure déjà parmi les dix modèles de référence.
    grille = []
    for part in (25, 50, 100):
        cles = [
            "elastic_base" if (part, a) == (50, 25) else f"coxnet_{part}_{a}"
            for a in (15, 25, 50)
        ]
        grille.append((f"{part} %", [scores[cle] for cle in cles]))
    return {
        "comparaison.svg": comparaisons(paires, False),
        "modeles.svg": comparaisons(modeles, True),
        "reglage.svg": reglage(scores),
        "robustesse.svg": matrice(
            "C-index après masquage de données à la prédiction",
            ("Modèle", "Référence", "Sans visites", "Sans historique\nmédicamenteux"), robustesse,
        ),
        "coxnet.svg": matrice(
            "Cox elastic net à J99 · grille des pénalités",
            ("Part L1", "α = 0,015", "α = 0,025", "α = 0,050"), grille,
        ),
    }


if __name__ == "__main__":
    for nom, svg in figures(lire_benchmarks()).items():
        (DOSSIER / nom).write_text(svg, encoding="utf-8", newline="\n")
        print(f"reports/{nom}")
