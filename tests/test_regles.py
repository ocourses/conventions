"""Tests de bin/regles : regles.json dit la même chose que les pages.

    python3 -m unittest discover -s tests
"""

import importlib.machinery
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]


def charger():
    chargeur = importlib.machinery.SourceFileLoader("regles", str(RACINE / "bin/regles"))
    module = importlib.util.module_from_spec(
        importlib.util.spec_from_loader("regles", chargeur))
    chargeur.exec_module(module)
    return module


R = charger()

POLY = """# Le cours

### P1 — Une règle

### P2 — Une `autre` règle

```markdown
### P3 — un exemple, pas une règle
```

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| signalée, par le moteur | un avertissement | P2 |
| aucune | un humain relit | P1, et le reste de P2 |
"""


class Liste(unittest.TestCase):
    def test_une_page(self):
        regles = R.liste({"poly.md": POLY})
        self.assertEqual(list(regles), ["P1", "P2"])
        self.assertEqual(regles["P1"]["garanties"], [])
        self.assertEqual(regles["P2"], {
            "titre": "Une `autre` règle", "page": "poly.md",
            "ancre": "p2--une-autre-règle", "cours": "tous", "garanties": ["signalée"]})

    def test_latex_ne_donne_que_ses_regles(self):
        regles = R.liste({"latex.md": "## P2 — En LaTeX\n\n## P8 — Propre\n", "poly.md": POLY})
        self.assertEqual(regles["P2"]["page"], "poly.md")
        self.assertEqual((regles["P8"]["page"], regles["P8"]["cours"]), ("latex.md", "latex"))

    def test_l_ordre_est_celui_des_nombres(self):
        self.assertEqual(list(R.liste({"a.md": "### SL10 — a\n### SL2 — b\n"})),
                         ["SL2", "SL10"])

    def test_un_intervalle(self):
        self.assertEqual(R.citees("SL1, SL6 à SL8"), ["SL1", "SL6", "SL7", "SL8"])


class Refus(unittest.TestCase):
    def refuse(self, pages, message):
        with self.assertRaises(R.Erreur) as e:
            R.liste(pages)
        self.assertIn(message, str(e.exception))

    def test_deux_fois_la_meme_regle(self):
        self.refuse({"poly.md": POLY, "td.md": "### P2 — Encore\n"}, "P2 est déjà dans")

    def test_un_tableau_qui_cite_une_regle_absente(self):
        self.refuse({"poly.md": POLY.replace("| P2 |", "| P2, P9 |")}, "cite P9")

    def test_une_garantie_inconnue(self):
        self.refuse({"poly.md": POLY.replace("signalée,", "probable,")}, "garantie inconnue")


class Commande(unittest.TestCase):
    """La commande, dans une copie : écrire, puis vérifier."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.racine)
        (self.racine / "bin").mkdir()
        for nom in ("regles", "liens"):
            shutil.copy(RACINE / "bin" / nom, self.racine / "bin" / nom)
        (self.racine / "poly.md").write_text(POLY, encoding="utf-8")

    def lancer(self, *args):
        return subprocess.run([sys.executable, str(self.racine / "bin/regles"), *args],
                              capture_output=True, text=True, check=False)

    def test_ecrire_puis_verifier(self):
        self.assertEqual(self.lancer("--verifier").returncode, 1)
        self.assertEqual(self.lancer().returncode, 0)
        self.assertEqual(self.lancer("--verifier").returncode, 0)
        lue = json.loads((self.racine / "regles.json").read_text(encoding="utf-8"))
        self.assertEqual((lue["format"], list(lue["regles"])), (1, ["P1", "P2"]))

    def test_un_titre_change(self):
        self.lancer()
        (self.racine / "poly.md").write_text(POLY.replace("Une règle", "Un titre"),
                                             encoding="utf-8")
        r = self.lancer("--verifier")
        self.assertEqual(r.returncode, 1)
        self.assertIn("n'est plus à jour", r.stderr)

    def test_argument_inconnu(self):
        self.assertEqual(self.lancer("--autre").returncode, 2)


class CeDepot(unittest.TestCase):
    def test_la_liste_est_a_jour(self):
        self.assertEqual(R.main(["--verifier"]), 0, "lancer ./bin/regles")

    def test_le_tableau_du_readme(self):
        texte = (RACINE / "README.md").read_text(encoding="utf-8")
        section = texte.split("### Les identifiants", 1)[1].split("\n###", 1)[0]
        annoncees = {}
        for page, espace in re.findall(r"^\| `([a-z]+\.md)` \| (.+) \|$", section, re.M):
            espace = espace.split(" : ")[0]     # latex.md : le reste est un commentaire
            annoncees[page] = R.citees(espace.replace("`–`", " à ").replace("`", ""))
        par_page = {}
        for regle, r in R.liste(R.lire(RACINE)).items():
            par_page.setdefault(r["page"], []).append(regle)
        self.assertEqual(annoncees, par_page)


if __name__ == "__main__":
    unittest.main()
