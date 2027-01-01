<!-- LTeX: language=fr-FR -->

# Polycopié

Ce qui change pour le texte du cours, chapitre par chapitre : où vont les hypothèses, ce qui
relie les énoncés, ce qu'est une remarque. Lire d'abord [`communes.md`](communes.md). Les
moyens cités sont ceux de [`doc-engine`](https://github.com/ocots/doc-engine) ; un cours en
LaTeX reste sur la version 2, et ce qui lui est propre est dans
[`latex.md`](latex.md#polycopié).

**Le lecteur** est un étudiant qui lit seul. La première fois, il suit le texte dans l'ordre.
Ensuite il revient par un renvoi, l'index ou une recherche, et il tombe sur un énoncé sans
avoir lu ce qui précède.

C'est un guide. Un passage qui s'écarte d'une règle pour une bonne raison reste tel quel, et
la raison est écrite à côté, dans la source.

Dans cette page, une **boîte** est un bloc que le moteur encadre ou numérote : définition,
énoncé, exemple, remarque, exercice. Un cours n'est pas une suite de boîtes : le texte dit
pourquoi chacune arrive et ce qu'on en fait. Pour relire un chapitre sur ce point, voir
[la méthode](methode.md#une-relecture-de-jugement-commence-par-une-liste).

---

## Les énoncés

### P1 — Placement des hypothèses

Un résultat cité de loin redit ses hypothèses, car le lecteur y arrive par un renvoi. Ce qui
décide est cet usage, plus que le type de l'énoncé :

| Énoncé | Ses hypothèses |
|---|---|
| théorème, lemme | dedans : on les écrit pour les citer |
| proposition | dedans si elle ouvre un cadre nouveau, dehors si elle prolonge le texte |
| corollaire | dedans s'il est cité ailleurs, dehors s'il se lit à la suite de son théorème |
| définition | dehors, dans la phrase qui précède : la boîte ne garde que la condition qui définit |

Une définition que l'on viendra lire seule, après une longue digression par exemple, garde
aussi ses hypothèses.

> Avant : « La suite converge vers sa borne supérieure. »
>
> Après : « Soit $(u_n)$ une suite réelle croissante et majorée. Alors $(u_n)$ converge vers
> la borne supérieure de l'ensemble de ses termes. »

Redire dans l'énoncé ce que le début de la section a déjà posé est donc voulu. À l'inverse, un
argument qui ne sert qu'une fois n'a pas besoin d'être un lemme : il reste une étape de la
preuve.

### P9 — Renvoyer à un résultat plutôt que le redonner

Un cas particulier d'un résultat déjà écrit se cite et s'applique ; il ne se redémontre pas.
Une définition ou une figure déjà donnée ne se recopie pas non plus.

> Avant : « La suite $(u_n)$ est décroissante et minorée. Posons $\ell = \inf u_n$ et montrons
> que $u_n \to \ell$. Soit $\varepsilon > 0$… »
>
> Après : « La suite $(-u_n)$ est croissante et majorée ; d'après le `@thm:monotone`, elle
> converge, et $(u_n)$ aussi. »

Deux boîtes qui portent le même titre sont le signe à chercher. Reprendre un résultat reste
juste si le texte dit pourquoi il revient : une version plus générale, une autre preuve.

## Entre les boîtes

### P2 — Pas de blocs isolés ou enchaînés sans texte

Entre deux boîtes, il y a au moins une phrase. Une preuve ou un corrigé suit son énoncé et ne
compte pas. Trois suites de boîtes s'en passent :

- les exercices d'un même groupe ([EXO3](exercices.md#exo3--rien-entre-les-exercices-dun-groupe)) ;
- une remarque, qui suit directement ce qu'elle commente ; après elle, le texte reprend ;
- des exemples présentés ensemble par une phrase, qui dit ce que la série montre (`WRI6`).

> Avant : la définition d'une suite convergente, puis celle d'une suite bornée.
>
> Après : entre les deux, « La convergence entraîne une première information, globale cette
> fois, sur la suite : elle ne peut pas partir à l'infini. »

Le moteur accepte ces trois suites depuis sa version v0.13.0 ; avant elle, il avertit pour
des exemples présentés ensemble.

### P3 — Une phrase d'amorce motivée avant chaque boîte

La phrase qui amène une boîte répond à l'une de ces questions : à quoi sert le résultat, que
donne-t-il exactement, d'où vient-il, à quoi se rattache-t-il, que va-t-on en faire ? Pour le
vérifier, on retire l'annonce et l'on regarde s'il reste une information.

> Avant : « Nous avons le théorème suivant. »
>
> Après : « Pour montrer qu'une suite converge, il fallait jusqu'ici connaître sa limite. Le
> théorème suivant s'en passe. »

L'amorce est une phrase complète : elle ne se termine pas dans la boîte (« On appelle alors »,
puis la définition). Un exercice placé au fil du texte a aussi la sienne
([EXO1](exercices.md#exo1--au-fil-du-texte-un-exercice-court-sur-ce-qui-vient-dêtre-vu)).

### P4 — Un résultat qui n'est pas exploité n'a pas été posé

Après un énoncé et sa preuve, le texte s'en sert : une phrase qui dit ce qu'il apporte, un
exemple, un contre-exemple qui montre qu'une hypothèse est nécessaire, une figure, ou le
résultat suivant qui s'appuie dessus. Une remarque ne suffit pas, puisqu'on peut la sauter
([P5](#p5--une-remarque-est-un-aparté-que-lon-peut-sauter)).

> Avant : « Toute suite convergente est bornée. », puis la section suivante.
>
> Après : « La réciproque est fausse : la suite $((-1)^n)$ est bornée et ne converge pas. »

Une seule phrase peut tirer parti d'un résultat et amener le suivant. Si rien ne se sert d'un
énoncé, il est peut-être à sa place dans un exercice, ou de trop. Une section qui finit sur une
boîte est à regarder ; ce n'est pas toujours une faute.

## Les remarques et les exemples

### P5 — Une remarque est un aparté que l'on peut sauter

Elle regarde ailleurs : un lien avec un autre cadre, un point d'histoire, une mise en garde.
Pour le vérifier, on la retire : si la suite devient plus difficile à comprendre, ce n'était
pas une remarque.

| Ce que dit la boîte | Où cela va |
|---|---|
| un fait qui sert plus loin | une proposition ou un corollaire |
| une idée à retenir, une précision, une convention d'écriture | le texte |
| un cas concret | un exemple ([P6](#p6--un-cas-concret-est-un-exemple)) |
| le rappel d'une notion supposée connue, une adresse | une note de bas de page |
| un lien, un point d'histoire, une mise en garde | une remarque |

La note dépanne celui à qui un rappel manque ; la remarque propose à tous d'aller voir plus
loin.

À partir de deux remarques d'affilée (`CRS2`), on relit chacune avec cette table. Au-delà de
trois, le moteur avertit : souvent, le sujet mérite un paragraphe à lui. Si elles sont vraiment
indépendantes et facultatives, elles restent, et la raison est écrite dans la source.

### P6 — Un cas concret est un exemple

Un résultat appliqué à des objets précis est un exemple, pas une remarque ni une proposition.
Un contre-exemple aussi. Une phrase, placée avant, dit ce qu'il montre.

> Avant : une remarque, « Pour $u_n = (-1)^n$, la suite est majorée mais ne converge pas. »
>
> Après : « Aucune des deux hypothèses ne peut être retirée. », puis l'exemple de la suite
> $((-1)^n)$, majorée et non croissante.

Un exemple aide à comprendre l'énoncé : le sauter a un coût. Un contre-exemple qui parle d'un
autre cadre (« dans $\mathbb{Q}$, ce n'est plus vrai ») peut, lui, rester une remarque.

## L'ensemble

### P7 — Ouverture de chapitre et de section

**Un chapitre s'ouvre sur une introduction.** Elle s'adresse à un lecteur qui n'en a encore
rien lu : ce que l'on cherche à faire et pourquoi, les notions qu'il faudra, dans quel ordre,
et ce que le chapitre établit.

> Avant : « Dans ce chapitre, nous étudions les suites. »
>
> Après : « Une méthode numérique donne une valeur approchée, puis une autre, puis une autre.
> S'approchent-elles de la solution ? Nous donnons un sens précis à cette question, puis un
> moyen d'y répondre sans connaître la solution. »

**Une section n'a pas d'ouverture obligatoire.** Une phrase qui dit ce qu'elle apporte est
utile dès qu'elle compte plus de deux ou trois boîtes. Les objets et les hypothèses se posent
selon ce qui les partage :

| Le cadre | Où le poser |
|---|---|
| sert à un seul résultat | dans l'énoncé |
| sert à plusieurs résultats de la section | une fois, au début de la section : « Dans cette section, $(u_n)$ désigne une suite réelle. » |
| est donné par la page de notations | nulle part ailleurs |

Il en va de même dans une preuve : une hypothèse qui sert à plusieurs étapes se pose une fois,
avant elles. Un résultat cité de loin, lui, redit ses hypothèses
([P1](#p1--placement-des-hypothèses)).

> **Pas encore possible.** Quand un cadre est long et que plusieurs énoncés y renvoient, le
> LaTeX a un bloc d'hypothèses numérotées ; le moteur n'en a pas. D'ici là, chaque énoncé cité
> de loin redit les siennes.

### P13 — Figures

Le texte annonce la figure et y renvoie avant qu'elle n'apparaisse. Sa légende est courte et
dit ce que l'on voit.

> Avant : « Voici le graphe. »
>
> Après : « À partir d'un certain rang, tous les termes restent dans la bande de la
> `@fig:bande`. »

Une figure peut tenir lieu d'exploitation d'un résultat
([P4](#p4--un-résultat-qui-nest-pas-exploité-na-pas-été-posé)). Quand en faire une, et ce
qu'elle doit montrer : [`illustrations.md`](illustrations.md).

### P14 — Structure du polycopié

Le moteur compose le livre : la page de titre et sa notice, la table des matières, la page de
notations, les chapitres, les annexes, la bibliographie et l'index. L'auteur fournit ce qu'il y
met :

| Fichier | Ce qu'il donne |
|---|---|
| `content/metadata.toml` | le titre, les auteurs ; dans `about`, d'où vient le cours et qui y a contribué |
| `content/structure.toml` | l'ordre des chapitres, et les parties s'il y en a |
| `content/notations.toml` | les notations et leur description ([C3](communes.md#c3--des-macros-pour-les-notations-et-une-page-qui-les-réunit)) |
| `content/references.bib` | la bibliographie |

Dans le texte, il marque aussi les termes de l'index ([P15](#p15--index)). Des parties ne
sont utiles que si les chapitres forment des groupes que l'on sait nommer.

### P15 — Index

Un lecteur ouvre l'index pour retrouver où un mot est défini. Chaque entrée mène à une
définition, ou à un endroit où le mot sert vraiment, et on y trouve les mots que l'on
chercherait.

- **Un terme défini a une entrée, là où il est défini.** Tout terme défini par une boîte ou
  mis en gras dans le texte est marqué `[suite convergente]{.idxdef entry="Suite convergente"}`.
  Là où il sert ensuite, `.idx` suffit.
- **On y met les mots que le lecteur chercherait**, synonymes compris
  (`synonyms="valeur d'adhérence, point d'accumulation"`), et pas tous les mots du cours.
- **La forme d'une entrée.** Au singulier, le nom d'abord (« Suite convergente », et non
  « Convergente, suite »), avec une sous-entrée quand plusieurs termes partagent un nom :
  `entry="Suite!bornée"`.
- **Un théorème qui porte un nom a son entrée** : « Théorème de Bolzano–Weierstrass ».
- **Un mot qui sert pour plusieurs notions est toujours précisé**, dans l'index comme dans le
  texte ([C2](communes.md#c2--cohérence-terminologique-et-notationnelle)). La précision est
  une sous-entrée ; un mot défini deux fois sous la même entrée laisse le lecteur sans savoir
  laquelle suivre.

> Avant : deux définitions sous la même entrée, « Extrémale », dans deux chapitres. Le
> lecteur ne sait pas laquelle suivre.
>
> Après : « Extrémale » pour le cas général, et une autre pour l'état final libre :
> `[extrémale]{.idxdef entry="Extrémale!à état final libre"}`.

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| signalée, par le moteur | un avertissement, la construction continue | P2 : deux boîtes sans texte entre elles ; P5, seulement ceci : plus de trois remarques d'affilée ; P15, seulement ceci : une entrée utilisée et jamais définie, une entrée définie à plusieurs endroits, deux entrées presque identiques (casse, accents, pluriel, clé de tri), un chapitre sans aucune marque |
| aucune | un humain ou un agent lit le texte | tout le reste : P1, P3, P4, P6, P7, P9, P13, P14, le contenu des remarques (P5), et dans P15 les mots à indexer, leur forme et la précision d'un mot à plusieurs sens |

Une phrase entre deux boîtes suffit à faire taire l'avertissement de P2 ; elle ne suffit pas à
P3.

Le moteur fait aussi ce qui demandait des règles dans la version 2 : il place la table du
chapitre à son début, met les annexes et l'index à leur place, et compose la page de notations.
