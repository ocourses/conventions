<!-- LTeX: language=fr-FR -->

# Exercices du cours

Ce qui vaut pour les exercices écrits dans un chapitre, au fil du texte ou à la fin. Lire
d'abord [`communes.md`](communes.md). Leur corrigé suit
[TD10](td.md#td10--un-corrigé-est-rédigé-comme-on-attend-que-létudiant-rédige) et
[TD5](td.md#td5--citer-le-résultat-du-cours-ne-pas-le-redémontrer), et la feuille de TD, qui
en reprend une partie, a sa page : [`td.md`](td.md).

**Le lecteur** est un étudiant qui travaille seul, souvent avant l'examen. Il choisit ce
qu'il fait : il doit voir ce que chaque exercice lui apprend, et ce qu'il peut sauter.

C'est un guide. Un passage qui s'écarte d'une règle pour une bonne raison reste tel quel,
et la raison est écrite à côté, dans la source.

---

### EXO1 — Au fil du texte, un exercice court sur ce qui vient d'être vu

Il applique la notion ou le résultat qui précède, en quelques lignes, pour que l'étudiant
s'assure d'avoir compris avant de continuer. Une phrase l'amène et dit ce qu'il fait
travailler, comme pour les autres boîtes
([P3](poly.md#p3--une-phrase-damorce-motivée-avant-chaque-boîte)). Un exercice qui demande
plusieurs étapes va à la fin du chapitre.

> « Pour s'approprier les quantificateurs, le plus simple est de chercher $N$ sur un cas où
> tout se calcule. »

### EXO2 — À la fin du chapitre, un groupe par objectif, annoncé en une phrase

Les exercices sont groupés par ce qu'ils apprennent à faire, dans l'ordre du chapitre. Une
phrase ouvre chaque groupe : ce que l'on y travaille, et le résultat du cours qui sert.
Quand le chapitre a beaucoup d'exercices, chaque groupe a aussi un titre, qui nomme un
savoir-faire (« Écrire l'équation adjointe et le gradient ») plutôt qu'un thème
(« Équation adjointe »).

> Avant : « Les exercices suivent l'ordre du chapitre. »
>
> Après : « Ces deux exercices font travailler la définition de la convergence : le premier
> pour montrer qu'une suite converge, le second pour montrer qu'une suite diverge. »

### EXO3 — Rien entre les exercices d'un groupe

La phrase du groupe suffit ; un commentaire entre deux exercices serait perdu pour celui
qui n'en fait qu'un, et pour le TD qui n'en reprend qu'un. Ce qu'il faut savoir pour
chercher va dans l'énoncé, ce que l'exercice a de particulier va dans son titre, et ce qu'il
apprend une fois résolu va à la fin du corrigé.

> Avant, entre deux exercices : « Le coût peut dépendre du temps, par exemple par un facteur
> d'actualisation. »
>
> Après, le titre de l'exercice :
>
> ```markdown
> ::: {#exo:cout-actualise}
> ### Un coût qui dépend du temps : l'actualisation
> ```

### EXO4 — Du plus direct au plus long, pour que l'on puisse sauter

Un groupe commence par une application directe, continue par des exercices guidés, et finit
s'il y a lieu par un problème complet. Plusieurs exercices du même type au début d'un groupe
sont utiles : l'étudiant s'arrête quand il sait faire. Le début de la section le dit, une
fois pour toutes. Le niveau n'est pas affiché : la place dans le groupe l'indique déjà.

> « Les exercices sont regroupés par objectif ; si les premiers d'un groupe sont réussis
> sans difficulté, on peut passer au groupe suivant. »

### EXO5 — Tous les exercices ont un corrigé

L'étudiant qui travaille seul n'a rien d'autre pour savoir s'il a bon. Un exercice dont le
corrigé n'est pas prêt attend pour entrer dans le cours.

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| aucune | un humain ou un agent lit le texte | EXO1 à EXO5 |

Le moteur signale deux boîtes qui se suivent sans texte ; il laisse passer deux exercices
qui se suivent, ce que demande EXO3. Il ne voit pas une phrase d'objectif qui manque, un
commentaire entre deux exercices, ni un exercice sans corrigé.
