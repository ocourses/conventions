<!-- LTeX: language=fr-FR -->

# Sujets d'examen

Ce qui vaut pour un sujet d'examen et son corrigé. Lire d'abord
[`communes.md`](communes.md). Les moyens cités sont ceux de
[`doc-engine`](https://github.com/ocots/doc-engine) ; un cours en LaTeX reste sur la
version 2, et ce qui lui est propre est dans [`latex.md`](latex.md#sujets-dexamen).

**Le lecteur** est d'abord un étudiant en temps limité, sans son cours : tout ce qu'il lui
faut est sur le sujet. Plus tard, un autre étudiant révise avec le corrigé. Entre les deux,
les correcteurs s'en servent pour noter de la même façon.

C'est un guide. Un passage qui s'écarte d'une règle pour une bonne raison reste tel quel,
et la raison est écrite à côté, dans la source.

---

## Le sujet

### EX1 — L'énoncé est autonome

Le sujet se traite sans le cours, sauf si les documents sont autorisés. Un résultat du cours
dont on a besoin est rappelé dans l'énoncé, ou nommé sans ambiguïté (« le théorème de
convergence dominée »). Le sujet ne renvoie pas au cours ; le corrigé, lu après l'épreuve,
le peut.

### EX2 — Conditions annoncées en tête

La durée, les documents et la calculatrice sont annoncés avant le premier exercice. Vient
ensuite ce que l'étudiant doit savoir pour s'organiser : quelles parties sont indépendantes,
s'il faut justifier les réponses, ce qui se rend à part (une copie par partie, une feuille
à compléter).

> « Les trois exercices sont indépendants. Toute réponse doit être justifiée. »

### EX3 — Barème par les clés, pas à la main

Les points de chaque exercice sont donnés dans la source, à côté de son identifiant, et non
dans le texte. Le total est calculé ; la relecture vérifie que c'est celui que l'on voulait.
Rien n'oblige à noter sur 20.

### EX4 — Parties indépendantes, et le dire

Une question ratée ne bloque pas la suite. Les exercices ou les parties sont indépendants
autant que possible, et le sujet le dit. Quand une question se sert d'une réponse
précédente, l'énoncé donne cette réponse, ou la fait admettre.

> Avant : « Étudier la monotonie de $(u_n)$. En déduire, avec la question 1, que la suite
> converge. »
>
> Après : « Montrer que $(u_n)$ est décroissante. En déduire, avec la question 1, que la
> suite converge. »
> L'étudiant qui n'a pas su montrer la décroissance peut s'en servir quand même.

### EX5 — Calibrage

Le sujet se termine dans la durée annoncée. Pour le savoir, on le refait en entier, à la
main, sur l'énoncé définitif : cela vérifie aussi les valeurs. Des questions accessibles
viennent tôt, avant un problème long.

Les exercices sont propres à l'examen, différents de ceux du cours. Une reprise d'un TD ou
d'un ancien sujet est une décision pédagogique : elle se signale à la relecture, d'autant
plus que les anciens sujets sont accessibles.

### EX7 — Notations identiques au cours

Un symbole garde le sens qu'il a dans le cours
([C2](communes.md#c2--cohérence-terminologique-et-notationnelle)). Pendant l'épreuve,
l'étudiant ne peut pas vérifier : un symbole qui change de sens est une faute du sujet. Une
notation que le cours n'emploie pas est définie dans l'énoncé.

## Le corrigé

### EX6 — Corrigé et barème détaillé

Chaque question a son corrigé, rédigé selon
[TD10](td.md#td10--un-corrigé-est-rédigé-comme-on-attend-que-létudiant-rédige) : c'est la
copie que l'on aimerait lire. Il n'emploie que ce que l'étudiant connaît le jour de
l'épreuve.

Les points sont répartis entre les questions, pour que deux correcteurs notent de la même
façon. Dans une question qui en vaut plusieurs, les étapes nommées du corrigé montrent ce
qui est attendu.

> Avant : « On a $u_{n+1} - u_n = \frac{2 - u_n^2}{2 u_n} \le 0$, puisque
> $u_n \ge \sqrt{2}$. »
>
> Après : « Soit $n \in \mathbb{N}$. On a
> $u_{n+1} - u_n = \frac{2 - u_n^2}{2 u_n}$. D'après la question 1, $u_n \ge \sqrt{2} > 0$,
> donc $u_n^2 \ge 2$ : le numérateur est négatif ou nul, et le dénominateur strictement
> positif. Ainsi $u_{n+1} \le u_n$ pour tout $n$ : la suite est décroissante. »

---

## Dans la source

L'examen s'écrit dans son propre fichier, `content/exams/AAAA-AAAA/sessionN.qmd`, jamais
dans un chapitre : les exercices y seraient visibles avant l'épreuve.

```markdown
::: {.instructions duration="1 h 30" documents="aucun" calculator="interdite"}
Les trois exercices sont indépendants. Toute réponse doit être justifiée.
:::

::: {#exo:exam-recurrence points="8"}
L'énoncé.

1. La première question.

   :::: {.answer points="3"}
   Son corrigé.
   ::::
:::
```

Les points d'un exercice sont un nombre entier ; ceux d'une question peuvent être décimaux.

**Rien n'est publié par défaut.** L'examen est déclaré dans `content/structure.toml` :
`status = "published"` publie le sujet, une fois l'épreuve passée, et
`solutions = "published"` y ajoute le corrigé. C'est l'auteur qui le décide.

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| exacte, par le moteur | la construction s'arrête sinon | EX1 : aucun renvoi au cours dans le sujet. EX2 : la durée, les documents et la calculatrice sont donnés. EX3 : tous les exercices ont des points, ou aucun. EX6 : quand les corrigés d'un exercice portent des points, tous en portent, et leur somme est celle de l'exercice |
| exacte, par la publication | elle s'arrête sinon | aucune trace d'un examen non publié : fichier, lien, résultat de recherche |
| aucune | un humain ou un agent lit le texte | tout le reste : un résultat du cours utilisé sans être rappelé, EX4, EX5, EX7, la rédaction du corrigé |

Le moteur ne voit pas une question sans corrigé, ni un exercice repris du cours.
