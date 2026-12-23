"""Tests des pages traduites : `<page>.<langue>.md` suit `<page>.md`.

    python3 -m unittest discover -s tests

Seule la page du lecteur (`comment-cest-fait.md`) est traduite. Rien ne vérifie la
traduction elle-même ; ces tests signalent une version oubliée quand l'autre change de
plan ou de liens.
"""

import re
import sys
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
TRADUCTION = re.compile(r"^(?P<page>.+)\.(?P<langue>[a-z]{2})\.md$")
TITRE = re.compile(r"^(#{1,6})\s+\S", re.M)
LIEN = re.compile(r"\]\(([^)\s]+)\)")


def plan(texte):
    """Les niveaux des titres, dans l'ordre."""
    return [len(m.group(1)) for m in TITRE.finditer(texte)]


def liens(texte, sauf):
    """Les cibles des liens, sans celui qui mène à l'autre version."""
    return sorted(x for x in LIEN.findall(texte) if x != sauf)


def ecarts(page, original, traduction, texte, texte_traduit):
    """Ce qui distingue une traduction de son original : une phrase par écart."""
    trouves = []
    if plan(texte) != plan(texte_traduit):
        trouves.append(f"{traduction}: pas les mêmes titres que {original} "
                       f"({plan(texte_traduit)} au lieu de {plan(texte)})")
    if traduction not in LIEN.findall(texte):
        trouves.append(f"{original}: pas de lien vers {traduction}")
    if original not in LIEN.findall(texte_traduit):
        trouves.append(f"{traduction}: pas de lien vers {original}")
    if liens(texte, traduction) != liens(texte_traduit, original):
        trouves.append(f"{traduction}: ne cite pas les mêmes documents que {original}")
    return trouves


class Ecarts(unittest.TestCase):
    """Le contrôle signale ce qu'il doit signaler."""

    FR = "# Titre\n\n[English](p.en.md)\n\n## Un\n\nVoir [x](x.md).\n"
    EN = "# Title\n\n[Français](p.md)\n\n## One\n\nSee [x](x.md).\n"

    def verifier(self, fr, en):
        return ecarts("p", "p.md", "p.en.md", fr, en)

    def test_accord(self):
        self.assertEqual(self.verifier(self.FR, self.EN), [])

    def test_section_oubliee(self):
        trouves = self.verifier(self.FR + "\n## Deux\n", self.EN)
        self.assertEqual(len(trouves), 1)
        self.assertIn("pas les mêmes titres", trouves[0])

    def test_niveau_different(self):
        self.assertIn("pas les mêmes titres",
                      self.verifier(self.FR, self.EN.replace("## One", "### One"))[0])

    def test_lien_vers_l_autre_version(self):
        self.assertEqual(self.verifier(self.FR.replace("p.en.md", "y.md"), self.EN)[0],
                         "p.md: pas de lien vers p.en.md")

    def test_document_cite_oublie(self):
        self.assertEqual(self.verifier(self.FR, self.EN.replace("[x](x.md)", "x")),
                         ["p.en.md: ne cite pas les mêmes documents que p.md"])


class Pages(unittest.TestCase):
    def test_les_traductions_suivent_leur_original(self):
        traductions = [p for p in sorted(RACINE.glob("*.md")) if TRADUCTION.match(p.name)]
        self.assertIn("comment-cest-fait.en.md", [p.name for p in traductions])
        for p in traductions:
            with self.subTest(page=p.name):
                page = TRADUCTION.match(p.name)["page"]
                original = RACINE / f"{page}.md"
                self.assertTrue(original.is_file(), f"{p.name}: pas de {original.name}")
                self.assertEqual(ecarts(page, original.name, p.name, original.read_text("utf-8"),
                                        p.read_text("utf-8")), [])


if __name__ == "__main__":
    sys.exit(unittest.main())
