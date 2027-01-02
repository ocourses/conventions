<!-- LTeX: language=fr-FR -->

# Journal des versions

Une passe de relecture **épingle la version** de ces conventions
(voir [`README.md`](README.md#citer-une-règle--épingler-la-version)). Ce fichier
dit ce qui a changé d'une version à l'autre — en particulier tout renommage ou
réordonnancement de règle, pour qu'une trace ancienne reste relisible.

```bash
git -C conventions describe --tags --always
```

---

## v3.6.0 — 2027-01-02

- **`C2` est complétée** (`communes.md`) : un signe ajouté à un symbole (indice, barre, chapeau, exposant) garde le même sens dans tout le cours ; ce qui ne varie pas ne s'écrit pas, un signe qui ne distingue rien se retire, une dépendance ne s'écrit que si elle est vraie. Aucun identifiant ne change. Tirée de la reprise des notations du cours de contrôle optimal.

## v3.5.0 — 2027-01-01

- **Une règle pour les courbes** (`illustrations.md`, `ILL6`) : des courbes que chacun distingue. La couleur ne suffit jamais : deux signes au moins par courbe (couleur et style de trait ou marqueur), palette d'Okabe et Ito, une légende par panneau, références en noir fin, style partagé par une fonction. `tp.md` (`TP6`) y renvoie. Aucun identifiant ne change.

## v3.4.1 — 2027-01-01

- **`site.md`** : le tableau « Dans la source » cite `champsPoint()` et `moletteLog()`, deux briques de `site-kit` v0.12.0, pour `WEB14`. Aucune règle ne change.

## v3.4.0 — 2027-01-01

- **Une règle pour l'index** (`poly.md`, `P15`) : un terme défini a son entrée, là où il est
  défini ; on y met les mots que le lecteur chercherait, synonymes compris ; forme d'une
  entrée (singulier, nom d'abord, sous-entrée) ; un théorème nommé a son entrée. Elle reprend
  la seule phrase que `P14` consacrait à l'index, qui renvoie désormais à `P15`. Le moteur
  signale déjà une part de ce qu'elle demande.
- **`C2` est complétée** (`communes.md`) : un mot qui sert pour plusieurs notions est toujours
  précisé, dans le texte comme dans l'index. Aucun identifiant ne change. Pour #103.
- **Les pages du site, pas seulement les activités** (`site.md`, qui s'intitule désormais
  « Le site : pages et activités »). Quatre règles nouvelles : sur un téléphone, rien ne fait
  défiler la page en largeur (`WEB27`) ; en thème sombre, une figure garde son sens et ses
  contrastes (`WEB28`) ; tout s'atteint au clavier, dans l'ordre de la page (`WEB29`) ; une
  figure a un texte qui dit ce qu'elle montre (`WEB30`).
- **`WEB15` est durcie** : elle vaut aussi pour une figure animée du texte, et demande un
  bouton pause, une image fixe qui dit la même chose, et rien qui démarre seul pour qui a
  demandé moins de mouvement. Aucun identifiant ne change. Pour #104.

## v3.3.0 — 2027-01-01

- **Les TP relient la théorie et l'expérience numérique** (`tp.md`). Six règles nouvelles :
  répartir les activités sur l'ensemble des TP d'un cours, sans part de temps imposée (`TP9`),
  confronter l'expérience à la théorie (`TP10`), faire varier les paramètres (`TP11`), juger un
  résultat (`TP12`), programmer puis utiliser un outil reconnu (`TP13`), commencer par la mise
  en place, avec un notebook facultatif (`TP14`).
- **Trois règles complétées** : les objectifs disent ce que le TP met en avant (`TP1`) ; le
  papier et le crayon servent aussi à l'analyse (`TP2`, qui change de titre, donc d'ancre) ; un
  test porte aussi sur un cas quelconque (`TP5`). Aucun identifiant ne change.

## v3.2.0 — 2026-12-31

- **ILL5, l'image d'une carte** (`illustrations.md`) : une image de la page d'accueil se lit à
  200 px de large. Une idée, un même cadre, deux étiquettes au plus, des traits épais, fixe, et
  des courbes calculées à partir de leur formule. Essayée sur les sept cartes du cours de
  contrôle optimal (ocourses/controle-optimal.dev#10).

## v3.1.0 — 2026-12-26

- **La liste des règles, lisible par un programme** : [`regles.json`](regles.json), écrite par
  `bin/regles` à partir des pages. Les tests vérifient qu'elle est à jour, et que le tableau
  des identifiants du README donne les mêmes règles. Aucune règle ne change.
- **P2 et TD11, possibles avec le moteur** : `doc-engine` v0.13.0 accepte des exemples présentés
  ensemble, et une version courte dans un exercice corrigé. Les deux encadrés « Pas encore
  possible » sont retirés. Les règles ne changent pas.
- **« Comment ce cours est fait »** (fr, en) : la page ne promet plus que ce qui est fait. Un
  changement de fond est soumis à l'auteur, parfois après son intégration ; les salves sont
  relues par l'agent ; on évite, sans dire « jamais », d'enchaîner des énoncés sans texte. Aucune
  règle ne change.

## v3.0.0 — 2026-12-26

**Version majeure**, écrite pour les cours en Quarto. Toutes les pages de règles sont
réécrites, et des identifiants sont retirés ou déplacés : les tables ci-dessous disent,
page par page, ce que devient chaque règle. Un cours en LaTeX reste sur la version 2, qui
ne reçoit plus que des corrections, sur la branche
[`v2`](https://github.com/ocourses/conventions/tree/v2).

### `td.md` réécrite, `latex.md` créée

Les règles de TD sont réécrites pour les cours en Quarto. Ce qui ne vaut que pour LaTeX
passe, sans changement de fond, dans [`latex.md`](latex.md). Le corrigé s'adresse
désormais à l'étudiant, qui s'en sert comme modèle.

| Version 2 | Version 3 | Ce qui change |
|---|---|---|
| `TD1` | `TD1` | même sens, plus courte ; la comparaison des macros est dans `latex.md` |
| `TD2` | `TD2`, dans `latex.md` | en Quarto, l'exercice n'est écrit qu'une fois |
| `TD3` | `TD3`, dans `latex.md` | en Quarto, les questions sont une liste numérotée |
| `TD4` | `TD4` | même sens, plus courte |
| `TD5` | `TD5` | même sens, plus courte |
| `TD6` | **retirée** | « corrigés synthétiques, pour les intervenants » : remplacée par `TD10` (le corrigé complet, pour l'étudiant) et `TD11` (la version courte) |
| `TD7` | `TD7`, dans `latex.md` | en Quarto, le moteur tire les deux versions de la même source |
| `TD8` | `TD8`, dans `latex.md` | en Quarto, le moteur place le corrigé |
| `TD9` | `TD9`, dans `latex.md` | sans objet en Quarto |
| — | `TD10`, `TD11` | nouvelles, à la place de `TD6` |
| — | `TD12` | nouvelle : objectifs en tête, volume de la séance, « Pour aller plus loin » |

`EX6` suit : le corrigé d'un examen est rédigé selon `TD10`, et non plus selon `TD6`.

### `exercices.md` créée

Les exercices écrits dans un chapitre ont leur page.

| Version 2 | Version 3 | Ce qui change |
|---|---|---|
| `P2`, exception des séries d'exercices | `P2`, précisée par `EXO2` et `EXO3` | la série n'est toujours pas commentée entre ses exercices, mais chaque groupe s'ouvre sur une phrase d'objectif |
| `P3`, « Les exercices aussi » | `P3`, précisée par `EXO1` | même sens |
| — | `EXO1` à `EXO5` | nouvelles : au fil du texte, groupes par objectif, rien entre les exercices, du direct au long, tous corrigés |

### `tp.md` créée

La version 2 n'avait aucune règle sur les TP. `TP1` à `TP8` sont nouvelles : objectifs et
durée, calcul sur feuille d'abord, ce qui est donné et ce qui est à écrire, documentation de
la fonction à compléter, test après chaque fonction, question sur ce qui s'affiche, corrigé,
même résultat sur toute machine. Aucune règle existante ne change.

### `exam.md` réécrite

Les règles sur les examens gardent leur numéro et leur titre. Elles sont réécrites pour les
cours en Quarto ; les moyens propres à LaTeX passent dans [`latex.md`](latex.md#sujets-dexamen).
Les mesures faites sur les sujets restent dans la v2.17.0.

| Version 2 | Version 3 | Ce qui change |
|---|---|---|
| `EX1` | `EX1` | même sens, plus courte |
| `EX2` | `EX2` | précisée : dire aussi s'il faut justifier, et ce qui se rend à part |
| `EX3` | `EX3` | même sens, plus courte |
| `EX4` | `EX4` | précisée : l'énoncé donne la réponse dont la suite se sert, ou la fait admettre |
| `EX5` | `EX5` | précisée : refaire le sujet en entier, des questions accessibles tôt |
| `EX6` | `EX6` | précisée : chaque question a son corrigé, avec ce que l'étudiant connaît le jour de l'épreuve |
| `EX7` | `EX7` | précisée : une notation absente du cours est définie dans l'énoncé |

### `site.md` réécrite

La page ne parle plus que des activités d'un cours en Quarto. Un cours qui a un site séparé
suit la page de la [v2.17.0](https://github.com/ocourses/conventions/blob/v2.17.0/site.md),
comme un cours en LaTeX. Les règles gardent leur numéro ; elles sont rangées dans l'ordre où
l'on s'en sert, et les noms des briques sont réunis dans « Dans la source ».

| Version 2 | Version 3 | Ce qui change |
|---|---|---|
| `WEB1` | `WEB1` | même sens, plus courte ; reprend `WEB19` |
| `WEB2` | `WEB2` | même sens, plus courte ; reprend de `WEB3` la figure qui rétrécit avant le texte |
| `WEB3`, `WEB4`, `WEB6`, `WEB9` | **retirées** | ce que `site-kit` fait déjà ; les moyens utiles sont dans « Dans la source » |
| `WEB5` | `WEB5` | même sens, plus courte |
| `WEB7` | `WEB7` | reprend `WEB12` : un lien vers la définition du cours, sans second glossaire |
| `WEB8` | `WEB8` | même sens, plus courte |
| `WEB10`, `WEB11` | `WEB10`, `WEB11` | même sens, plus courtes |
| `WEB12` | **retirée** | dans `WEB7` |
| `WEB13` | `WEB13` | même sens, plus courte |
| `WEB14` | `WEB14` | précisée : bouton gauche pour l'objet, bouton droit ou Maj + gauche pour la vue ; une grandeur qui se lit sur une figure s'y règle aussi (ocourses/conventions#57) |
| `WEB15` | `WEB15` | même sens, plus courte ; l'illustration sans réglage n'est pas une activité, et n'y est plus |
| `WEB16` | **retirée** | le moteur range la page « Activités » dans l'ordre du cours |
| `WEB17` | `WEB17` | précisée : un essai pose une question avant de donner la réponse |
| `WEB18` | `WEB18` | même sens, plus courte |
| `WEB19` | **retirée** | dans `WEB1` |
| `WEB20` | `WEB20` | même sens ; essayer aussi au doigt |
| `WEB21` | `WEB21` | précisée : un quiz peut porter sur tout un chapitre |
| `WEB22` à `WEB26` | `WEB22` à `WEB26` | même sens, plus courtes |

### `versions.md` créée

La version 2 n'avait aucune règle sur les versions d'un cours. `VC2`, `VC4` et `VC5` sont
nouvelles : ce que dit le numéro, le journal pour les étudiants, la rentrée. Elles viennent
du cours de démonstration, où elles étaient numérotées `VC1` à `VC5` ; `VC1` (une version
est un tag) et `VC3` (la version et l'année affichées partout) ne sont pas des règles à
suivre, puisque le moteur s'en charge, et leurs numéros ne sont pas réutilisés.

### `illustrations.md` créée

La version 2 disait la forme d'une figure (`P13`), pas quand ni pourquoi illustrer. `ILL1` à
`ILL4` sont nouvelles : ce qu'une figure montre, le moment où l'on cherche les figures d'un
chapitre, ce qu'elle ne prouve pas, ses sources. `P13` garde son sens et renvoie à cette page.

### `README.md` mis à jour

Il présente les conventions d'un cours en Quarto, renvoie un cours en LaTeX à la version 2,
et nomme les dépôts par leur nom actuel : `ocots/latex-template`, `ocourses/lint`,
`ocots/publish-tool`, avec `ocots/doc-engine` et `ocots/design-tokens` en plus. Il dit ce que
le moteur signale (`P2` et `P5`), et où en est chaque page. Aucune règle ne change.

### `communes.md` réécrite

Les règles communes sont réécrites pour les cours en Quarto. Elles gardent leur numéro, et
leur titre sauf `C3`. La page renvoie à `writing.md` et `writing-course.md`
(`ocots/agent-rules`) pour la façon d'écrire. Les moyens propres à LaTeX passent, avec leur
texte, dans [`latex.md`](latex.md#règles-communes).

| Version 2 | Version 3 | Ce qui change |
|---|---|---|
| `C1` | `C1` | même sens, plus courte |
| `C2` | `C2` | même sens, plus courte ; la mesure avec `grep` est dans `latex.md` |
| `C3` | `C3` | en Quarto : les macros du cours sont dans un seul fichier, et la page des notations est tirée de `notations.toml` ; celles du template sont dans `latex.md` |
| `C4` | `C4` | en Quarto : l'espace avant « : » et les guillemets « … » se tapent, à l'inverse de LaTeX |
| `C5` | `C5` | en Quarto : le moteur écrit le mot et le numéro ; un exercice s'étiquette `exo:`, et non `ex:` ; seule une équation attend d'être citée pour avoir une étiquette |
| `C6` | `C6` | précisée : une liste énumère, un raisonnement reste en phrases ; `enumitem`, `\qedhere` et les notes de bas de page sont dans `latex.md` |
| `C7` | `C7` | même sens, plus courte |

La table des préfixes que lit `ocots-lint` est désormais dans `latex.md`.

### `methode.md` réécrite

La page est réécrite pour les cours en Quarto, dans l'ordre où l'on s'en sert. Aucune règle
ne change : la méthode n'a pas d'identifiants.

- La vérification d'une salve se fait avec `./build`, en regardant la page et le PDF.
- Nouveau : relire un accord ancien sur la source du jour ; quand la traduction doit suivre.
- La relecture de jugement part d'une liste des sections et des boîtes. La section « Une
  relecture de jugement se prépare avec l'extraction » devient « Une relecture de jugement
  commence par une liste ».
- Le suivi tient dans un seul fichier, `00-suivi.md`, qui porte aussi ce qui est propre au
  cours (avant : `06-regles-style-relecture.md`). Une relecture ponctuelle est dans
  `.agents/runs/`.
- Les moyens propres à LaTeX (`latexmk`, `ocots-lint`, `bin/nettoyer`, l'extraction) passent
  dans [`latex.md`](latex.md#la-méthode-en-latex).

`comment-cest-fait.md` dit que les règles sont vérifiées par l'outil qui construit le cours,
et non plus par `ocots-lint`.

### `poly.md` réécrite

Les règles du polycopié sont réécrites pour les cours en Quarto, avec un avant et un après.
Leurs moyens en LaTeX passent dans [`latex.md`](latex.md#polycopié). Les mesures faites sur
les quatre polycopiés restent dans la v2.17.0.

| Version 2 | Version 3 | Ce qui change |
|---|---|---|
| `P1` | `P1` | même sens, plus courte ; la mesure avec `grep` est dans `latex.md` |
| `P2` | `P2` | précisée : des exemples présentés ensemble par une phrase peuvent se suivre ; le moteur avertit encore, et l'exemption s'écrit |
| `P3` | `P3` | même sens, plus courte |
| `P4` | `P4` | même sens, plus courte |
| `P5` | `P5` | précisée : on relit à partir de deux remarques d'affilée, et non plus au-delà de trois ; l'avertissement du moteur reste au-delà de trois. Le titre change |
| `P6` | `P6` | même sens, plus courte. Le titre change |
| `P7` | `P7` | même sens, plus courte ; le moteur n'a pas de bloc d'hypothèses numérotées : chaque énoncé cité de loin redit les siennes |
| `P8` | **retirée** | tient en une phrase dans `P7` ; reste dans `latex.md` |
| `P9` | `P9` | même sens, plus courte. Le titre change |
| `P10` | **retirée** | `C2` et `C3` la disent |
| `P11` | **retirée** | `C4` la dit ; les commandes et l'index en LaTeX sont dans `latex.md` |
| `P12` | **retirée** | en Quarto, `C5` : l'étiquette sert aussi au moteur, et seule une équation attend d'être citée ; reste dans `latex.md` |
| `P13` | `P13` | même sens, plus courte ; les flottants sont dans `latex.md` |
| `P14` | `P14` | en Quarto : ce que l'auteur fournit et ce que le moteur compose ; l'avant-propos n'est plus obligatoire, une notice est sur la page de titre |

### `slides.md` réécrite

Les règles des transparents sont réécrites pour les cours en Quarto, avec un avant et un après.
La version 2 décrivait deux façons de faire : la version 3 ne garde que les transparents qui
choisissent ce qu'ils montrent. L'autre façon et les moyens propres à LaTeX passent dans
[`latex.md`](latex.md#transparents). Les règles sont rangées autrement, sans changer de numéro.
Les mesures faites sur les cours restent dans la v2.17.0.

| Version 2 | Version 3 | Ce qui change |
|---|---|---|
| `SL1` | `SL1` | précisée : tout résultat montré vient du poly, mais un énoncé du poly peut manquer aux transparents ; un énoncé simplifié est permis s'il est vrai et dit d'où il vient |
| `SL2` | `SL2` | en Quarto, le moteur reporte le numéro du poly ; l'objectif de numérotation identique et les boîtes non numérotées sont dans `latex.md`. Le titre change |
| `SL3` | `SL3` | même sens, plus courte |
| `SL4` | `SL4` | même sens, plus courte ; `slide` et `frame` sont dans `latex.md` |
| `SL5` | `SL5` | ne garde que la variante : courte, en idée ou au poly ; la preuve complète fractionnée est dans `latex.md`. Le titre change |
| `SL6` | `SL6` | même sens, plus courte. Le titre change |
| `SL7` | `SL7` | en Quarto, le poly et les transparents ont la même figure ; la copie est dans `latex.md` |
| `SL8` | `SL8` | même sens ; en Quarto, le moteur compose la page de titre |
| `SL9` | `SL9` | même sens, plus courte |
| `SL10` | `SL10` | un ou deux temps par chapitre, et non plus un par section ; un calcul ou une preuve courte ; la réponse ne s'affiche pas avec la question. Le titre change |
| `SL11` | `SL11` | même idée, avec du gras au lieu de `\emphB`. Le titre change |
| `SL12` à `SL16` | `SL12` à `SL16` | même sens, plus courtes ; elles valent pour tous les transparents |

### Outils

- `ocots-lint` passe à
  [`v0.13.1`](https://github.com/ocourses/lint/releases/tag/v0.13.1) : Aucun
  changement pour les documents vérifiés : seul le relais de publication vers
  `ocourses/conventions` est réparé.
- `ocots-lint` passe à
  [`v0.13.0`](https://github.com/ocourses/lint/releases/tag/v0.13.0) : Le
  corrigé d'un cours au template v1.16.0 ou plus est de nouveau reconnu : une
  montée peut **faire apparaître** des trouvailles de `TD8`. Le dépôt a changé
  de nom : un cours qui appelle `verifier-pr.yml` doit écrire `uses:
  ocourses/lint/…`.

---

## v2.17.0 — 2026-12-24

### Modifié

- **`exam.md` couvre les deux façons d'écrire un sujet**, en LaTeX ou en Quarto avec `doc-engine` ; les identifiants et les titres des règles ne changent pas (ocourses/demo-course.dev#197).
- **EX1** : le corrigé peut renvoyer au cours. **EX2** et **EX3** citent les champs de la classe, venus avec le chantier 4, au lieu de les annoncer. **EX5** : les exercices d'un examen sont différents de ceux du polycopié. **EX6** : le sujet et le corrigé se publient séparément, rien par défaut.

---

## v2.16.0 — 2026-12-23

### Ajouté

- **[`comment-cest-fait.en.md`](comment-cest-fait.en.md)** : la page du lecteur en anglais, pour les cours qui ont un site anglais. Chaque version commence par un lien vers l'autre, et un test vérifie qu'elles ont les mêmes sections et citent les mêmes documents (ocourses/demo-course.dev#143). Aucune règle ne change.

### Modifié

- **WEB15** (`site.md`) distingue l'activité, où l'animation se lance par une case « animer », de l'illustration sans réglage, qui peut démarrer seule si elle a un bouton pause (ocourses/demo-course.dev#139).
- **SL2** (variante) et **SL14** (`slides.md`) : des transparents qui choisissent gardent le numéro du poly quand l'outil le calcule (ocourses/demo-course.dev#41).

---

## v2.15.0 — 2026-12-23

### Ajouté

- **WEB21 à WEB24** (`site.md`) : les activités d'un cours fait avec `doc-engine`. Quand en faire une, la phrase qui amène sa carte, ses deux ouvertures, le lien dans le PDF et les transparents (ocourses/demo-course.dev#140).
- **WEB25 et WEB26** : les jeux et les quiz, dans un site séparé comme dans un cours.

### Modifié

- **`site.md` devient un guide de toutes les pages interactives.** Il s'ouvre sur les deux façons d'en offrir, un site séparé ou des activités dans le cours. Chaque règle donne d'abord son principe, puis les moyens connus de le tenir, avec les deux cas distingués quand ils diffèrent. Les identifiants ne changent pas ; seul le titre de WEB1 change (« Un cadre commun, sans copie modifiée »).
- **Assouplies** : WEB2 (une page qui se lit de haut en bas peut défiler), WEB6 (une légende peut être un cran plus petite), WEB9 (une page suit la typographie de sa langue), WEB10 (la légende peut être écrite au-dessus de la figure), WEB11 (un verdict a son liseré), WEB13 (un jeu ou un quiz court repart du début), WEB20 (les tailles sont des repères).
- **Précisées** : WEB2 (sur un petit écran, une figure n'en prend pas toute la hauteur), WEB11 (la couleur ne porte jamais seule une information), WEB14 (un verdict qui change est annoncé ; curseur logarithmique), WEB17 (le texte d'un essai ne reste pas quand il n'est plus vrai), WEB20 (un tour de la page au clavier, les mauvais coups d'un jeu). Un site existant ne les tient peut-être pas toutes.

### Corrigé

- La page du lecteur (`comment-cest-fait.md`) disait que toute modification est relue et validée par l'auteur, et que les *pull requests* du cours sont visibles. Elle dit maintenant que l'auteur décide de ce qui est intégré sans relire chaque modification dans le détail, et que le dépôt de travail n'est pas public. Aucune règle ne change.

---

## v2.14.0 — 2026-12-22

### Ajouté

- **C7** (`communes.md`) : un cours ouvert, reproductible et versionné. La règle renvoie aux règles communes aux cours et à la recherche (`open-documents.md` de `ocots/agent-rules`) et dit ce qu'elles donnent dans un cours. La page du lecteur (`comment-cest-fait.md`) dit ce qui est vérifié, ce qui ne l'est pas, et invite à contribuer ; la section « Signaler une erreur » y est intégrée.

---

## v2.13.0 — 2026-12-21

### Modifié

- **Publication d'une version** : fusionner la PR de version suffit ; le workflow `release.yml` appelle l'action commune `ocots/agent-rules/actions/release@v0.2.0`, qui pose le tag sur le commit de merge et crée la release. Plus de tag poussé à la main. La copie de `notes-de-version` est retirée : elle avait divergé des autres (elle prenait la section `v1.2.1-rc.1` pour `v1.2.1`).

- **Socle des sites** : `ocots-site` s'appelle désormais `ocourses/site-kit` ; `site.md` et le README suivent (ocots/agent-rules#2).

- **Relais** : `bin/ocots-lint` va chercher l'outil à sa nouvelle adresse, `git+https://github.com/ocourses/lint` (l'ancienne redirige) ; le README suit (ocots/agent-rules#2).

- **Nom** : le dépôt s'appelle désormais `ocourses/conventions` (c'était `ocourses/ocots-conventions` ; l'ancienne adresse redirige). Le README donne la nouvelle adresse, en HTTPS, et la trace d'une passe s'écrit `Conventions : ocourses/conventions vX.Y.Z`. Les règles et leurs identifiants ne changent pas (ocots/agent-rules#2).

### Ajouté

- **Transparents qui choisissent** (`slides.md`), venus du guide des transparents de `controle-optimal`, proposés à la relecture. Un tableau en tête oppose les deux façons de faire (reprendre le poly, choisir). Variantes de `SL2` (boîtes non numérotées, titrées), `SL5` (preuve courte, idée ou renvoi) et `SL10` (au plus deux temps de manipulation par chapitre). Nouvelles règles `SL12` (un discours, pas un déroulé), `SL13` (un titre qui dit ce qu'il faut retenir), `SL14` (ouverture et « À savoir faire »), `SL15` (questions éclair), `SL16` (le bonus est signalé). Aucun identifiant existant ne change.
- **Licence** : MIT ([`LICENSE`](LICENSE)).

- **Tests de `bin/liens`** (`tests/`), lancés par le workflow Liens.

- **[`comment-cest-fait.md`](comment-cest-fait.md)** : la page qui explique au *lecteur* d'un cours comment il est fait — conventions et template, méthode de relecture, rédaction assistée d'un agent sous validation humaine — avec renvois vers les fichiers de ce dépôt. Un cours la cite au tag qu'il épingle (ocourses/demo-course.dev#68).

### Corrigé

- **`bin/liens`** calcule les ancres comme GitHub dans deux cas qu'il manquait : un titre répété reçoit `-1`, `-2`… (un lien vers le second « Le corpus » passait pour mort), et les lignes d'un bloc de code ne sont ni des titres (un `# commentaire` bash créait une ancre que GitHub n'a pas) ni des liens à vérifier.

---

## v2.12.0 — 2026-11-29

Version mineure : `WEB14` précisée (bouton « ↺ ») ; aucun identifiant n'est renommé ni
retiré. L'outil de vérification monte à
[`v0.12.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.12.0) : `C5` lit
`\externaldocument` (un document compagnon comme les Compléments n'a plus ses labels
signalés « jamais cités »). Un cours qui monte de v2.11.0 à v2.12.0 peut voir **apparaître**
des trouvailles `TD8`, `TD3`, `EX3` et `SL8`.

- `ocots-lint` passe à
  [`v0.12.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.12.0) :
  C5 lit `\externaldocument` (labels d'un document compagnon, comme les
  Compléments cités depuis le poly) ; quatre vérificateurs s'ajoutent (`TD8`,
  `TD3`, `EX3`, `SL8`) ; `extraire --exercices`, `couverture --support exam`
  et le support d'un fichier complètent l'outillage. Une montée depuis v0.11.0
  peut **faire apparaître** des trouvailles de `TD8`, `TD3`, `EX3` et `SL8`
  (voir leurs entrées).
- **`WEB14`** précisée : une remise aux valeurs de départ s'écrit « ↺ » (nom
  accessible et infobulle, confirmation si la mémoire du navigateur est
  effacée) ; relancer une simulation garde un libellé texte. Aucun
  identifiant n'est renommé ni retiré. Voir
  [#55](https://github.com/ocourses/ocots-conventions/issues/55).

---

## v2.11.0 — 2026-10-27

Version mineure : une règle précisée (`C4`, niveau du renvoi) et une autre complétée
(`WEB5`, sa fonction LaTeX) ; aucun identifiant n'est renommé ni retiré. L'outil de
vérification monte à
[`v0.11.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.11.0), et
`site.md` cite le socle [`v0.3.0`](https://github.com/ocourses/ocots-site/releases/tag/v0.3.0).
Un cours qui monte de v2.10.0 à v2.11.0 peut voir **apparaître** des trouvailles `C4` :
tout `Section~\ref{ssec:…}`.

- `ocots-lint` passe à
  [`v0.11.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.11.0) :
  C4 vérifie le niveau des renvois (règle de C4 des conventions,
  ocots-conventions#50), et les releases ouvrent la PR de montée dans
  `ocots-conventions`. Une montée depuis v0.10.0 peut **faire apparaître** des
  trouvailles C4 : un `Section~\ref{ssec:…}` (avant correction :
  mesure-integration : 7, calcul-differentiel-edo : 4, automatique : 0). Elle
  fait disparaître le faux positif « en bas de casse » sur
  `Sous-section~\ref{…}`.
- **WEB5 : la notation scientifique à largeur fixe a sa fonction LaTeX**,
  `latexScientifiqueFixe` (socle v0.3.0). Le test de largeur du socle couvre les
  six fonctions « fixes » du tableau, et c'est lui que cite « Vérifié par »
  (#51, ocots-site#35, ocots-site#38).
- **C4 : le mot du renvoi nomme le niveau de la cible.** `Sous-section~\ref{ssec:…}`
  pour une `\subsection`, `Section~\ref{sec:…}` pour une `\section` ; le préfixe du
  label (C5) décide du mot. `Section~\ref{ssec:…}` n'est plus admis. Nouvelle ligne
  « Niveau du renvoi » du tableau de C4, avec sa commande de vérification. **Migration** :
  les cours qui écrivent `Section~\ref{ssec:…}` les corrigent (mesure-integration : 7,
  calcul-differentiel-edo : 4) ; `ocots-lint` v0.11.0 vérifie l'accord à partir du préfixe (#46).

---

## v2.10.0 — 2026-10-27

Version mineure : un nouveau fichier de règles (`site.md`, `WEB1`–`WEB20`) et
une règle ajoutée (`SL11`) ; aucun identifiant existant n'est renommé ni
retiré. L'outil de vérification monte à
[`v0.10.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.10.0).

- `ocots-lint` passe à `v0.10.0` : P2 n'est plus signalée entre deux boîtes
  sous une diapositive titrée d'un transparent (SL4), une mesure P7 repère le
  `\chapter*` ajouté à la table sans `\adjustmtc`, et `ocots-lint couverture`
  liste les règles `WEB*` « hors ocots-lint » (elles sont vérifiées par le
  socle `ocots-site`).
- **Nouveau fichier `site.md`**, espace `WEB1`–`WEB20` : les conventions des
  sites web des cours, construits sur `ocots-site` (v0.1.0 et au-delà). Tirées
  des trois `site/CONVENTIONS.md`, qui ne gardent que leurs arbitrages
  (page de référence, rôles des couleurs, notations, briques propres). Chaque
  règle dit ce qui la vérifie : test du socle, test du cours ou relecture (#40).
- `site.md` : `WEB5` précise que la largeur d'un nombre ne change pas pendant un
  geste, avec la forme à employer selon la grandeur (virgule fixe, notation
  scientifique à largeur fixe pour ce qui traverse plusieurs ordres de grandeur,
  forme courte si la valeur ne bouge pas) ; `WEB14` ajoute le retour d'un geste
  dont l'effet ne se voit pas sur la figure, dit par une phrase sous le canevas
  (#40, ocots-site#32).
- `slides.md` ajoute `SL11` : `\emphB` est réservé aux hypothèses à ne pas
  oublier ; les conclusions et termes déjà définis utilisent respectivement
  `\emph`/le texte normal et `\keyword` (#38).
- C4 admet explicitement les renvois insécables `Sous-section~\ref{…}`,
  comme `Section~\ref{…}` ; le mot composé reste capitalisé et avec son trait
  d'union (#35). La commande de vérification des renvois ne trouvait rien : elle
  cherchait deux antislashs ; elle trouve désormais aussi les renvois en bas de
  casse écrits avec `~`, sans signaler `Sous-section~\ref`.
- `slides.md#SL4` précise que deux boîtes sous un même `slide{titre}` ou
  `frame{titre}` ne déclenchent pas P2 ; une diapositive sans titre reste
  concernée (#34, ocots-lint#74).
- README mis en cohérence avec l'état réel du dépôt : `template.md` est
  présenté comme l'historique de sept chantiers désormais appliqués, le
  tableau d'orientation inclut `ocots-lint`, `ocots-publication` et
  `ocots-site`, et le polycopié est correctement décrit comme contenant
  quatorze règles. `template.md` n'est pas déplacé afin de préserver ses
  nombreux liens entrants (#41).

---

## v2.9.0 — 2026-10-07

Version mineure : l'outil de vérification monte, aucun identifiant de règle ne
change.

- `ocots-lint` passe à
  [`v0.9.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.9.0) :
  `.agents-ignore` vaut désormais pour toutes les commandes (`verifier`,
  `nettoyer`, `extraire`, vérification des PR), pas seulement pour
  `synchroniser`. Un document rangé (`attic/`, `archived/`) ne produit plus
  de trouvailles ; un fichier nommé explicitement reste vérifié. Mesuré sur
  les quatre cours : aucune trouvaille nouvelle, 180 de moins dans
  `calcul-differentiel-edo`, toutes sous `attic/`.
- Les notes de v2.8.0 sont complétées : le changement de sens de `TD7`,
  `TD8` et `EX6` y avait été publié, mais ses notes étaient restées dans
  « Non publié ».

---

## v2.8.0 — 2026-10-05

Version mineure : P7 est précisée, aucun identifiant de règle n'est
renuméroté.

- `poly.md` précise que `\adjustmtc` doit suivre `\addcontentsline` lorsqu'un
  chapitre étoilé est ajouté à la table des matières, afin de maintenir
  l'alignement des mini-tables. Une vérification correspondante est demandée
  dans [ocots-lint](https://github.com/ocourses/ocots-lint/issues).

**Changement de sens publié dans cette version, mais oublié de ses notes**
(rétabli en v2.9.0) : la mécanique des corrigés de TD et d'examen change. Les
identifiants restent en place, mais `TD7`, `TD8` et `EX6` changent de sens.

| Jusqu'à v2.7.0 | Depuis |
|---|---|
| `TD7` — un fichier dont le préambule bascule, corrigé global après `\solution` | une source `contenu.tex`, un wrapper sujet et un wrapper corrigé, environnements `correction` |
| `TD8` — ne pas rouvrir `question` dans un `\solution`, reprendre les numéros à la main | placer chaque `correction` immédiatement après la question concernée |
| `EX6` — `\solution` dans l'`exercise` | même structure et même placement de `correction` qu'en TD |

- `td.md` : les corpus de TD1, TD5, TD6 et TD7 suivent les chemins et les
  usages actuels de `automatique` et `mesure-integration`; la section « Le
  corpus » dupliquée dans TD5 est supprimée.
- `exam.md` : le corpus EX6 décrit les corrigés désormais présents dans les 14
  sujets de `mesure-integration`.
- Aucun relais ni règle d'`ocots-lint` ne change : aucune règle `TD*` ou `EX*`
  correspondante n'est implémentée.

---

## v2.7.0 — 2026-10-01

Version mineure : la relecture de jugement s'outille, aucune règle
renumérotée.

- `ocots-lint` passe à
  [`v0.8.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.8.0) :
  **`extraire`** liste les boîtes du polycopié et la carte des sections, sans
  verdict, pour juger P1, P3, P4 et P7. `verifier` est inchangé : aucune
  trouvaille ne bouge, la montée ne crée ni ne ferme d'issue. Le template
  reste en v1.5.1.
- `methode.md` : « Une relecture de jugement se prépare avec l'extraction »
  — `ocots-lint extraire` (ocots-lint v0.8.0) liste les boîtes et la carte
  des sections pour juger P1, P3, P4 et P7 ; P1 et P4 ne portent que sur les
  résultats. `poly.md` : P1, P3, P4 et P7 y renvoient. Aucune règle
  renumérotée.

---

## v2.6.0 — 2026-10-01

Version mineure : C5 est outillée, aucune règle renumérotée.

- `ocots-lint` passe à
  [`v0.7.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.7.0) :
  **C5** signale, sur tout le cours, un label jamais cité, un préfixe qui ne
  nomme pas l'objet (table ci-dessous, lue par l'outil) et une hypothèse
  citée par `\ref`. `P12` et `C5` donnent la commande (`verifier C5`, depuis
  la racine du cours). **Monter aussi le template en
  [`v1.5.1`](https://github.com/ocourses/ocots-latex-template/releases/tag/v1.5.1)**,
  dont le vocabulaire donne le préfixe que pose l'ancienne syntaxe et qui
  ne pose plus d'étiquette pour une clé vide. Nouvelles issues attendues à
  la vérification hebdomadaire suivant la montée : mesure 20, démo 2,
  automatique 6, calcul-diff 1 (une par fichier).
- La CI des cours (ocourses/agents#41) fait échouer une PR dont un document
  a une référence non résolue ou un label multiplement défini (C5).
- `C5` : la table des préfixes donne le nom LaTeX de chaque objet
  (`theorem`, `\section`, `align`…), pour que `ocots-lint` la lise au lieu
  de la recopier. **Ajout** : conjecture → `conj:`, le préfixe que le
  template pose déjà pour l'ancienne syntaxe (`\begin{conjecture}{…}{clé}`).
  Aucune règle renumérotée.

---

## v2.5.0 — 2026-09-30

Version mineure : les outils changent, pas les identifiants de règle.

- `ocots-lint` passe à
  [`v0.6.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.6.0) :
  les noms d'environnements ne sont plus codés dans l'outil, il les lit dans
  `template/vocabulaire.json` du cours, par familles. **Monter aussi le
  template en [`v1.2.0`](https://github.com/ocourses/ocots-latex-template/releases/tag/v1.2.0)**,
  qui publie ce fichier ; avec un template plus ancien, l'outil lit sa copie
  embarquée et le signale sur la sortie d'erreur. Nouvelles boîtes vues :
  `conjecture`, `citedtheorem`, `hypothesis`, `openquestion`, `difficulty`.
  C6 voit aussi les alias (`myexample`…) ; P3 reconnaît un transparent à sa
  classe `beamer`. Dans un cours, la PR de montée montre ce qui change
  (`ocots-lint comparer`).

## v2.4.0 — 2026-09-29

Version mineure : la méthode et les outils changent, pas les identifiants de
règle.

- `ocots-lint` passe à
  [`v0.5.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.5.0) :
  C4, P2 et P3 lus sur un arbre syntaxique, seulement dans la prose. P2
  voit deux boîtes séparées seulement par un espacement ou une figure ; P3
  ne signale plus une phrase finie par une formule ponctuée ; C4 ignore
  `\url`, `\verb`, `\ensuremath` et les verbatims. Les trouvailles
  existantes gardent leur empreinte et leur message. Dans un cours, la PR
  de montée montre ce qui change (`ocots-lint comparer`).
- **`methode.md` : « La vérification suit chaque salve »**, procédure
  unique pour tous les cours : compiler, puis
  `ocots-lint verifier --nouvelles origin/main <périmètre>` — seulement les
  trouvailles que la salve a introduites —, relire le diff. L'`AGENTS.md`
  d'un cours y renvoie au lieu de recopier sa propre procédure.
- README : la section « Vérifier » ne recopie plus les commandes, options,
  règles outillées et limites d'`ocots-lint` (elles avaient divergé : la
  limite de P2 qu'elle décrivait est levée par `v0.5.0`). Elle renvoie à son
  README, à `ocots-lint couverture` et à `methode.md`.

---

## v2.3.1 — 2026-09-28

Version corrective : les règles ne changent pas.

- `ocots-lint` passe à
  [`v0.4.1`](https://github.com/ocourses/ocots-lint/releases/tag/v0.4.1) :
  `synchroniser` ne recrée plus une issue fermée tant qu'une PR ouverte la
  cite (PR de correction ou d'exemptions d'un agent, en attente de
  relecture).

---

## v2.3.0 — 2026-09-28

Version mineure : les outils changent, pas les identifiants de règle.

- `ocots-lint` passe à
  [`v0.4.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.4.0) :
  `synchroniser` ouvre une issue `[nettoyer] <fichier>` (label
  `conventions-mecanique`) pour ce que `nettoyer` sait corriger ; la file
  des agents la traite sans modèle (`ocourses/agents#31`). Un cours qui
  monte à cette version doit avoir le workflow `agent-nettoyer.yml`.

---

## v2.2.0 — 2026-09-28

Version mineure : les outils changent, pas les identifiants de règle.

### Outils

- **Nouveau relais générique `bin/ocots-lint`**, seul endroit où la version
  d'`ocots-lint` est épinglée : `./conventions/bin/ocots-lint <commande>`
  donne accès à `synchroniser`, `exempter`, `comparer`… `bin/verifier` et
  `bin/nettoyer` passent par lui.
- `ocots-lint` passe de `v0.2.0` à
  [`v0.3.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.3.0) :
  empreintes, contrat JSON, exemptions posées par `exempter`, issues par
  `synchroniser`, `--nouvelles`, `comparer`. Sortie texte de `verifier`
  inchangée.

---

## v2.1.0 — 2026-09-28

Version mineure : les outils changent, pas les identifiants de règle.

### Outils

- **`bin/verifier` et `bin/nettoyer` deviennent des relais** vers
  [`ocots-lint`](https://github.com/ocourses/ocots-lint) `v0.2.0`, lancé par
  `uvx`. Sorties identiques à l'ancien script sur un cours réel ; prérequis :
  `uv` (sortie `2` sans lui). `OCOTS_LINT` remplace la commande (clone
  local). Le code Python d'origine vit désormais dans `ocots-lint`.
- CI : les relais sont testés à chaque PR.

---

## v2.0.0 — 2026-09-28

Version majeure : les identifiants `SL2` à `SL7` ont changé de sens (voir
[Versions](README.md#versions)).

### Rupture : renumérotation des transparents

Un `SL2` a été intercalé le soir même du tag `v1.0.0` (`d690b45`), sans être
consigné ici. Une trace qui cite `SL2` à `SL7` sous `v1.0.0` se lit avec
cette table :

| `v1.0.0` | Depuis |
|---|---|
| `SL1` — le polycopié est la référence | `SL1` (inchangé) |
| — | **`SL2`** — viser une numérotation identique au polycopié (nouvelle) |
| `SL2` — une idée par diapositive | `SL3` |
| `SL3` — le transparent n'est pas le polycopié | `SL4` |
| `SL4` — pas de preuve longue en transparent | `SL5` — preuves en transparent : un choix de cours, une seule bonne façon |
| `SL5` — `\pause` : progression, pas décoration | `SL6` |
| `SL6` — figures lisibles en projection | `SL7` |
| `SL7` — le thème est un réglage global | `SL8` |

Même identifiant, titre et portée revus (pas de renumérotation) :

| Identifiant | `v1.0.0` | Depuis |
|---|---|---|
| `P4` | une phrase de reprise *après* la boîte | un résultat qui n'est pas exploité n'a pas été posé |
| `P5` | `remark` : ne pas en empiler | ce qu'est une `remark` |
| `P7` | décor de section | ouverture de chapitre et de section |
| `TD5` | nommer le résultat du cours mobilisé | citer le résultat du cours mobilisé, pas le redémontrer |

Dans `template.md`, les principes de nommage passent de `P1`–`P6` à `N1`–`N6`,
pour ne plus entrer en collision avec les identifiants du polycopié.

### Outils

- **`bin/verifier`** (nouveau) : règles mécaniques `P2`, `P3`, `P5`, `C4`,
  `C6`, sortie `1` en cas d'infraction. Les commentaires LaTeX sont masqués
  avant `P2`, `P5` et `C4` ; `P3` ne s'applique pas aux fichiers `slides/`.
  Il est porté à l'identique dans
  [`ocots-lint`](https://github.com/ocourses/ocots-lint) `v0.1.0`, qui en
  reprend le développement.
- **`bin/nettoyer`** (nouveau) : corrections mécaniques dont l'équivalence est
  vérifiée (`~:`, guillemets), aperçu par défaut, refus si le document n'a pas
  les prérequis.
- **`bin/liens`** (nouveau) : contrôle les renvois internes entre fichiers
  Markdown.

### `verifier` : `C6` et `--mesure`

- **Nouvelle règle `C6`** (bloquante) :
  - une `proof` ou un `example` qui se termine par une liste ou une équation hors texte sans `\qedhere` ;
  - un `\vspace` ou un `\medskip` collé à un `\footnotetext`, qui compense un écart que le template ne produit plus (ocots-latex-template#51).
- **Nouvelle option `--mesure`** : elle compte, sans jamais échouer, des motifs sûrs mais encore trop répandus pour bloquer :
  - C3 : ancienne syntaxe `{titre}{label}`, `\emph{\textbf{…}}`, `{{…}}` ;
  - C4 : étapes numérotées à la main ;
  - C1 : « t.q. » ;
  - C6 : espaces verticaux manuels.

### `poly.md`

- `P1` : un critère unique — un résultat cité de loin réénonce ses hypothèses.
- `P3` : table de cinq questions auxquelles l'amorce peut répondre ; ce qui est
  fautif est la phrase qui s'arrête à l'annonce.
- `P4` : réécrite autour de l'exploitation d'un résultat (exemple,
  discussion des hypothèses, contre-exemple), après l'unité énoncé + preuve.
- `P5` : réécrite autour de ce qu'est une remarque (mise en avant,
  optionnelle) ; quatre remarques d'affilée sont un signal.
- `P2` : exceptions pour une série d'exercices et pour l'entrée en remarque.
- `P7` : ossature de chapitre, outils d'ouverture de section, préfixe `hyp:`.
- `P8`, `P9`, `P11` à `P14` : rattachements, signaux mesurables et cas
  concrets mesurés sur les cours ; `P12` tranche pour le critère strict.
- `P13` : table des environnements où un flottant casse la compilation.
- `P7` : l'introduction de chapitre s'écrit dans `chapterintro` (la note « en attendant la révision du template » est retirée, le chantier 3 étant appliqué). Le saut de page après l'introduction n'est plus systématique : il ne se met que si la première section commencerait sinon sur la page de titre du chapitre.

### `slides.md`

- `SL1` : table de ce que les transparents peuvent retirer (preuves,
  corrigés) sans décaler la numérotation.
- `SL4`, `SL5` : grep corrigé, `SL5` reformulée sur le choix de cours ;
  `SL6` à `SL8` confirmées.
- `SL3` : l'unité est l'idée, pas la boîte. Deux objets courts qui forment une même idée (une définition et celle qui s'en sert, deux exemples du même phénomène) vont sur la même diapositive, séparés par un `\pause`, s'ils tiennent sans compression (#14).
- `SL6` : le second objet d'une paire de `SL3` devient l'emploi type de `\pause` ; vérifier la numérotation des boîtes sur chaque étape.
- **Nouvelle règle `SL9`** : aérer les mathématiques quand la diapositive a de la place (formules en display, étapes sur des lignes distinctes), sans rallonger le texte. Aucun renumérotage.
- **Nouvelle règle `SL10`** : au moins un temps de manipulation par section (« Exercice : le démontrer. » ou « Qu'allons-nous montrer ? »), une seule idée, réponse après un temps de réflexion ; `SL6` le cite comme second emploi type de `\pause`.

### `communes.md`

- `C2` : `\diff` devient `\dif`, nom actuel du template.
- `C3` : renvoie vers `notations.md` du template plutôt que lister les noms.
- `C5` : une règle unique — la clé qu'on écrit est la clé qu'on référence ;
  table des préfixes.
- `C6` : table de choix des listes, espacement réservé au support.
- `C6` : deux nouvelles sous-sections, sur `\qedhere` en fin de liste ou d'équation et sur la note de bas de page dans un énoncé.

### `td.md`, `exam.md`

- `TD1` à `TD9` : relues, cas concrets mesurés ; `TD4` revue sur l'équilibre
  entre thèmes ; `TD5` sépare le `\ref` (base) du nom (bonus).
- `EX1` à `EX7` : mesurées sur quatorze sujets.

### `template.md`

- Chantiers 4, 5 et 7 proposés ; compteur partagé décidé pour le chantier 1 ;
  un état par chantier.

---

## v1.0.0

Première version. Rassemble des règles jusque-là dupliquées à la main dans
chaque cours et les étend aux quatre supports.

### Correspondance avec la numérotation antérieure

Les journaux de relecture de `calcul-differentiel-edo-enseignants`
(`reports/poly-update-2026/`) et `automatique-enseignants`
(`reports/poly-relecture-2026/`) citent les règles du polycopié par un **nombre
nu** : « règle 5 », « règles 3, 4, 13 ».

**La correspondance est l'identité : la règle *n* est devenue P*n*.** Le
renommage n'a rien réordonné.

| Antérieur | Ici |
|---|---|
| règle 1 … règle 13 | `P1` … `P13` |

Deux règles renvoient désormais au socle plutôt que de répéter son contenu :

| Antérieur | Ici |
|---|---|
| règle 10 (cohérence terminologique) | `P10` → `C2` et `C3` |
| règle 11 (typographie) | `P11` → `C4` |
| règle 12 (labels) | `P12` → `C5` |

### Ajouté

- `communes.md` — socle transverse `C1`–`C6`.
- `P14` — structure du polycopié : avant-propos, page de notations, index,
  bibliographie.
- `td.md` (`TD1`–`TD9`), `slides.md` (`SL1`–`SL7`), `exam.md` (`EX1`–`EX7`).
- `methode.md` — conduite d'une passe.
- `template.md` — les révisions demandées au template LaTeX (proposition).

### Corrigé par rapport aux documents d'origine

- « une vraie aparté » → « un vrai aparté » (*aparté* est masculin).
- `C2` ne dit plus « aligner les exceptions sur la majorité » : le `grep` mesure,
  l'auteur tranche, et une notation minoritaire peut être la juste.
- `C3` : `\Im` n'existe pas dans le template (c'est le `\Im` de LaTeX, partie
  imaginaire) ; la macro est `\im`. `\ker` → `\Ker`.
- `C4` : `` ``…'' `` produit des guillemets **anglais**, pas français. La règle
  disait le contraire.
- `C4` : la règle du `~:` est inversée — babel-french gère seul l'espace avant
  les deux-points, le `~` est sans effet.
