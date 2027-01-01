<!-- LTeX: language=fr-FR -->

# `ocourses/conventions` — conventions de rédaction des cours

Comment on **rédige** un cours : polycopié, exercices, TD, TP, transparents, examens,
activités du site. Ce sont des conventions générales, un guide et pas un carcan : une règle
dit ce qu'on cherche pour le lecteur, et l'auteur garde le dernier mot.

La **version 3** est écrite pour les cours en Quarto : une seule source donne le site, les
PDF, les transparents et les notebooks. Un cours en LaTeX reste sur la
[version 2](https://github.com/ocourses/conventions/tree/v2), qui ne reçoit plus que des
corrections, sur la branche `v2`.

Les conventions disent quoi écrire. Le reste est ailleurs :

| Dépôt | Question à laquelle il répond |
|---|---|
| `ocourses/conventions` (ici) | quel texte, dans quel ordre, avec quelles notations ? |
| [`ocots/doc-engine`](https://github.com/ocots/doc-engine) | comment la source devient-elle un site, des PDF, des transparents et des notebooks ? |
| [`ocots/latex-template`](https://github.com/ocots/latex-template) | quelles commandes et quels environnements, pour quel rendu en PDF ? |
| [`ocots/design-tokens`](https://github.com/ocots/design-tokens) | quelles couleurs et quel style ? |
| [`ocourses/site-kit`](https://github.com/ocourses/site-kit) | avec quelles briques construire une activité interactive ? |
| [`ocots/publish-tool`](https://github.com/ocots/publish-tool) | comment publier un cours en LaTeX vers le dépôt des étudiants ? |
| [`ocourses/lint`](https://github.com/ocourses/lint) | quelles règles un outil vérifie-t-il dans un cours en LaTeX ? |

---

## À lire dans cet ordre

1. **[`communes.md`](communes.md)** — le socle : ce qui vaut sur tous
   les supports (langue, typographie, mots et notations, macros, renvois, listes, cours
   ouvert). **À lire dans tous les cas** ; en LaTeX, avec **[`latex.md`](latex.md#règles-communes)**.
2. Le fichier du support sur lequel on travaille :
   - **[`poly.md`](poly.md)** — polycopié (`P1`–`P7`, `P9`, `P13`–`P15`)
     et, pour ses exercices, **[`exercices.md`](exercices.md)** (`EXO1`–`EXO5`)
   - **[`slides.md`](slides.md)** — transparents (`SL1`–`SL16`) ; en LaTeX, aussi **[`latex.md`](latex.md#transparents)**
   - **[`td.md`](td.md)** — TD et corrigés ; en LaTeX, aussi **[`latex.md`](latex.md)**
   - **[`tp.md`](tp.md)** — travaux pratiques en machine (`TP1`–`TP14`)
   - **[`exam.md`](exam.md)** — sujets d'examen (`EX1`–`EX7`) ; en LaTeX, aussi **[`latex.md`](latex.md)**
   - **[`site.md`](site.md)** — pages et activités du site d'un cours (23 règles, de `WEB1` à
     `WEB30`) ; un site séparé suit la page de la
     [v2.17.0](https://github.com/ocourses/conventions/blob/v2.17.0/site.md)
   - **[`illustrations.md`](illustrations.md)** — quand illustrer, et d'où vient une figure, sur
     tous les supports (`ILL1`–`ILL6`)
   - **[`versions.md`](versions.md)** — numéros de version, journal pour les étudiants,
     rentrée (`VC2`, `VC4`, `VC5`)
3. **[`methode.md`](methode.md)** — comment se déroule une passe de relecture :
   périmètre, salves, vérification, traductions, suivi, format du rapport ; en LaTeX, aussi
   **[`latex.md`](latex.md)**

Pour les lecteurs d'un cours, **[`comment-cest-fait.md`](comment-cest-fait.md)** dit comment il
est écrit, relu et mis à jour.

En annexe, **[`template.md`](template.md)** — l'historique des sept chantiers
de révision du template LaTeX. Les sept chantiers sont désormais appliqués au
template ; le fichier est conservé ici parce que les règles et les documents
de support le citent encore. Il ne constitue pas une proposition à appliquer.

Le fil conducteur, si on ne devait retenir qu'une phrase :

> **On n'enchaîne jamais des boîtes sans texte autour.** Chaque boîte est amenée
> par une phrase qui dit *pourquoi elle arrive*, et suivie d'une phrase qui
> *exploite* ce qu'elle apporte. Le lecteur ne doit jamais tomber sur un énoncé
> sans savoir ce qu'on cherche à en faire.

---

## Installation dans un cours

Les conventions se montent en sous-module, à une version choisie :

```bash
git submodule add https://github.com/ocourses/conventions conventions
git -C conventions checkout vX.Y.Z
git add .gitmodules conventions
git commit -m "chore: ajoute le sous-module conventions"
```

Il n'y a rien à configurer. Le site d'un cours en Quarto renvoie de lui-même ses lecteurs à
[`comment-cest-fait.md`](comment-cest-fait.md), dans la version choisie : cette page explique
comment le cours est écrit et relu.

Pour changer de version, choisir un autre tag de la même façon, puis enregistrer
le pointeur dans un commit (voir [Versions](#versions)).

### Pour un agent `ocourses/agents`

Aucune modification d'infra : l'étape « Sous-modules privés » du workflow
réutilisable initialise **tous** les sous-modules déclarés dans `.gitmodules`.
L'agent trouve donc `conventions/` sur disque, à la version épinglée par ce
cours. La résolution (`conventions/` du cours, sinon clone par le script) est
faite par la couche mécanique, pas par l'agent — il n'a ni `webfetch` ni
`websearch`.

---

## Vérifier et corriger

**Dans un cours en Quarto**, le moteur signale deux règles pendant la construction :
[P2](poly.md#p2--pas-de-blocs-isolés-ou-enchaînés-sans-texte) (deux boîtes sans texte entre elles) et
[P5](poly.md#p5--une-remarque-est-un-aparté-que-lon-peut-sauter) (plus de trois remarques d'affilée). Ce sont des avertissements, qui
n'arrêtent rien. `./build serve` les montre aussi sur la page concernée.

**Dans un cours en LaTeX**, donc sur la version 2, l'outil est
[`ocots-lint`](https://github.com/ocourses/lint). Son README documente les commandes, les
options et les garanties. Trois relais l'appellent depuis la racine du cours, à la version
que les conventions épinglent dans `bin/ocots-lint` ; ils demandent
[`uv`](https://docs.astral.sh/uv/).

```bash
./conventions/bin/verifier               # signale
./conventions/bin/nettoyer               # corrige ce qui est mécanique
./conventions/bin/ocots-lint couverture  # dit quelles règles sont vérifiées
```

Quand et comment vérifier pendant une relecture :
[`methode.md`](methode.md#la-vérification-suit-chaque-salve), et ses commandes en LaTeX dans
[`latex.md`](latex.md#la-vérification-dune-salve).

**L'outil aide à l'analyse ; il ne certifie rien.** Seules les règles
*mécaniques* sont outillées. Une règle qui demande de l'interprétation
([C2](latex.md#le-signal-de-c2--mesurer-avec-grep),
[P1](latex.md#le-signal-de-p1--compter-les-renvois)…) se mesure à la place avec une commande
`grep`, donnée dans `latex.md` : elle donne l'ampleur, elle ne décide pas. Et les
règles qui portent le plus —
[P1](poly.md#p1--placement-des-hypothèses),
[P4](poly.md#p4--un-résultat-qui-nest-pas-exploité-na-pas-été-posé),
[P7](poly.md#p7--ouverture-de-chapitre-et-de-section) — ne sont pas
outillables du tout : zéro trouvaille ne veut pas dire règle respectée.

## Citer une règle : épingler la version

Les journaux de relecture et les messages de commit citent les règles par leur
identifiant. Plutôt que de **figer** la numérotation pour toujours, on
**épingle la version** des conventions appliquée — ce qui laisse la liberté de
réordonner, fusionner ou scinder les règles.

### Les identifiants

| Fichier | Espace |
|---|---|
| `communes.md` | `C1`–`C7` |
| `poly.md` | `P1`–`P7`, `P9`, `P13`–`P15` |
| `exercices.md` | `EXO1`–`EXO5` |
| `slides.md` | `SL1`–`SL16` |
| `td.md` | `TD1`, `TD4`, `TD5`, `TD10`–`TD12` |
| `tp.md` | `TP1`–`TP14` |
| `latex.md` | `P8`, `P11`, `P12`, `TD2`, `TD3`, `TD7`–`TD9` : propres aux cours en LaTeX ; les moyens de `C1`–`C6`, des autres règles `P`, des règles `SL`, de `EX1`–`EX7` et de la méthode en LaTeX |
| `exam.md` | `EX1`–`EX7` |
| `site.md` | `WEB1`, `WEB2`, `WEB5`, `WEB7`, `WEB8`, `WEB10`, `WEB11`, `WEB13`–`WEB15`, `WEB17`, `WEB18`, `WEB20`–`WEB30` |
| `illustrations.md` | `ILL1`–`ILL6` |
| `versions.md` | `VC2`, `VC4`, `VC5` |

Un identifiant **préfixé** (`P5`, `C2`) dit à lui seul qu'il désigne ces
conventions-ci. Un **nombre nu** (« règle 5 ») est une citation antérieure à ce
dépôt : voir [`CHANGELOG.md`](CHANGELOG.md) pour la correspondance.

Un programme lit la même liste dans [`regles.json`](regles.json) : pour chaque règle, son
titre, sa page, son ancre, les cours qu'elle concerne (`tous` ou `latex`) et ses garanties
(`exacte`, `signalée`, ou une liste vide). Une garantie peut ne couvrir qu'une partie de la
règle : le tableau « Ce qui est vérifié » de la page dit laquelle. Ce fichier s'écrit avec
`./bin/regles`, à partir des pages ; les tests échouent s'il n'est plus à jour.

### Toute passe de relecture épingle sa version

Le fichier de suivi (`reports/<passe>/00-suivi.md`, ou le fichier de run d'un
agent) porte, en tête :

```text
Conventions : ocourses/conventions v2.1.0 (commit 1a2b3c4)
```

```bash
git -C conventions describe --tags --always
```

C'est ce qui rend une trace de relecture relisable des années plus tard : on
sait quelles règles étaient en vigueur, et on peut les retrouver exactement.
Le pointeur de sous-module l'enregistre déjà dans l'historique du cours ;
l'écrire dans le suivi le rend lisible sans fouiller le `git log`.

### Versions

Les conventions suivent [SemVer](https://semver.org/lang/fr/). L'interface
publique, ce sont les **identifiants de règle** : ce qu'une trace de relecture
cite.

| | Ce qui la fait monter |
|---|---|
| **majeur** | un identifiant change de sens : règle renumérotée, fusionnée, scindée, retirée |
| **mineur** | règle ajoutée, durcie ou assouplie ; identifiants inchangés |
| **correctif** | reformulation, exemples, cas concrets, coquilles |

Tout changement majeur porte sa **table de correspondance** dans
[`CHANGELOG.md`](CHANGELOG.md), pour qu'une trace ancienne reste lisible.

Publier une version :

1. une PR `chore(release): vX.Y.Z` où la section « Non publié » du CHANGELOG
   devient `## vX.Y.Z — date` ;
2. sa fusion suffit : le workflow `release.yml` (l'action commune
   `ocots/agent-rules/actions/release`) pose le tag sur le commit de merge et
   crée la release GitHub, avec la section du CHANGELOG pour notes. Aucun tag
   à la main ;
3. attendre la fin du workflow avant d'avancer un cours à cette version. Si la
   release GitHub manque alors que le tag existe, relancer le workflow
   (`gh workflow run release.yml`) : il la crée.

---

## Ce qui reste dans le dépôt de cours

Ce dépôt porte les **règles**. Restent propres à chaque cours, dans le
suivi de la passe (`reports/<passe>/00-suivi.md`) :

- le **décor de section** (règle [P7](poly.md#p7--ouverture-de-chapitre-et-de-section)) — la liste
  des objets courants du cours :
  $x, u, y, f, g$ en automatique ; $E, F, U, x$ en calcul différentiel ;
  $(X, \mathcal{A}, \mu)$ en mesure et intégration ;
- les **cas concrets repérés** dans les fichiers du cours (`fichier:ligne`) ;
- les **arbitrages de terminologie** propres au cours (« point d'équilibre »
  plutôt que « point de fonctionnement », « Lyapunov » plutôt que
  « Liapounov »…).

Pour un site séparé, le `site/CONVENTIONS.md` du cours ne garde que ses
arbitrages et renvoie à la page
[`site.md` de la v2.17.0](https://github.com/ocourses/conventions/blob/v2.17.0/site.md)
pour le reste : la page de
référence, le tableau des rôles de ses couleurs
(`WEB11`), ses
notations, ses briques propres et l'ordre de son catalogue.

---

## État

Où en est chaque page de la version 3 :

| Fichier | État |
|---|---|
| `td.md`, `exam.md`, `site.md` | réécrites pour la version 3, jugées avec l'auteur sur un essai |
| `communes.md` | réécrite pour la version 3, jugée avec l'auteur sur un essai |
| `exercices.md`, `tp.md`, `illustrations.md`, `versions.md` | nouvelles dans la version 3, jugées avec l'auteur sur un essai |
| `latex.md` | règles de la version 2 déplacées, relues avec l'auteur |
| `methode.md`, `poly.md`, `slides.md` | réécrites pour la version 3, jugées avec l'auteur sur un essai |
| `template.md` | historique du template LaTeX |

---

## Origine

Les 14 règles du polycopié ont été dégagées pendant la relecture ligne à ligne
de `ocourses/calcul-differentiel-edo-enseignants`
(`reports/poly-update-2026/06-regles-style-relecture.md`), puis reprises et
adaptées aux noms d'environnements `ocots` sur
`ocourses/automatique-enseignants`
(`reports/poly-relecture-2026/06-regles-style-relecture.md`). Ce dépôt met fin à
la duplication : les règles vivent ici, les cours n'en gardent que les
adaptations.

## Licence

[MIT](LICENSE).
