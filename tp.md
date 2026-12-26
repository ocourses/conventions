<!-- LTeX: language=fr-FR -->

# Travaux pratiques

Ce qui vaut pour un TP en machine, énoncé et corrigé. Lire d'abord
[`communes.md`](communes.md). À la différence d'une feuille de TD, un TP écrit ses propres
exercices.

**Le lecteur** est un étudiant devant sa machine, pendant la séance puis seul avec le
notebook. Il lit peu, il essaie : il doit savoir à chaque étape quoi écrire, et si ce qu'il
a écrit est juste.

C'est un guide. Un passage qui s'écarte d'une règle pour une bonne raison reste tel quel,
et la raison est écrite à côté, dans la source.

---

### TP1 — Ouvrir par ce que l'on saura faire, et tenir dans la séance

Le TP s'ouvre sur ses objectifs, deux ou trois, et sa durée. L'essentiel se termine dans le
temps annoncé, y compris pour un étudiant qui code lentement ; ce qui déborde va dans le
dernier exercice ou dans « Pour aller plus loin », et le texte dit que cela peut se faire
après la séance.

> « À la fin de ce TP, vous savez calculer en machine le rang $N$ de la définition, et le
> contrôler par un calcul à la main. Durée : 45 minutes. »

### TP2 — Le calcul d'abord sur feuille, quand il guide le code

Une question « Sur feuille » précède le code quand elle donne la formule à programmer ou les
valeurs qui serviront à le contrôler. Sa réponse est utilisée dans la suite du TP : sinon,
elle a sa place dans un TD.

> « **Sur feuille.** Trouver $N$ pour $\varepsilon = 1$, $\frac{1}{2}$ et $\frac{1}{4}$. »
> Le test de la fonction reprend ces trois valeurs.

### TP3 — L'étudiant écrit ce qui est l'objet du TP ; le reste est donné

L'affichage, la lecture de données ou un solveur qui n'est pas le sujet sont fournis, avec
une phrase sur leur usage et un exemple d'appel. Ce qui reste à écrire est court : quelques
lignes par fonction.

### TP4 — Une fonction à compléter dit exactement ce qu'elle renvoie

Sa signature est donnée, avec une documentation qui dit ce que sont les arguments et la
valeur renvoyée, et comment les indices du code correspondent à ceux du cours quand ils
diffèrent. L'endroit à remplir est marqué `# à compléter`.

> Avant : « Écrire une fonction qui calcule le rang. »
>
> Après :
>
> ```python
> def rang(eps):
>     """Le plus petit entier n >= 0 tel que |u(n) - 2| <= eps, pour eps > 0."""
>     # à compléter
>     return None
> ```

### TP5 — Un test suit chaque fonction à compléter

L'étudiant sait tout de suite s'il peut continuer. Le test porte sur des cas que l'on
comprend : une valeur trouvée sur feuille, un cas où la solution exacte est connue. Quand
la réponse est approchée, la tolérance est choisie d'après l'erreur attendue, et le texte
le dit.

> ```python
> assert rang(1) == 2
> assert rang(1/2) == 7
> ```

### TP6 — Un résultat affiché appelle une question

Une figure ou un tableau de nombres est suivi, ou précédé, d'une question précise : quoi
regarder, et pourquoi c'est ainsi. C'est là que le TP rejoint le cours.

> Avant : « Vérifier numériquement que les termes croissent vers $2$. »
>
> Après : « Par combien l'écart $2 - u_n$ est-il divisé à chaque pas ? L'expliquer à partir
> de la relation de récurrence. »

### TP7 — Le corrigé donne le code et ce qu'il fallait comprendre

Le code du corrigé garde la signature de l'énoncé, reste simple, et ressemble à ce qu'un
étudiant peut écrire. Une phrase dit l'idée quand le code ne la montre pas. Les questions
sur feuille et les questions d'interprétation ont une réponse rédigée, selon
[TD10](td.md#td10--un-corrigé-est-rédigé-comme-on-attend-que-létudiant-rédige).

### TP8 — Le TP donne le même résultat sur toute machine

Le notebook s'exécute de haut en bas, sans manipulation cachée. Les versions des paquets
sont figées dans le dossier du TP, et la graine est fixée dès qu'il y a de l'aléatoire. Un
calcul long annonce sa durée.

---

## Dans la source

Deux points viennent du moteur (`doc-engine`) :

- **Une fonction à compléter est un exercice à elle seule.** Du code placé dans une question
  numérotée devient du texte dans le notebook : l'étudiant ne pourrait pas l'exécuter.
- **Le test se place après le corrigé, dans le même exercice.** Le corrigé est exécuté, puis
  masqué dans l'édition des étudiants ; placé avant, le test porterait sur la fonction vide
  et arrêterait la construction.

```markdown
::: {#exo:tp1-rang}
L'énoncé, puis la fonction à compléter.

:::: answer
Le corrigé.
::::

Le test.

:::
```

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| exacte | la construction du site s'arrête | TP5 et TP8, en partie : une cellule en erreur, dont un test que le corrigé ne passe pas |
| aucune | un humain ou un agent lit le texte | TP1 à TP4, TP6, TP7 |

Le moteur ne voit pas une fonction sans test, du code dans une question numérotée, ni une
graine oubliée.
