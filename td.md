<!-- LTeX: language=fr-FR -->

# TD et corrigés

Ce qui change pour une feuille de TD et pour les corrigés de ses exercices. Lire d'abord
[`communes.md`](communes.md). Les moyens cités sont ceux de
[`doc-engine`](https://github.com/ocots/doc-engine) ; un cours en LaTeX reste sur la
version 2, et ce qui lui est propre est dans [`latex.md`](latex.md).

**Le lecteur** est un étudiant. Il a la feuille pendant la séance, puis il revient seul
aux exercices et à leurs corrigés, avant l'examen. L'enseignant qui anime la séance lit la
même feuille ; il lui faut surtout retrouver vite la démarche et le résultat.

C'est un guide. Un passage qui s'écarte d'une règle pour une bonne raison reste tel quel,
et la raison est écrite à côté, dans la source.

---

## La feuille

### TD1 — Le cours fait référence

Un TD fait travailler le cours : il en suit les notations, le vocabulaire et les méthodes.
Si le cours résout par l'exponentielle de matrice, le corrigé aussi ; une autre méthode
peut venir ensuite, en remarque. Une divergence entre un énoncé et le cours se signale à
l'auteur, elle ne se corrige pas en silence.

L'exercice est écrit une seule fois, dans un chapitre du cours, et le TD l'inclut :

```markdown
::: {exercise="exo:racine"}
:::
```

### TD12 — Dire ce que la séance fait travailler, et tenir dans l'horaire

La feuille s'ouvre sur quelques lignes d'objectifs : les résultats utilisés et ce que l'on
apprend à en faire. Elle contient ce qui se traite pendant la séance, soit quatre ou cinq
exercices pour 1 h 45, avec des calculs faisables à la main. Le reste va à la fin, dans
« Pour aller plus loin » : des exercices du cours, dans l'ordre où les regarder, avec ce
que chacun apporte.

> Avant : « Ce TD porte sur les suites. »
>
> Après : « Le but de ce TD est de montrer qu'une suite converge en revenant à la
> définition, de montrer qu'une suite diverge, puis d'utiliser le théorème de la limite
> monotone pour une suite définie par récurrence. »

### TD4 — Un objectif par exercice, une mise en jambe, des thèmes équilibrés

Chaque exercice fait travailler une notion ou une méthode que l'on peut nommer ; sinon, il
est à découper ou à retirer. Le premier est accessible à tous. Ensuite, la difficulté n'a
pas à monter régulièrement : mieux vaut alterner les thèmes, pour que la séance les
aborde tous, qu'épuiser le plus facile.

Dans un exercice, en revanche, les questions s'enchaînent : chacune prépare une suivante.
Une question dont rien ne se sert ensuite est à déplacer, ou à justifier.

## Le corrigé

L'étudiant s'en sert comme modèle : ce qu'il y lit est ce qu'il écrira à l'examen.

### TD10 — Un corrigé est rédigé comme on attend que l'étudiant rédige

Il est propre et rigoureux, avec des phrases complètes, et aussi long qu'il le faut :

- **la démarche se voit** : un corrigé en plusieurs temps nomme ses étapes (« *Croissance.* »,
  « *Convergence.* », « *Limite.* ») ;
- **les hypothèses d'un théorème sont vérifiées** avant de l'appliquer, même quand c'est
  court : c'est ce que l'étudiant oublie ;
- **le résultat se voit** : la dernière phrase répond à la question posée, avec la valeur
  finale s'il y en a une.

Il n'est pas un second cours : il ne recopie pas l'énoncé et ne raconte pas ce que
l'exercice ne demande pas. Un contre-exemple ou une autre méthode qui éclaire le résultat
vient après, en une ou deux phrases.

> Avant : « La suite est croissante majorée, donc $\ell = \sqrt{2 + \ell}$ et $\ell = 2$. »
>
> Après : « *Convergence.* La suite est croissante, et majorée par $2$ d'après la
> question 1 : elle converge vers un réel $\ell$. Comme $0 \le u_n \le 2$ pour tout $n$,
> on a $0 \le \ell \le 2$. *Limite.* La fonction $x \mapsto \sqrt{2 + x}$ est continue en
> $\ell$, donc… »

### TD5 — Citer le résultat du cours, ne pas le redémontrer

Le corrigé renvoie au résultat (`@thm:monotone`) et montre qu'il s'applique. Le renvoi
suffit, même si le résultat n'a pas de nom : ne pas lui en inventer un pour l'occasion.
Quand il en a un que tout le monde emploie (« convergence dominée »), l'écrire aide à lire.

### TD11 — La version courte garde la démarche, les étapes-clés et le résultat

Un corrigé peut avoir une version courte, comme une démonstration. Elle sert à celui qui
sait déjà faire et veut retrouver le chemin : l'enseignant en séance, l'étudiant qui
vérifie. Elle suit la même méthode que la version complète, dans le même ordre, et
n'ajoute rien. Un corrigé qui tient déjà en deux ou trois lignes n'en a pas besoin.

| Support | Corrigé |
|---|---|
| cours en PDF | complet |
| site | les deux, au choix du lecteur |
| TD en PDF, avec corrigés | court, ou complet s'il n'y a qu'une version |

Les deux versions s'écrivent dans la réponse, chacune dans son bloc : `{variant="short"}` et
`{variant="full"}`. Il faut le moteur v0.13.0 ou plus ; une version antérieure refuse les deux
versions dans un exercice corrigé.

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| exacte, par le moteur | la construction s'arrête sinon | TD1, seulement ceci : l'exercice d'un TD vient d'un chapitre du cours |
| aucune | un humain ou un agent lit le texte | tout le reste : TD1 pour les notations et les méthodes, TD4, TD5, TD10, TD11, TD12 |

Le moteur fait aussi ce qui demandait des règles dans la version 2 : il numérote les
questions, tire l'énoncé et le corrigé de la même source, et place chaque corrigé après sa
question dans le TD.
