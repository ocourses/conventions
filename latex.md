<!-- LTeX: language=fr-FR -->

# Règles propres aux cours en LaTeX

Un cours écrit en LaTeX, avec
[`latex-template`](https://github.com/ocots/latex-template), suit la **version 2**
de ces conventions. Cette page réunit ce qui, dans la v2, ne vaut que pour LaTeX :
dans un cours en Quarto, le moteur
([`doc-engine`](https://github.com/ocots/doc-engine)) s'en charge.

Les règles gardent leur numéro et leur texte. Les mesures faites sur les cours sont
restées dans la v2.17.0.

---

# Règles communes

Les règles de [`communes.md`](communes.md) valent aussi pour un cours en LaTeX. Voici les
moyens qui lui sont propres, avec le texte de la version 2 pour `C3` à `C6`.

## C1 en LaTeX — La langue et les abréviations

La langue du cours est déclarée par l'option `lang=` du template (`fr` par défaut, `en` pour
les rares cours en anglais). Elle vaut pour le texte, les intitulés et les commentaires
LaTeX (`%`). Pour les abréviations d'usage, employer les macros du template `\ie`, `\cf`,
`\resp`.

## Le signal de C2 : mesurer avec `grep`

La règle est [C2](communes.md#c2--cohérence-terminologique-et-notationnelle). La commande compte
chaque variante. Elle sert à ne rien oublier et à voir ce que coûte un changement ; elle ne
désigne pas le bon terme.

```bash
# combien de fois chaque variante, et où
grep -rn -E "point d'équilibre|point de fonctionnement" --include='*.tex' . \
  | sed -E "s/.*(point d'équilibre|point de fonctionnement).*/\1/" | sort | uniq -c
```

De même pour les noms propres :

```bash
grep -rn -E "Liapounov|Lyapounov|Pontriaguine" --include='*.tex' .
```

L'exception locale se trouve, par exemple, dans le cours de calcul différentiel
(`cd-application-differentiable.tex`) : le paragraphe qui pose
$f'(x) = \dif f(x) \cdot 1$ emploie les deux notations. Elle se signale par un commentaire
LaTeX.

## C3 — Macros du template plutôt que du LaTeX manuel

Utiliser systématiquement les macros dédiées du template plutôt que le LaTeX
manuel équivalent (normes, valeurs absolues, produit scalaire, notations de
Landau, intervalles, définition d'application, différentielle, opérateurs
usuels...), et `\dot{x}` (**jamais** `x'` pour une dérivée en temps — mais voir
l'exception locale de [C2](communes.md#c2--cohérence-terminologique-et-notationnelle), où
`f'` et `\dif f` coexistent exprès).

> Les noms de ces macros sont ceux du template, pas fixés ici : la liste à
> jour est **`template/doc/notations.md`**, référence vivante qui suit le
> template au fil de ses chantiers de renommage. Ne pas la dupliquer dans ce
> document — elle redaterait dès le prochain chantier.

### Vérifier avant de supposer

Le jeu disponible dépend du module chargé par l'option `math=` du cours
(`base`, `analysis`, `control`, `measure`). **Ne jamais inventer une macro du
template** : la chercher d'abord.

```bash
# la macro \foo existe-t-elle, et dans quel module ?
grep -rn -E '\\(newcommand|DeclareMathOperator)\*?\{\\foo\}' template/tex/math/
```

### Trois pièges vérifiés

| Piège | Réalité |
|---|---|
| `\Im` | **n'existe pas** dans le template. C'est le `\Im` standard de LaTeX = partie imaginaire, rendu **ℑ** en fraktur. Pour l'image d'une application : **`\im`** |
| `\ker` | le `\ker` standard donne « ker » minuscule ; le template fournit **`\Ker`** |
| `\rang` / `\rank` | résolu (chantier 2) : seul `\rank` existe, localisé par `lang=` (« rg » en français, « rank » en anglais). `\rang` est un alias déprécié, conservé pour compatibilité |

### Divers

- Une macro absente du template : définition locale minimale et **commentée**
  dans le préambule, signalée en relecture. Exemple existant :
  `\renewcommand{\M}{\mathcal M}`, parce que le template définit `\M` comme un M
  **gras**.
- `\functiondef` du template produit un `array` **nu** : ne s'utilise qu'en mode
  maths (`\[ \functiondef{...} \]`).

## C4 — Typographie

**Ne pas faire à la main ce que le paquet fait mieux.** Le template charge
babel dans la langue du cours, et babel connaît la typographie de cette langue —
les deux premières lignes du tableau existent pour rappeler de le **laisser
faire**.

| Point | Règle | Vérification |
|---|---|---|
| Deux-points | **ne pas écrire `~:`** — babel-french pose l'espace tout seul | `grep -rn '~:' --include='*.tex' .` |
| Guillemets | **`\enquote{…}`** — jamais `` `` `` ni `"` ni `\og` | `grep -rn "\`\`\|\\\\og\b" --include='*.tex' .` |
| Apostrophes | U+2019 → U+0027 dans les sources | `grep -rn $'’' --include='*.tex' .` |
| Terme défini | première occurrence : `\keyword{terme}` **et** `\index{terme}` | — |
| Renvois | capitalisés et insécables : `Théorème~\ref{…}`, `Définition~\ref{…}`, `Figure~\ref{…}`, `Exemple~\ref{…}`, `Section~\ref{…}`, `Sous-section~\ref{…}`, `Exercice~\ref{…}` ; **le mot nomme le niveau de la cible** (voir ci-dessous) | `grep -rn -E '(^\|[^-[:alpha:]])(théorème\|définition\|figure\|exemple\|section\|sous-section\|exercice)[ ~]*\\ref' --include='*.tex' .` |
| Niveau du renvoi | `Section~\ref{sec:…}`, `Sous-section~\ref{ssec:…}` : le mot suit le préfixe du label ([C5](#c5--labels-et-renvois)) | `grep -rn -E 'Section~\\ref\{ssec:\|Sous-section~\\ref\{sec:' --include='*.tex' .` |
| Étapes de preuve | `\newstep` pour séparer les étapes d'une preuve longue | — |
| Mots composés | « sous-section », « sous-espace » (trait d'union) | `grep -rn 'sous [a-zé]' --include='*.tex' .` |

### Le mot du renvoi nomme le niveau de la cible

Un renvoi vers une `\subsection` s'écrit `Sous-section~\ref{ssec:…}`, vers une
`\section` `Section~\ref{sec:…}` : **le préfixe du label** (table de
[C5](#c5--labels-et-renvois)) **décide du mot**. Écrire « Section » pour une
sous-section fait croire au lecteur que la cible est plus grande qu'elle ne
l'est, et la règle n'a alors qu'une seule bonne façon par cas.

Cette règle est **vérifiable sans jugement** : le préfixe est déjà celui que
`ocots-lint` contrôle pour C5, la commande du tableau trouve les deux écarts
(`Section~\ref{ssec:…}`, `Sous-section~\ref{sec:…}`). Les sous-sous-sections ne
sont pas couvertes : C5 n'a pas de préfixe pour elles, on l'ajoutera avec le
premier cours qui en emploie.

### Pourquoi pas `~:`

babel-french rend le `:` actif et pose lui-même l'espace insécable. Les trois
écritures donnent **exactement** le même résultat — mesuré sur `mot: fin`,
`mot : fin` et `mot~: fin` :

```text
COLLE = 44.37804pt   ESPACE = 44.37804pt   TILDE = 44.37804pt
```

Le `~` est donc du bruit dans la source, qui laisse croire à une règle
typographique là où il n'y en a pas. Idem pour `\ie~` et `\cf~`, qui
contournent un défaut du template (voir [`template.md`](template.md)) plutôt qu'une
règle de langue.

### Pourquoi `\enquote{…}`

`` ``ceci'' `` ne donne **pas** de guillemets français : sous `[french]{babel}`,
la sortie est **“ceci”** (guillemets anglais, U+201C/U+201D). `\enquote{…}`, de
`csquotes` avec `autostyle`, suit `lang=` tout seul et gère l'imbrication :

| Source | `lang=fr` | `lang=en` |
|---|---|---|
| `\enquote{ceci}` | « ceci » | “ceci” |
| `\enquote{a \enquote{b}}` | « a “b” » | “a ‘b’ ” |

C'est la seule écriture qu'un cours bilingue n'a pas à retoucher, et la seule
qu'on ne peut pas se tromper à écrire. (Une macro maison `\quote` était
impossible : `\begin{quote}` se développe en `\quote`.)

## C5 — Labels et renvois

> **La clé qu'on écrit est la clé qu'on référence.**

Une seule règle, valable pour **tout** objet étiquetable — boîte du template,
figure, tableau, section, équation :

| | |
|---|---|
| on déclare | `label=<clé>` (environnements du template) ou `\label{<clé>}` (objets LaTeX) |
| le label posé est | **exactement** `<clé>` — le template n'ajoute rien |
| on cite | `\ref{<clé>}` — la même chaîne, caractère pour caractère |

Aucun préfixe automatique : c'est le seul dessin uniforme sur tout un document,
puisqu'une `figure` ou une `section` ne peut de toute façon pas être préfixée
par le template.

### Le préfixe fait partie de la clé

Il est écrit par l'auteur, jamais ajouté par la mécanique. **Nommer est une
convention, pas une mécanique.**

| Objet | Préfixe | Objet | Préfixe |
|---|---|---|---|
| théorème (`theorem`) | `thm:` | figure (`figure`) | `fig:` |
| définition (`definition`) | `def:` | tableau (`table`) | `tab:` |
| proposition (`proposition`) | `prop:` | section (`\section`) | `sec:` |
| corollaire (`corollary`) | `cor:` | sous-section (`\subsection`) | `ssec:` |
| lemme (`lemma`) | `lem:` | chapitre (`\chapter`) | `chap:` |
| exemple (`example`) | `exa:` | partie (`\part`) | `part:` |
| remarque (`remark`) | `rem:` | équation (`equation`, `align`, `gather`, `multline`) | `eq:` |
| exercice (`exercise`) | `ex:` | hypothèse (`assumption`) | `hyp:` |
| conjecture (`conjecture`) | `conj:` | | |

Entre parenthèses, le nom LaTeX de l'objet : `ocots-lint` lit cette table
pour vérifier qu'un label porte le préfixe de ce qu'il étiquette (les alias
du template, `mytheorem`…, suivent leur cible). Un label posé dans un
objet absent de la table n'est pas vérifié.

**Une hypothèse se cite avec `\eqref`**, pas `\ref` : le template étiquette les
`assumption` par un compteur `H1`, `H2`…, et `\eqref` les rend entre parenthèses.
La forme est « sous les Hypothèses~`\eqref{hyp:ocp}` ». C'est l'usage constant du
poly de contrôle optimal (8 renvois sur 8).

### Ne poser un label que si l'objet est cité

Vérifier au `grep` les renvois réels avant d'en ajouter un. Ne pas étiqueter en
masse « au cas où ».

```bash
grep -rn 'ref{thm:cauchy}' --include='*.tex' .
```

`./conventions/bin/verifier C5` le fait pour tout le cours : label jamais
cité, préfixe qui ne nomme pas l'objet (table ci-dessus), hypothèse citée
par `\ref`. Les références non résolues et labels dupliqués, eux, se lisent
dans le journal de compilation : la CI des cours en fait échouer la PR.

### Zéro référence non résolue

Un document se compile sans aucune référence non résolue ni label multiplement
défini. Un `??` dans le PDF est un bug, pas un détail.

Sans préfixe automatique, deux objets peuvent se disputer une clé — LaTeX
**erreur** alors sur un label dupliqué, ce n'est jamais silencieux.

## C6 — Listes et énumérations

**Jamais de numérotation saisie à la main.** Pas de « 1) 2) 3) » ni de
« (i) (ii) » tapés dans le texte : `enumerate` sait le faire, et lui seul
permet d'y renvoyer.

### Choisir l'environnement

| Besoin | Environnement |
|---|---|
| points numérotés d'un **énoncé** (conditions équivalentes, assertions d'un théorème) | `enumerate[label=\roman*)]` → i), ii), iii) |
| liste ordinaire dans le texte courant | `enumerate` ou `itemize`, réglages par défaut |
| énumération **courte, dans le fil d'une phrase** | `enumerate*` / `itemize*` — `enumitem` est chargé avec `[inline]` |
| **termes définis** ou corrigé structuré par numéros d'énoncé | `description` (`\item[1.]`, `\item[a.]`) |
| **questions** d'un TD ou d'un examen | `question` / `subquestion` — voir [TD3](#td3--questions--les-environnements-pas-la-numérotation-manuelle) |

Les points numérotés d'un énoncé prennent **toujours** `label=\roman*)` :

```latex
Les assertions suivantes sont équivalentes :
\begin{enumerate}[label=\roman*)]
  \item $f$ est mesurable ;
  \item $f^{-1}(B)$ est mesurable pour tout borélien $B$.
\end{enumerate}
```

### Ne jamais régler l'espacement dans un document

Le **support** s'en charge, une fois pour tous les documents :

```latex
\setlist{itemsep=0.0em}     % ocots-carrier-book.sty:96
\setlist{itemsep=0.25em}    % ocots-carrier-slides.sty:157
```

Un `\setlist`, un `itemsep=`, un `topsep=` ou un `\vspace` posé à la main dans
un document est ce qui fait diverger l'allure d'un poly et de ses transparents.
Si un réglage manque, il se corrige **dans le support**, pas dans le cours.

```bash
grep -rn -E '\\(setlist|vspace)|itemsep|topsep|parsep' --include='*.tex' .
```

`./conventions/bin/verifier --mesure` compte ces espaces manuels (avec
`\smallskip`, `\medskip`, `\bigskip`) sans bloquer : il y en a trop dans le
corpus pour en faire une règle aujourd'hui.

### Finir une preuve sur une liste ou une équation : `\qedhere`

Le symbole de fin (■ pour `proof`, □ pour `example`) est posé à `\end{…}`. Si
la boîte se termine par une liste ou une équation hors texte, il passe **seul
sur une nouvelle ligne**. On écrit `\qedhere` là où il doit apparaître : dans
le dernier `\item`, ou dans l'équation. **Jamais de `\vspace` négatif** pour
le remonter.

```latex
\begin{proof}
    \begin{enumerate}
        \item premier point ;
        \item second point. \qedhere
    \end{enumerate}
\end{proof}
```

Signalé par l'outil (C6), qui lit la source. Il ne voit pas le cas d'une
dernière ligne de texte **pleine**, qui rejette aussi le symbole : pour
celui-là, `template/examples/check-qed.sh main.pdf` lit le PDF rendu.

### Note de bas de page dans un énoncé : pas de compensation

Dans une boîte, la note s'appelle par `\footnotemark` et son texte se pose par
`\footnotetext` **juste après la boîte**, même si une preuve suit. Le template
ne laisse plus d'écart en trop (ocots-latex-template#51) : un `\vspace` collé à
un `\footnotetext` compense un défaut disparu et resserre désormais la page.
Signalé par l'outil (C6).

### Pourquoi les listes ne suivent pas la typographie française

`ocots-lang-fr.def:22` pose `\frenchbsetup{StandardLists=true}`, qui
**désactive** la mise en forme française des listes de babel — nécessaire, car
`frenchb` et `enumitem` se marchent dessus. Conséquence assumée : les
conventions françaises de liste (tirets cadratins, espacement resserré) ne
s'appliquent pas, et c'est `\setlist` qui gouverne. **Ce réglage ne se
« corrige » pas.**

---

# Polycopié

Les règles sont dans [`poly.md`](poly.md) ; voici leurs moyens en LaTeX. Un cours qui reste
sur la version 2 suit aussi `P8`, `P10`, `P11` et `P12`, retirées de la version 3.

## Le signal de P1 : compter les renvois

Un résultat est cité de loin quand son label est référencé ailleurs (règle
[C5](#c5--labels-et-renvois)) :

```bash
grep -rn 'ref{thm:cauchy}' --include='*.tex' . | wc -l
```

Sur un chapitre entier, `ocots-lint extraire` donne ce compte pour chaque boîte, et
`citations.ailleurs` dit si elle est citée d'un autre fichier
([l'extraction](#lextraction-pour-une-relecture-de-jugement)). Un argument qui ne sert qu'une
fois reste une étape de preuve, introduite par `\newstep`.

## Les signaux de P2, P3 et P5

```bash
./conventions/bin/verifier P2 poly/    # un \end{boîte} suivi d'un \begin{boîte}
./conventions/bin/verifier P3 poly/    # deux formes sûres d'amorce manquante
./conventions/bin/verifier P5 poly/    # plus de trois remarques d'affilée
```

P2 se détecte exactement. P3 ne se juge pas mécaniquement : l'outil repère seulement la phrase
d'annonce qui **s'arrête** à l'annonce, et celle qui **ne se termine pas** avant `\begin{…}`.
P5 donne la longueur des chaînes : il dit où regarder, pas où est la faute.

## P6 en LaTeX — Le contre-exemple

Un contre-exemple est un `example` : `\begin{example}[Contre-exemple]`.

## P7 — Ouverture de chapitre et de section

```latex
\chapter{Théorie de la mesure}%
\label{chap:theorie-mesure}%
\minitoc%

\begin{chapterintro}
    <introduction du chapitre>
\end{chapterintro}

\section{Espaces mesurables}
```

`minitoc` est chargé par le support livre (`ocots-carrier-book.sty`, avec `minitocdepth=2`) :
rien à faire d'autre que l'appeler.

Lorsqu'un chapitre étoilé est ajouté à la table des matières, appeler `\adjustmtc` juste après
`\addcontentsline` dans le fichier qui porte ce chapitre. Cette commande réajuste le compteur
interne de `minitoc` et évite que les mini-tables des chapitres numérotés soient décalées. Elle
ne doit pas être ajoutée pour un chapitre étoilé qui ne figure pas dans la table des matières.

L'introduction est composée **en retrait**, dans l'environnement `chapterintro` du template
([chantier 3](template.md#chantier-3--correctifs-divers)) — jamais en détournant `quote` ou
`quotation`, qui sont des environnements de citation.

### Le saut de page : seulement si l'introduction est courte

**Un `\clearpage` après l'introduction ne se met que si elle est assez courte pour que la
première section commence sur la page de titre du chapitre.** Une introduction qui remplit la
page ou déborde sur la suivante enchaîne directement sur la première section : un saut de page
y laisserait un grand blanc. Le critère se lit sur le PDF compilé, pas dans la source :

```bash
# sans \clearpage : même page pour 3 et 3.1 → en ajouter un
grep -E 'numberline \{3(\.1)?\}' build/main.toc
```

À revérifier quand l'introduction change de longueur.

### Le bloc `assumption`, pour un cadre lourd

Quand le cadre a plusieurs conditions et que plusieurs résultats cités le partagent, il se pose
dans un bloc `assumption` (étiqueté `H1`, `H2`…), amené par une phrase — « Rappelons les
hypothèses sur les données du problème. » — et les énoncés s'y réfèrent :

```latex
\begin{assumption}%
  \label{hyp:ocp}
  Soit un système contrôlé non autonome $\dot{x}(t) = f(t,x(t),u(t))$ où $f$ est
  une application lisse de $\Ical \times \Omega \times \Ucal$ dans $\R^n$…
\end{assumption}

… sous les Hypothèses~\eqref{hyp:ocp}, …
```

Le renvoi se fait avec **`\eqref`**, pas `\ref` (règle [C5](#c5--labels-et-renvois)).
`assumption` est bâti sur `\newtheorem`, comme `lemma`, `example` et `remark` : le label se pose
par `\label{…}` dans le corps. La forme `[label=hyp:ocp]` est la **cible** du
[chantier 1](template.md#chantier-1--signature-des-environnements-et-labels), pas la syntaxe
d'aujourd'hui.

## P8 — Ne pas répéter une hypothèse

Une hypothèse qui sert à plusieurs conséquences dans un même exemple ou une même preuve se pose
**une seule fois**, à l'endroit qui les couvre toutes. `\newstep` sépare les étapes d'une preuve
(existence, unicité, cas i)/ii)…) sans dupliquer leur cadre commun.

## Le signal de P9 : un même intitulé, deux fois

```bash
grep -rhoE '\begin\{(my)?(theorem|proposition|corollary|definition)\}\{[^}]+\}' \
  --include='*.tex' poly/ | sed -E 's/\\begin\{(my)?[a-z]+\}\{//' \
  | sort | uniq -c | sort -rn | awk '$1>1'
```

Un signal, pas un verdict : écarter d'abord les lignes commentées.

## P11 — Typographie et index

La typographie est celle de [C4](#c4--typographie). Elle se corrige dans une passe à part :

```bash
./conventions/bin/nettoyer C4 poly/            # aperçu
```

La paire `\keyword{terme}` + `\index{terme}` à la première occurrence est ce qui **peuple
l'index** ([P14](#p14--structure-du-polycopié)). Un index vide signale une passe qui n'a pas eu
lieu.

## P12 — Un label seulement si le résultat est cité

La clé qu'on écrit est la clé qu'on référence, préfixe compris ([C5](#c5--labels-et-renvois)).
**Ne pas étiqueter en masse** : *poser un label, c'est déclarer que le résultat sera lu
isolément, donc s'engager à le rendre autonome* ([P1](poly.md#p1--placement-des-hypothèses)).

**Aucune exception pour un résultat classique non cité** — Peano, Riesz, Lyapunov. Le label se
pose le jour où un renvoi en a besoin.

```bash
./conventions/bin/verifier C5 poly/    # depuis la racine du cours : labels du poly, croisés
                                       # avec les renvois de tout le cours
```

## P13 — Figures

Placement `[ht!]` par défaut. **Une figure ne vit pas dans une boîte décorée** : elle en casse
la mise en page (`! LaTeX Error: Float(s) lost.`, vérifié par compilation). Elle est sortie en
`figure` flottante, et le `\ref` qui la vise est vérifié après déplacement. Même contrainte
dans un exercice, [TD9](#td9--flottants-dans-un-exercice).

| Cassent (`Float(s) lost.`) | Tolèrent une figure |
|---|---|
| `theorem` `definition` `proposition` `corollary` `conjecture` | `example` |
| `remark` `assumption` `openquestion` `difficulty` `exercise` | `lemma` |

Le critère : **décoré → casse**, **nu → passe**. `example` et `lemma` sont les deux seuls
environnements de la famille `\newtheorem` sans habillage `tcolorbox`.

## P14 — Structure du polycopié

Référence :
[`calcul-differentiel-edo-enseignants/poly/main.tex`](https://github.com/ocourses/calcul-differentiel-edo-enseignants/blob/main/poly/main.tex).

| Partie | Contenu | Obligatoire |
|---|---|---|
| `\frontmatter` | `\maketitle` · **Avant-propos** · `\tableofcontents` · **Notations** | oui |
| `\mainmatter` | `\part` / `\chapter`, corrections d'exercices en fin de partie (ou de document, si pas de `\part`) | oui |
| `\begin{appendix}` | compléments, grands théorèmes | selon le cours |
| `\backmatter` | **bibliographie** · **`\printindex`** | oui |

**L'avant-propos**, un `\chapter*{Avant-propos}` court, dit :

- la **genèse** du document — d'où il vient, sur quel cours antérieur il s'appuie, qui l'a
  rédigé et quand ;
- les **contributions** — collègues qui ont assuré le cours, complété des corrigés, relu ;
- l'**assistance d'un agent conversationnel** quand il y en a eu une, en précisant que les
  modifications ont fait l'objet d'une relecture et d'une validation humaines ;
- **comment signaler une erreur** : lien vers les issues du dépôt public, en demandant page et
  section.

**La page de notations**, un `\chapter*{Notations}` dans `frontmatter/notations.tex`, fixe le
décor global du cours, et le corps n'y revient pas :

- un paragraphe d'ouverture pose les conventions permanentes (« Sauf mention contraire,
  $(E,\norm{\cdot}_E)$ et $(F,\norm{\cdot}_F)$ désignent des espaces vectoriels normés sur
  $\R$… ») ;
- puis des `\paragraph*` thématiques, chacun avec une `longtable` à deux colonnes : la notation,
  sa description ;
- les entrées **utilisent les macros du template** (règle
  [C3](#c3--macros-du-template-plutôt-que-du-latex-manuel)).

**L'index**, `\printindex` en `\backmatter`, est alimenté par les `\index{…}` de
[P11](#p11--typographie-et-index).

---

# Transparents

Un cours en LaTeX fait ses transparents avec `beamer` et `\usepackage{ocots}` ; le support est
déduit de la classe. Les règles sont dans [`slides.md`](slides.md) ; voici leurs moyens en LaTeX,
et le texte de la version 2 pour ce que la version 3 ne garde pas.

## Deux façons de faire des transparents

Un cours choisit l'une des deux, une fois pour toutes, et le dit dans son guide. La version 3 ne
garde que la seconde.

| | **Les transparents reprennent le poly** | **Les transparents choisissent** |
|---|---|---|
| Exemple | `mesure-integration` | `controle-optimal` |
| Contenu | tous les résultats, dans l'ordre du poly | ce qui porte le discours ([SL12](slides.md#sl12--un-discours-pas-un-déroulé)) |
| Numérotation | celle du poly ([SL2](#sl2-en-latex--la-numérotation)) | boîtes non numérotées, titrées ([SL2](#sl2-en-latex--la-numérotation)) |
| Preuves | complètes, fractionnées s'il le faut ([SL5](#sl5-en-latex--les-preuves)) | courte, idée ou renvoi ([SL5](slides.md#sl5--une-preuve--courte-en-idée-ou-au-poly)) |
| Manipulation | une par section ([SL10](#sl10-en-latex--le-temps-de-manipulation)) | au plus deux par chapitre ([SL10](slides.md#sl10--un-ou-deux-temps-de-manipulation-par-chapitre)) |

## SL2 en LaTeX — La numérotation

**Quand les transparents reprennent le poly**, la Définition 2.3 des transparents est la
Définition 2.3 du polycopié : même découpage en sections, mêmes numéros. C'est un objectif, pas
une contrainte absolue. Retirer une preuve ou un corrigé ne décale rien ; ce qui décale, c'est
**une définition présente d'un seul côté**, ou **un découpage de sections différent**. L'écart
est le signe qu'une notion manque au poly : c'est là qu'on l'ajoute
([SL1](slides.md#sl1--le-polycopié-est-la-référence-dans-un-seul-sens)).

**Quand les transparents choisissent**, une numérotation propre différerait de celle du poly et
induirait en erreur. On n'en met donc **aucune** :

- les boîtes sont **non numérotées** (`theorem*`, `definition*`…) et portent un **titre**
  (« Règle des multiplicateurs ») ;
- seul le **numéro de chapitre** est celui du poly ;
- on renvoie au poly **par le titre** du résultat, et aux exercices par leur intitulé, pas par
  leur numéro.

## SL4 en LaTeX — Le titre de la diapositive

L'environnement `slide{titre}` porte le fil ; une `frame` nue sert aux pages de titre et aux
transitions. Deux boîtes sous un même `slide{titre}` ou une `frame{titre}` ne sont pas un
enchaînement [P2](poly.md#p2--pas-de-blocs-isolés-ou-enchaînés-sans-texte) ; une suite de boîtes
dans une `frame` nue en est un.

Pour relire la suite des titres
([SL13](slides.md#sl13--un-titre-qui-dit-ce-quil-faut-retenir)) :

```bash
grep -n '\\begin{slide}' slides/*.tex
```

## SL5 en LaTeX — Les preuves

Dans un cours qui garde les preuves complètes, une preuve qui tient sur une diapositive y va. Une
preuve qui déborde se **fractionne** (`proofbegin`, `proofmiddle`, `proofend`) ; elle n'est jamais
compressée en corps 7.

## SL6 en LaTeX — `\pause`

La remise à zéro des compteurs entre deux `\pause` est gérée par le support du template : ne pas
la bricoler dans le document. Vérifier dans le PDF que la numérotation des boîtes est la même sur
chaque étape de la diapositive.

## SL7 en LaTeX — Où vivent les figures

Les figures des transparents sont dans le dossier du chapitre (`slides/chapitreN/figures/`). Une
figure partagée avec le poly se **copie** ; elle ne se référence pas par un chemin relatif qui
traverse les dossiers.

## SL8 en LaTeX — Le thème et la page de titre

`theme=ocots` par défaut ; `legacy-dark` reste disponible pour la projection. Le choix se fait
**au préambule**, une fois. Pas de couleur posée à la main dans le corps d'une diapositive ;
`\slidecolor` change la couleur d'en-tête d'une série.

`\slidetitlepage` compose la page de titre, avec les logos de `\ocotslogos` : on ne la recompose
pas à la main, sinon elle ne suit pas un changement d'établissement.

## SL10 en LaTeX — Le temps de manipulation

L'invite (`\invite`) reste seule, bien visible, centrée ; la réponse vient sur la même diapositive,
après un `\pause`, ou en remplaçant l'invite (`\only<1>` pour l'invite, `\only<2>` pour la réponse).

Un cours dont les transparents reprennent le poly en propose **au moins un par section**. Des
exemples, pris dans `mesure-integration` (chapitre 2) :

| Invite | Énoncé | Ce qu'on attend |
|---|---|---|
| Qu'allons-nous montrer ? | $\sigma(\mathcal{C}) = \mathcal{B}(\mathbb{R})$, $\mathcal{C}$ les intervalles ouverts | $\mathcal{C} \subset \sigma(\mathcal{O})$ et $\mathcal{O} \subset \sigma(\mathcal{C})$ |
| Exercice : faire la preuve. | l'image réciproque d'une tribu est une tribu | vérifier les trois axiomes (formules de Hausdorff) |
| Exercice : le démontrer. | une application continue est borélienne | $f^{-1}(\mathcal{O}_2) \subset \mathcal{O}_1 \subset \sigma(\mathcal{O}_1)$ |
| Exercice : le démontrer. | $\mu \in \{0, 1\}$ sur la tribu des parties dénombrables ou co-dénombrables | $\mu(\emptyset) = 0$ et $\sigma$-additivité |

## SL11 en LaTeX — `\emphB`

Dans le texte d'une diapositive, `\emphB{…}` marque une **hypothèse à ne pas oublier** : « deux à
deux disjoints », « $\sigma$-finies », « intégrable ». Une conclusion ou une emphase ordinaire
utilise `\emph{…}` ou du texte normal ; un terme défini garde `\keyword{…}`
([C4](#c4--typographie)).

Ne pas imbriquer `\textbf` dans `\emphB` : la couleur et la graisse sont deux signaux différents.
Le gras imbriqué se vérifie :

```bash
grep -rn '\\emphB{\\textbf' --include='*.tex' .
```

---

# TD et corrigés

## Le signal de TD1 : comparer les macros de `td/` et de `poly/`

La règle est [TD1](td.md#td1--le-cours-fait-référence). Une macro utilisée dans les TD mais jamais dans le poly est un candidat direct :

```bash
comm -23 <(grep -rhoE '\\[A-Za-z]{2,}' --include='*.tex' td | sort -u) \
         <(grep -rhoE '\\[A-Za-z]{2,}' --include='*.tex' poly | sort -u)
```

## TD2 — Un énoncé se colle tel quel du TD au polycopié

C'est la promesse du template : `exercise`, `question`, `subquestion` sont les
mêmes environnements des deux côtés. **Ne pas réécrire un énoncé pour le
déplacer** — un exercice de TD promu en exercice de poly (ou l'inverse) se copie
sans retouche.

## TD3 — Questions : les environnements, pas la numérotation manuelle

- `question` pour 1., 2., … · `subquestion` pour 2.1., 2.2., …
- **Jamais** de « 1) 2) 3) » saisis à la main, ni d'`enumerate` détourné pour
  numéroter des questions (règle [C6](#c6--listes-et-énumérations)).
- `\begin{exercise}` **n'accepte pas de titre libre**, seulement des clés :
  `label`, `points`, `nosolution`. Une citation de source
  (« d'après Sontag, ex. 1.4 ») se met en **texte d'intro** de l'exercice, on ne
  la perd pas.
- Un exercice sans texte d'intro : `\exercisenotext` en première ligne.

> **`exercise` est déjà la forme cible.** C'est le seul environnement du template
> qui prenne une liste clé-valeur et pose son label **tel quel**, sans préfixe
> ajouté — exactement ce que demande [C5](#c5--labels-et-renvois), et
> ce vers quoi le [chantier 1](template.md#chantier-1--signature-des-environnements-et-labels)
> veut amener tous les autres. Écrire `label=ex:matrices` puis citer
> `\ref{ex:matrices}` fonctionne donc **dès aujourd'hui**.

## TD7 — Une source, deux versions

Chaque TD sépare le contenu commun de ses deux wrappers de compilation :

```text
tdN/contenu.tex
tdN/sujet.tex       — solutions=none
tdN/correction.tex  — solutions=inline
```

`contenu.tex` porte les énoncés et leurs corrigés. Les deux wrappers partagent
le même préambule, au titre et à l'option `solutions=` près, puis chargent ce
contenu par `\input{contenu}`. Il n'y a donc ni copie de l'énoncé, ni fichier
`sol_tdN.tex`, ni préambule à basculer à la main avant chaque compilation.

Dans un TD, un corrigé s'écrit avec l'environnement `correction` : il disparaît
en `solutions=none` et paraît en `solutions=inline`. La commande `\solution`,
qui sépare le haut et le bas d'un `exercise` et permet notamment le report avec
`solutions=end`, reste le mécanisme des exercices du polycopié.

## TD8 — Un corrigé au fil des questions

Chaque `correction` suit **immédiatement** la `question` ou `subquestion`
qu'elle corrige, à l'intérieur de l'`exercise`. Elle est un environnement frère
de la question, pas un environnement imbriqué dedans :

```latex
\begin{question}
    Montrer que la suite converge.
\end{question}
\begin{correction}
    Appliquer le théorème de convergence dominée.
\end{correction}
```

Si une même démarche corrige plusieurs questions consécutives, la correction
suit la dernière question concernée et l'annonce explicitement. Un exercice
sans `question` place sa correction directement après son énoncé, toujours
avant `\end{exercise}`.

Cette proximité conserve l'association entre l'énoncé et sa correction sans
rouvrir `question`, sans recopier les numéros dans une liste `description` et
sans employer `\newquestion`. Un renvoi utile à une autre question se fait
normalement par `\label` / `\ref`.

## TD9 — Flottants dans un exercice

`\begin{figure}` ou `\begin{table}` **dans** un `exercise` ou une `question`
donne `! LaTeX Error: Float(s) lost.` (vérifié par compilation, y compris pour
une figure dans un `question` imbriqué dans un `exercise` — c'est la boîte
`exercise` qui décide, pas la présence du `question`). Sortir le flottant de la
boîte, ou le passer en non-flottant :

```latex
\begin{center}…\captionof{figure}{…}\end{center}
```

Puis vérifier que le `\label` / `\ref` qui le vise pointe toujours (règle
[C5](#c5--labels-et-renvois)). Même contrainte dans le polycopié,
[P13](#p13--figures), qui donne la liste complète des environnements
concernés — tout ce qui porte une décoration `tcolorbox`, `example` et `lemma`
exceptés.

---

# Sujets d'examen

Les règles sont dans [`exam.md`](exam.md) ; voici comment un sujet en LaTeX les tient. Il
emploie la classe `ocots-exam` et partage l'essentiel de la mécanique d'un TD : `exercise`,
`question`, `subquestion`, `correction`.

## EX1 en LaTeX — Pas de renvoi au polycopié

Pas de `\ref{…}` vers le polycopié dans un sujet : c'est un autre document, le renvoi ne
résout donc pas, et [C5](#c5--labels-et-renvois) exige zéro référence non
résolue.

## EX2 en LaTeX — Les conditions dans le préambule

`\duree`, `\documents`, `\calculatrice` et `\examnote` (la remarque libre), dans le
préambule. Un champ oublié n'est pas signalé : il manque dans le sujet, à voir en relecture.

## EX3 en LaTeX — Les points en clé de l'exercice

`\begin{exercise}[points=4]` : les points s'affichent après le numéro de l'exercice, et le
total se calcule.

## EX4 en LaTeX — Les parties

Les parties d'un sujet s'écrivent avec `docpart`.

## EX6 en LaTeX — Une source, le sujet et le corrigé

Le contenu commun vit dans `contenu.tex` ; `sujet.tex` le compile avec `solutions=none`, et
`correction.tex` avec `solutions=inline` ([TD7](#td7--une-source-deux-versions)). Chaque
environnement `correction` est dans l'`exercise`, après sa question
([TD8](#td8--un-corrigé-au-fil-des-questions)). Le sujet et le corrigé se publient
séparément, chacun par une entrée dans `publication.toml`.

## Le signal de EX7 : comparer les macros de `exams/` et de `poly/`

La règle est [EX7](exam.md#ex7--notations-identiques-au-cours). La commande est celle de
[TD1](#le-signal-de-td1--comparer-les-macros-de-td-et-de-poly), appliquée à `exams/` : une
macro utilisée dans les sujets mais jamais dans le poly est un candidat direct.

---

# La méthode en LaTeX

La méthode est dans [`methode.md`](methode.md) ; voici les commandes d'un cours en LaTeX,
avec le texte de la version 2.

## Avant de commencer

Compiler et **noter les warnings existants**. Relever aussi le compte des règles outillées :
il donne l'ampleur du travail et permet de l'annoncer.

```bash
./conventions/bin/verifier poly/ 2>&1 >/dev/null   # les comptes, par règle
```

Chaque salve annonce ensuite ce qu'elle change des deux côtés : warnings inchangés ou
résorbés, compte de règle en baisse. La dernière salve vise **zéro warning**.

## La vérification d'une salve

1. **compiler** avec `latexmk` : exit 0, et le log **sans** référence non résolue ni label
   multiplement défini, warnings comparés à ceux du départ ;
2. **vérifier les trouvailles que la salve a introduites**, et elles seules :

   ```bash
   ./conventions/bin/ocots-lint verifier --nouvelles origin/main <périmètre>
   ```

   Les trouvailles déjà présentes sur `origin/main` ne sont pas celles de la salve : elles
   relèvent de leur propre passe (ou d'une issue `[conventions]`). Une trouvaille nouvelle se
   corrige, ou, si elle est jugée correcte, s'exempte dans la source avec sa raison (README
   d'`ocots-lint`, « Exempter une trouvaille justifiée ») ;
3. **relire le diff** et ne garder que les changements demandés ;
4. ne pas ajouter d'artefact de compilation (`*.aux`, `build/`…). Si le PDF est suivi par
   git, il a son propre commit, `build: recompilation`, en fin de salve.

Zéro trouvaille nouvelle ne veut pas dire règle respectée : l'outil ne couvre qu'une partie
des règles (`./conventions/bin/ocots-lint couverture`), le reste se relit.

## Le nettoyage mécanique

`bin/nettoyer` corrige d'un coup ce qui l'est : les `~:` inutiles, les guillemets. Il se fait
seul, dans sa propre salve et sa propre PR. Il ne doit rien changer au rendu : recompiler, et
**comparer le texte du PDF avant et après**.

```bash
pdftotext avant.pdf avant.txt && pdftotext apres.pdf apres.txt && diff avant.txt apres.txt
```

## L'extraction, pour une relecture de jugement

P1, P3, P4 et P7 ne se vérifient pas : elles se jugent. `ocots-lint extraire` (à partir
d'ocots-lint v0.8.0) en prépare la relecture, sans rien juger :

```bash
./conventions/bin/ocots-lint extraire poly/<chapitre>.tex > extraction.json
```

- **les boîtes**, chacune avec son empreinte, sa famille, sa section, ses citations
  (`citations.ailleurs` : citée d'un autre fichier, donc lue isolément, pour P1), son amorce
  et ce qui la précède (P3), sa preuve, sa reprise et ce qui la suit (P4) ;
- **la carte des sections** : ouverture (texte, introduction de chapitre, `\minitoc`),
  contenu dans l'ordre, blocs `assumption`, ce qui termine la section (P7, et P4 en fin de
  section).

L'extraction garantit que **rien n'est sauté** : le rapport juge chaque boîte et chaque
section qu'elle liste, ni plus ni moins, et ne relit dans la source que ce qu'il faut (le
corps d'un résultat pour P1). Le format est décrit par le schéma `extraire-1.schema.json`
d'ocots-lint. Un agent suit le rôle `judgment-reviewer` d'`ocourses/agents`.

P1 et P4 ne portent que sur les **résultats** (famille `resultat` de l'extraction) : un
exemple qui suit un résultat *est* son exploitation, et une section qui finit sur un exemple
n'est pas un point P4.
