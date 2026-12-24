<!-- LTeX: language=fr-FR -->

# Règles propres aux cours en LaTeX

Un cours écrit en LaTeX, avec
[`latex-template`](https://github.com/ocourses/latex-template), suit la **version 2**
de ces conventions. Cette page réunit ce qui, dans la v2, ne vaut que pour LaTeX :
dans un cours en Quarto, le moteur
([`doc-engine`](https://github.com/ocots/doc-engine)) s'en charge.

Les règles gardent leur numéro et leur texte. Les mesures faites sur les cours sont
restées dans la v2.17.0.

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
  numéroter des questions (règle [C6](communes.md#c6--listes-et-énumérations)).
- `\begin{exercise}` **n'accepte pas de titre libre**, seulement des clés :
  `label`, `points`, `nosolution`. Une citation de source
  (« d'après Sontag, ex. 1.4 ») se met en **texte d'intro** de l'exercice, on ne
  la perd pas.
- Un exercice sans texte d'intro : `\exercisenotext` en première ligne.

> **`exercise` est déjà la forme cible.** C'est le seul environnement du template
> qui prenne une liste clé-valeur et pose son label **tel quel**, sans préfixe
> ajouté — exactement ce que demande [C5](communes.md#c5--labels-et-renvois), et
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
[C5](communes.md#c5--labels-et-renvois)). Même contrainte dans le polycopié,
[P13](poly.md#p13--figures), qui donne la liste complète des environnements
concernés — tout ce qui porte une décoration `tcolorbox`, `example` et `lemma`
exceptés.
