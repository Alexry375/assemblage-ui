"""Fonctions partagées par capturer.py, mesurer.py et verifier.py.

Le navigateur est Chromium lancé par Playwright avec ses réglages par défaut :
pas de faux User-Agent, pas d'extension, pas de contournement.
"""
import os
import pathlib

# Les deux tailles d'écran de référence : ordinateur et téléphone.
TAILLES = {1440: (1440, 900), 390: (390, 844)}

DOSSIER = pathlib.Path(__file__).resolve().parent


def hauteur(largeur):
    """Hauteur de fenêtre associée à une largeur (900 pour un ordinateur, 844 pour un téléphone)."""
    if largeur in TAILLES:
        return TAILLES[largeur][1]
    return 900 if largeur > 500 else 844


def vers_url(cible):
    """Une adresse http(s) reste telle quelle ; un chemin local devient une adresse file://."""
    if cible.startswith(("http://", "https://", "file://")):
        return cible
    chemin = pathlib.Path(cible).expanduser().resolve()
    if chemin.is_dir():
        chemin = chemin / "index.html"
    if not chemin.exists():
        raise SystemExit(f"Fichier introuvable : {chemin}")
    return chemin.as_uri()


def lancer_chromium(p):
    """Lance Chromium. PLAYWRIGHT_CHROMIUM permet d'indiquer un exécutable précis
    si la version installée ne correspond pas à celle qu'attend Playwright."""
    exe = os.environ.get("PLAYWRIGHT_CHROMIUM")
    if exe:
        return p.chromium.launch(executable_path=exe)
    return p.chromium.launch()


def script_mesure():
    return (DOSSIER / "mesure.js").read_text(encoding="utf-8")
