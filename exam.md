<!-- LTeX: language=fr-FR -->

# Règles de rédaction — sujets d'examen

Prérequis : [`communes.md`](communes.md) et
[`td.md`](td.md) ; en LaTeX, aussi [`latex.md`](latex.md) (un sujet d'examen partage
l'essentiel de la mécanique d'un TD : `exercise`, `question`, `subquestion`, `correction`).

### Deux façons d'écrire un sujet

| | **En LaTeX** | **Avec le cours, en Quarto** |
|---|---|---|
| Exemple | `mesure-integration` | `demo-course` |
| Pour | un cours écrit en LaTeX | un cours fait avec [`doc-engine`](https://github.com/ocots/doc-engine) |
| Source | `contenu.tex`, avec `sujet.tex` et `correction.tex` | un fichier, `content/exams/AAAA-AAAA/sessionN.qmd`, déclaré par `[[exam]]` dans `content/structure.toml` |
| On obtient | un sujet et un corrigé en PDF | les mêmes PDF, et une page du site |
| Publier | une entrée dans `publication.toml` | `status` et `solutions` dans `content/structure.toml` |

Les PDF des deux ont la même classe, `ocots-exam`. Les règles sont les mêmes ;
quand l'une se tient autrement, elle le dit sous **LaTeX** et **Quarto**. Les
moyens cités pour Quarto sont ceux de `doc-engine` v0.7.0.

> **État.** `EX1`–`EX7` sont éprouvées sur le corpus (14 sujets de
> `mesure-integration`, 2019–2025). `EX5` reste sans prise mécanique — un
> jugement de relecture, comme TD2/TD4 avant révision. Les passages **Quarto**
> viennent d'un seul examen, celui de `demo-course`, et restent à relire avec
> l'auteur.

Identifiants : `EX1`, `EX2`, … (voir [`README.md`](README.md#citer-une-règle--épingler-la-version)).

---

## EX1 — L'énoncé est autonome

Un sujet se lit et se traite **sans le polycopié sous les yeux**, sauf si les
documents sont explicitement autorisés (et alors le sujet le dit).

Conséquence pratique : un résultat du cours mobilisé par le sujet est soit
**rappelé dans l'énoncé**, soit **nommé sans ambiguïté** (« le théorème de
convergence dominée »). **Pas de `\ref{…}` vers le polycopié** dans un sujet :
c'est un autre document, le renvoi ne résout donc pas — et
[C5](communes.md#c5--labels-et-renvois) exige zéro référence non résolue.

En **Quarto**, le renvoi se résoudrait : c'est donc le moteur qui le refuse, dans
le sujet. Le corrigé, lui, peut renvoyer au cours : il se lit après l'épreuve.

C'est la différence avec un TD, qui lui **cite** le cours
([TD5](td.md#td5--citer-le-résultat-du-cours-ne-pas-le-redémontrer)) : en TD le polycopié est
à portée de main, à l'examen non.

### Le corpus

Clean sur les 14 sujets : chaque `\ref{…}` pointe vers une partie ou un
exercice **du sujet lui-même** (`partie:martial`, `exo:olivier1`…), jamais
vers le poly.

## EX2 — Conditions annoncées en tête

L'identité du document (titre, année, session, promotion) est dans l'en-tête.
Les consignes viennent ensuite, dans un ordre fixe :

- **durée** ;
- **documents et calculatrice** autorisés ou non ;
- une remarque libre : barème indicatif ou ferme, indépendance des parties s'il y
  en a (règle [EX4](#ex4--parties-indépendantes-et-le-dire)).

**LaTeX** : `\duree`, `\documents`, `\calculatrice` et `\examnote`, dans le
préambule. Un champ oublié n'est pas signalé : il manque dans le sujet, à voir en
relecture.

**Quarto** : `::: {.instructions duration="1 h 30" documents="aucun" calculator="interdite"}`,
dont le texte est la remarque libre. Les trois champs sont obligatoires : sans l'un
d'eux, le document n'est pas construit.

### Le corpus

Sur les 14 sujets de `mesure-integration` (2019–2025), la **durée manque dans
5** — les plus anciens (2019-2020 ×2, 2020-2021 ×3). Devenue systématique
depuis 2021, mais rien ne la rend obligatoire : un sujet qui l'omet compile
sans se plaindre. Documents et calculatrice, eux, sont présents dans les
**14** sujets.

Ces sujets écrivent leurs consignes à la main, dans un `itemize`. Les champs de la
classe sont venus depuis
([chantier 4](template.md#chantier-4--champs-dexamen-et-barème-calculé)) ; un sujet
ancien compile toujours.

## EX3 — Barème par les clés, pas à la main

Les points se donnent en clé de l'exercice, et s'affichent après son numéro. Ne pas
les écrire dans le texte de l'énoncé : ils se désynchronisent à la première
retouche.

Le total doit tomber juste — **sur quoi que ce soit**, 20 n'a rien d'obligatoire.
Il se calcule, il ne se recopie pas ; la relecture vérifie qu'il est celui qu'on
voulait.

**LaTeX** : `\begin{exercise}[points=4]`.

**Quarto** : `::: {#exo:… points="4"}`, un nombre entier. Tous les exercices du sujet
ont des points, ou aucun.

### Le corpus

`points=` : **24 emplois** au total sur les 14 sujets, mais adopté puis
abandonné d'une session à l'autre, par le même auteur — 100 % en 2020-2021,
0 % en 2021-2022, 100 % puis 0 % en 2022-2023 et 2023-2024. Quand `points=`
est absent, le barème reste écrit **en prose libre** dans `instructions`
(« barème prévisionnel : 8 points ») — sans lien avec les exercices, et sans
rien qui empêche les deux de diverger.

## EX4 — Parties indépendantes, et le dire

Une question ratée ne doit pas bloquer tout le sujet. Structurer en parties
(`docpart` en LaTeX, un titre de section en Quarto) et **annoncer explicitement**
l'indépendance quand elle existe (« Les trois parties sont indépendantes. »).

À l'intérieur d'une partie, une question qui dépend d'un résultat non obtenu se
formule pour rester traitable (« On admet désormais que… »).

### Le corpus

`docpart` : 13/14 sujets structurés, seul `exam2019_session2.tex` (le plus
ancien) reste plat. Indépendance annoncée dans 10/14 ; les 4 absences
(`exam2019.tex`, `exam2019_session2.tex`, `exam2021_1bis.tex`,
`exam2021_2.tex`) suivent le même schéma de maturation que la durée
([EX2](#ex2--conditions-annoncées-en-tête)) — concentrées dans les débuts.

## EX5 — Calibrage

Le sujet est calibré pour la durée annoncée. Les repères pratiques du cours
(nombre de questions, longueur des calculs, proportion cours / application) se
consignent dans le dépôt de cours — ils dépendent de la promotion.

**Les exercices d'un examen sont les siens**, différents de ceux du polycopié. En
Quarto, ils s'écrivent donc dans le fichier de l'examen, alors qu'un exercice de TD
vient du poly : placés dans un chapitre, ils seraient visibles avant l'épreuve.

Un exercice repris d'un TD ou d'une annale se **signale en relecture** : c'est
une décision pédagogique, pas un détail.

> **Sans prise mécanique.** Ni label partagé ni contenu dupliqué détecté entre
> `exams/` et `td/` sur `mesure-integration` — mais une reprise ne se voit pas
> forcément à un label commun. Reste un jugement de relecture, comme
> [TD2](latex.md#td2--un-énoncé-se-colle-tel-quel-du-td-au-polycopié).

## EX6 — Corrigé et barème détaillé

Le corrigé est rédigé comme en TD
([TD10](td.md#td10--un-corrigé-est-rédigé-comme-on-attend-que-létudiant-rédige)). Une seule
source donne le sujet et le corrigé, et chaque correction suit la question qu'elle
corrige (en LaTeX, [TD7](latex.md#td7--une-source-deux-versions) et
[TD8](latex.md#td8--un-corrigé-au-fil-des-questions)).

**LaTeX** : le contenu commun vit dans `contenu.tex` ; le sujet compile avec
`solutions=none` et la version corrigée avec `solutions=inline`. Chaque
environnement `correction` est dans l'`exercise`, après sa question.

**Quarto** : `:::: {.answer points="1.5"}` après chaque question. Le moteur vérifie
que les réponses totalisent les points de l'exercice.

Spécifique à l'examen : le corrigé porte la **répartition des points à
l'intérieur de l'exercice**, au niveau des questions — c'est ce qui rend la
correction reproductible entre correcteurs.

**Le sujet et le corrigé se publient séparément, et rien n'est publié par défaut.**
En Quarto, `status = "published"` publie le sujet après l'épreuve, et
`solutions = "published"` y ajoute le corrigé. La publication s'arrête si elle
trouve la trace d'un examen non publié : un fichier, un lien, un résultat de
recherche.

### Le corpus

Les 14 sujets de `mesure-integration` suivent cette structure. Leurs 59
exercices contiennent 153 environnements `correction` et aucun `\solution` : le
sujet les masque, tandis que la version corrigée les compose au fil des
questions.

## EX7 — Notations identiques au cours

Règle [C2](communes.md#c2--cohérence-terminologique-et-notationnelle), appliquée
avec sévérité : un symbole qui change de sens entre le cours et l'examen est une
faute de sujet, pas une variante.

### Le corpus

Le même macro-diff qu'en [TD1](latex.md#le-signal-de-td1--comparer-les-macros-de-td-et-de-poly),
appliqué à `exams/` vs `poly/` :

- **`\defeqq`** — redéfinie localement dans **quatre** sujets distincts (2021,
  2022-s2, 2023-s1, 2023-s2), chacun avec son propre
  `\newcommand{\defeqq}{\overset{\mathrm{def}}{=}}`. Le jumeau exact du `\eqdef`
  trouvé en TD1 — même geste, nom différent, même divergence avec `\coloneqq`
  du poly (171 emplois).
- **`\Acal`** — tribu générique dans `exam2019.tex` et `exam2021_2.tex`
  (« La famille $\Acal = \ldots$ »), quand le poly nomme sa tribu générique
  `\AT` dans ses 280 emplois. Deux noms pour le même rôle structurel.

Deux occurrences indépendantes du même geste (réinventer « défini comme »)
suggèrent un manque réel de visibilité de `\coloneqq`, pas un accident isolé.
