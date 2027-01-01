<!-- LTeX: language=fr-FR -->

# Travaux pratiques

Ce qui vaut pour un TP en machine, énoncé et corrigé. Lire d'abord
[`communes.md`](communes.md). À la différence d'une feuille de TD, un TP écrit ses propres
exercices.

**Le lecteur** est un étudiant devant sa machine, pendant la séance puis seul avec le
notebook. Il lit peu, il essaie : il doit savoir à chaque étape quoi écrire, et si ce qu'il
a écrit est juste.

**Le but** est de relier la théorie et l'expérience numérique. Un TP demande de prévoir,
d'essayer et d'expliquer, pas seulement de programmer.

C'est un guide. Un passage qui s'écarte d'une règle pour une bonne raison reste tel quel,
et la raison est écrite à côté, dans la source.

---

## L'ensemble des TP d'un cours

### TP9 — Répartir les activités sur l'ensemble des TP

On ne peut pas tout faire à chaque séance. Avant d'écrire un TP, l'auteur regarde tous ceux du
cours et décide ce que chacun met en avant, pour varier. Chaque activité du tableau revient au
moins une fois dans le cours ; aucune n'est obligatoire dans un TP donné, et il n'y a pas de
part de temps à respecter. Une activité qui n'a pas de sens pour le sujet est laissée de côté.

| Activité | Question posée à l'étudiant | Exemple |
|---|---|---|
| Calculer à la main | Que doit-on trouver sur un petit cas ? | deux itérations de Newton pour $x^2 = 2$, à partir de $x_0 = 1$ |
| Programmer | Comment l'algorithme marche-t-il ? | écrire la boucle de Newton |
| Faire varier ([TP11](#tp11--faire-varier-les-paramètres-et-expliquer-leur-effet)) | Que change ce paramètre ? | le pas d'une descente de gradient |
| Confronter à la théorie ([TP10](#tp10--confronter-lexpérience-à-la-théorie)) | Observe-t-on ce que dit le cours ? | l'erreur des différences finies selon $h$ |
| Juger un résultat ([TP12](#tp12--juger-un-résultat-avant-de-sen-servir)) | A-t-on convergé, et vers quoi ? | minimum, ou simple point critique ? |
| Interpréter | Que dit ce nombre sur l'application ? | le paramètre ajusté est-il plausible, avec quelle unité ? |
| Utiliser un outil reconnu ([TP13](#tp13--programmer-pour-comprendre-puis-utiliser-un-outil-reconnu)) | Que choisir, et comment lire sa réponse ? | `scipy.optimize`, `Optim.jl` |

La répartition s'écrit dans un tableau, gardé avec les sources des TP. Par exemple, pour un
cours de calcul numérique (● mis en avant, ○ présent) :

| Activité | TP 1 : différences finies | TP 2 : Newton | TP 3 : descente de gradient | TP 4 : ajuster un modèle à des données |
|---|:---:|:---:|:---:|:---:|
| Calculer à la main | ○ | ● | ○ | |
| Programmer | ○ | ● | ● | |
| Faire varier | ● | | ● | ○ |
| Confronter à la théorie | ● | ○ | | |
| Juger un résultat | | ○ | ● | ● |
| Interpréter | | | | ● |
| Utiliser un outil reconnu | | | ○ | ● |

---

## Le contenu d'un TP

### TP1 — Ouvrir par ce que l'on saura faire, et tenir dans la séance

Le TP s'ouvre sur ses objectifs, deux ou trois, et sa durée. Les objectifs disent ce que ce TP
met en avant ([TP9](#tp9--répartir-les-activités-sur-lensemble-des-tp)). L'essentiel se termine dans le
temps annoncé, y compris pour un étudiant qui code lentement ; ce qui déborde va dans le
dernier exercice ou dans « Pour aller plus loin », et le texte dit que cela peut se faire
après la séance.

> « À la fin de ce TP, vous savez calculer en machine le rang $N$ de la définition, et le
> contrôler par un calcul à la main. Durée : 45 minutes. »
>
> « Ce TP met l'accent sur l'analyse : vous programmez peu, et vous expliquez les courbes
> obtenues. »

### TP2 — Le papier et le crayon servent à prévoir et à analyser

Une question « Sur feuille » précède le code quand elle donne la formule à programmer, les
valeurs qui serviront à le contrôler ou le comportement attendu. Une autre peut le suivre, pour
expliquer ce que l'on observe : l'analyse en fait partie. Sa réponse sert dans le TP ; sinon,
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
comprend : une valeur trouvée sur feuille, un cas où la solution exacte est connue. Un autre
test prend un cas quelconque, où aucun terme ne s'annule : sinon, une fonction fausse peut
passer. Quand la réponse est approchée, la tolérance est choisie d'après l'erreur attendue,
et le texte le dit.

> ```python
> assert rang(1) == 2
> assert rang(1/2) == 7
> ```

### TP6 — Un résultat affiché appelle une question

Une figure ou un tableau de nombres est suivi, ou précédé, d'une question précise : quoi
regarder, et pourquoi c'est ainsi. C'est là que le TP rejoint le cours.
Les courbes d'une même figure se distinguent par leur style autant que par leur couleur, et
chacune a sa légende ([ILL6](illustrations.md#ill6--des-courbes-que-chacun-distingue)).

> Avant : « Vérifier numériquement que les termes croissent vers $2$. »
>
> Après : « Par combien l'écart $2 - u_n$ est-il divisé à chaque pas ? L'expliquer à partir
> de la relation de récurrence. »

### TP10 — Confronter l'expérience à la théorie

L'étudiant écrit d'abord ce que le cours prévoit : une pente, une vitesse de convergence, une
plus petite erreur possible. Il fait ensuite l'expérience, puis explique l'accord ou l'écart.

> Dérivée de $\sin$ en $1$ par $\frac{\sin(1+h) - \sin(1)}{h}$.
>
> Avant : « Tracer l'erreur en fonction de $h$. »
>
> Après : « **Sur feuille.** L'erreur d'approximation est de l'ordre de $h$, l'erreur d'arrondi
> de l'ordre de $\frac{10^{-16}}{h}$. Pour quel $h$ leur somme est-elle la plus petite ?
> **En machine.** Tracer l'erreur en échelle logarithmique pour $h = 10^{-1}, \dots, 10^{-15}$.
> Retrouver les deux pentes et le meilleur $h$. »
>
> | $h$ | $10^{-2}$ | $10^{-5}$ | $10^{-8}$ | $10^{-11}$ | $10^{-14}$ |
> |---|---|---|---|---|---|
> | erreur | $4 \cdot 10^{-3}$ | $4 \cdot 10^{-6}$ | $1 \cdot 10^{-8}$ | $1 \cdot 10^{-6}$ | $4 \cdot 10^{-3}$ |

### TP11 — Faire varier les paramètres, et expliquer leur effet

Quand un algorithme a des options (pas, tolérance, nombre de points, point de départ),
l'étudiant en change une à la fois, compare, et dit laquelle il garde et pourquoi. Quelques
valeurs bien choisies suffisent, dont une qui échoue.

> Descente de gradient sur $f(x) = x^4 - 2x^2$, à partir de $x_0 = 0{,}5$, arrêtée quand
> $|f'(x)| \leq 10^{-8}$. « Expliquer les trois lignes. Que vaut $f''(1)$, et quel pas ne faut-il
> pas dépasser ? »
>
> | Pas | Itérations | Résultat |
> |---|---|---|
> | $0{,}01$ | $252$ | $1$ |
> | $0{,}1$ | $15$ | $1$ |
> | $0{,}3$ | jamais arrêtée | oscille autour de $1$ |

### TP12 — Juger un résultat avant de s'en servir

Un programme qui s'arrête n'a pas forcément trouvé la solution. L'étudiant apprend à dire ce
qu'il a obtenu, et sur quoi il s'appuie :

- **Pourquoi le calcul s'est-il arrêté ?** Critère atteint, ou nombre maximal d'itérations ?
- **A-t-on convergé ?** Le critère mesure-t-il l'erreur, ou seulement de petits déplacements ?
- **Vers quoi ?** La solution, ou l'approximation d'un point critique ? Qu'est-ce qui permet de
  conclure : la convexité, la dérivée seconde, un autre point de départ ?

> Avec la même fonction, `minimize(f, 0)` de `scipy.optimize` répond `success: True` et $x = 0$,
> sans une seule itération. « La dérivée est nulle en $0$. Est-ce un minimum ? Recommencer à
> partir de $0{,}5$, puis de $-0{,}5$, et conclure. »

### TP13 — Programmer pour comprendre, puis utiliser un outil reconnu

L'étudiant programme lui-même ce qu'il doit comprendre, dans une version simple. Il apprend
aussi à se servir des outils que l'on emploie en stage ou en entreprise : les choisir, régler
leurs options, lire leur message d'arrêt. Le mieux est souvent de faire les deux, puis de
comparer. Un cours nomme les outils à connaître dans son domaine.

| On programme | Pour comprendre | Puis on utilise |
|---|---|---|
| des différences finies | les deux erreurs | la différentiation automatique : `ForwardDiff.jl`, JAX |
| la méthode de Newton | la convergence, le point de départ | `NonlinearSolve.jl`, `scipy.optimize.root` |
| une descente de gradient | le pas, l'arrêt | `Optim.jl`, `scipy.optimize.minimize` |
| la méthode d'Euler | l'ordre, la stabilité | `OrdinaryDiffEqTsit5`, `scipy.integrate.solve_ivp` |

> « Comparer votre descente à `minimize` : même point, combien d'itérations ? Quel problème
> l'outil résout-il que votre programme ne résout pas ? »

### TP7 — Le corrigé donne le code et ce qu'il fallait comprendre

Le code du corrigé garde la signature de l'énoncé, reste simple, et ressemble à ce qu'un
étudiant peut écrire. Une phrase dit l'idée quand le code ne la montre pas. Les questions
sur feuille et les questions d'interprétation ont une réponse rédigée, selon
[TD10](td.md#td10--un-corrigé-est-rédigé-comme-on-attend-que-létudiant-rédige).

### TP8 — Le TP donne le même résultat sur toute machine

Le notebook s'exécute de haut en bas, sans manipulation cachée. Les versions des paquets
sont figées dans le dossier du TP, et la graine est fixée dès qu'il y a de l'aléatoire. Un
calcul long annonce sa durée.

### TP14 — Le sujet commence par la mise en place, et le notebook reste facultatif

Le sujet s'ouvre, sur le site comme dans le notebook, sur les étapes à suivre : installer,
télécharger le dossier du TP, charger l'environnement. Le notebook est fourni sans être imposé :
les cellules, copiées dans l'ordre dans un script, marchent aussi, tests compris. Aucune
commande n'est donc propre au notebook, comme `%pip`. L'aide commune à tous les TP est sur une
page du site, que le sujet cite sans la recopier.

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
| aucune | un humain ou un agent lit le texte | TP1 à TP4, TP6, TP7, TP9 à TP14 |

Le moteur ne voit pas une fonction sans test, du code dans une question numérotée, ni une
graine oubliée.
