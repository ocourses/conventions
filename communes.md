<!-- LTeX: language=fr-FR -->

# Règles communes à tous les supports

Ce qui vaut partout : dans un chapitre, une feuille de TD, un TP, un sujet d'examen, un
transparent, une activité. À lire d'abord, avant la page du support sur lequel on travaille.

La façon d'écrire est décrite dans
[`writing.md`](https://github.com/ocots/agent-rules/blob/main/writing.md) et
[`writing-course.md`](https://github.com/ocots/agent-rules/blob/main/writing-course.md)
(`ocots/agent-rules`) : le fil, les énoncés, les démonstrations, les exemples. Cette page ne
les recopie pas ; elle dit ce qu'elles donnent dans un cours en français. Les moyens cités
sont ceux de [`doc-engine`](https://github.com/ocots/doc-engine) ; un cours en LaTeX reste
sur la version 2, et ce qui lui est propre est dans [`latex.md`](latex.md#règles-communes).

**Le lecteur** est un étudiant qui passe d'un support à l'autre : le chapitre, puis le TD,
puis le sujet d'examen. Il doit y retrouver les mêmes mots, les mêmes notations et la même
façon de lui parler.

C'est un guide. Un passage qui s'écarte d'une règle pour une bonne raison reste tel quel,
et la raison est écrite à côté, dans la source.

---

## La langue

### C1 — Langue et registre

Le cours est écrit en phrases complètes, dans une seule langue ; les commentaires de la
source aussi. Une abréviation que l'on n'écrirait pas dans un livre (« càd », « ssi »,
« pr ») s'écrit en toutes lettres.

« Nous » et « on » n'ont pas le même rôle (`WRI2`). **Nous** guide le lecteur : il annonce,
relie, renvoie. **On** raisonne et calcule. Pour choisir, se demander si la phrase pourrait
figurer dans une préface : si oui, c'est « nous » ; si c'est une étape d'un raisonnement,
c'est « on ».

> Avant : « On verra au chapitre suivant que cette hypothèse est nécessaire. Nous posons
> $\varepsilon = 1$. »
>
> Après : « Nous verrons au chapitre suivant que cette hypothèse est nécessaire. On pose
> $\varepsilon = 1$. »

Ce que l'étudiant doit faire se dit à l'infinitif, dans un exercice, un TP, un sujet ou sur
un transparent.

> Avant : « Montrez que la suite converge. » ou « On montrera que la suite converge. »
>
> Après : « Montrer que la suite converge. »

### C4 — Typographie

Le texte est tapé avec la typographie de sa langue, parce que le site l'affiche tel qu'il
est écrit. En français :

- une espace ordinaire avant « : », « ; », « ! » et « ? » ;
- les guillemets « … », tapés directement : les guillemets droits deviennent des guillemets
  anglais.

> Avant : `La réciproque est fausse: la suite est "bornée" et ne converge pas.`
>
> Après : `La réciproque est fausse : la suite est « bornée » et ne converge pas.`

L'oubli d'une espace ne se voit pas forcément dans le PDF, où LaTeX peut la rétablir : c'est
sur le site qu'il faut regarder.

Un mot que le cours définit est marqué là où il est défini, et nulle part ailleurs. La
marque le met en valeur et le range dans l'index :

```markdown
Une suite est [croissante]{.idxdef entry="Suite croissante"} si…
```

## Les mots et les notations

### C2 — Cohérence terminologique et notationnelle

Une notion garde le même mot et la même notation dans tout le cours (`WRI3`). Un second mot
fait chercher une seconde notion.

Quand deux formes se font concurrence :

1. **Se demander si elles disent la même chose.** Souvent, non. En automatique, un point
   d'équilibre est celui du système sans contrôle, un point de fonctionnement tient compte
   du contrôle : on garde les deux mots, et le cours dit ce qui les distingue.
2. **Si elles disent la même chose, l'auteur choisit.** Compter les occurrences montre ce
   qu'un changement coûte, pas quelle forme est la bonne.
3. **Appliquer le choix partout** : chapitres, TD, TP, examens, annales, transparents,
   activités. Le cours fait référence (`CRS7`), et les autres supports le suivent.
4. **Écrire la décision** dans les rapports du dépôt de cours, sinon la question reviendra
   ([`README.md`](README.md)).

**Un mot qui sert pour plusieurs notions est toujours précisé**, dans le texte comme dans
l'index ([P15](poly.md#p15--index)). Le contexte le dit souvent déjà ; il suffit de l'écrire.

> « Solution » sert pour beaucoup de choses : on écrit « solution d'un problème
> d'optimisation », « solution d'un système d'équations linéaires ».

Les noms propres suivent la même règle : on écrit Lyapunov et Pontryagin, et non Liapounov
ou Pontriaguine. Pour Tchebychev, chaque cours choisit.

**Une exception compte plus que la règle** : là où le cours compare deux notions, il lui faut
deux notations. Le passage qui explique que $f'(x)$ est un nombre et $\mathrm{d}f(x)$ une
application linéaire emploie les deux, même si le reste du cours n'en garde qu'une. Un
commentaire le dit dans la source, pour que personne ne le « corrige ».

**Un signe ajouté à un symbole garde le même sens dans tout le cours.** Un indice, une barre, un
chapeau ou un exposant se lit alors sans définition nouvelle. Avant d'en ajouter un, se demander
ce qu'il dit :

- **Ce qui ne varie pas ne s'écrit pas.** Un paramètre fixé par l'hypothèse est nommé une fois,
  dans la définition. Il revient dans la notation là où il varie.
- **Un signe qui ne distingue rien se retire.** Le chapeau de $\hat{J}(u) = J(u, x(u))$ sert tant
  que $J(u, x)$ sert aussi ; ensuite, $J(u)$ suffit.
- **Une dépendance ne s'écrit que si elle est vraie.** $p_u$ veut dire que $p$ se calcule à partir
  de $u$. Un multiplicateur dont on affirme seulement l'existence se note $p$.
- **L'énoncé porte l'indice, la formule s'en passe** : « soient $x = x_u$ et $p = p_u$ », puis
  $H(t, x, p, u)$.

> Avant : $\mathcal{U}_{x_0, t_f}$ dans trente énoncés où $x_0$ et $t_f$ sont fixés.
>
> Après : $\mathcal{U}$, et la définition dit que l'ensemble dépend de $x_0$ et de $t_f$. Là où
> $x_0$ varie, on écrit « $u$ est admissible pour $x_0$ ».

Le cours écrit ces choix, avec leur raison, dans une page de son dépôt, comme
`docs/notations.md`.

### C3 — Des macros pour les notations, et une page qui les réunit

Une notation qui a une macro s'écrit avec elle : `\abs{u_n - \ell}`, et non
`|u_n - \ell|`. Le jour où la notation change, elle change partout.

Les macros du cours sont dans `content/macros.tex`, qui sert au PDF et au site. Avant d'en
employer une, vérifier qu'elle existe ; s'il en manque une, l'ajouter dans ce fichier plutôt
que dans un chapitre. Un TP les emploie comme un chapitre : le moteur les développe dans les
carnets.

Une notation propre au cours est aussi décrite dans `content/notations.toml`, d'où le moteur
tire la page des notations. C'est là que l'étudiant la cherche ; le texte ne la redéfinit pas
à chaque chapitre.

## Les renvois et les listes

### C5 — Labels et renvois

On écrit l'étiquette, et le moteur écrit le mot, le numéro et le lien. L'article reste à la
charge de l'auteur :

> Avant : « D'après le théorème 1.3, la suite converge. »
>
> Après : « D'après le `@thm:monotone`, la suite converge. »

L'étiquette commence par ce qu'elle désigne, et la suite dit de quoi il s'agit :
`thm:monotone`, et non `thm:3`, qui deviendra faux au premier ajout.

| Préfixe | Objet | Préfixe | Objet |
|---|---|---|---|
| `def:` | définition | `exa:` | exemple |
| `thm:` | théorème | `exo:` | exercice |
| `prop:` | proposition | `rem:` | remarque |
| `cor:` | corollaire | `fig:` | figure |
| `lem:` | lemme | `eq:` | équation |
| `chap:` | chapitre | `sec:` | section |

Une équation ne reçoit une étiquette que si le texte y renvoie : un numéro que personne ne
cite fait chercher ce qu'il annonce.

### C6 — Listes et énumérations

Une liste s'écrit comme une liste, jamais avec des numéros tapés dans une phrase. Les
conditions d'un énoncé sont numérotées `i)`, `ii)`, `iii)`, pour ne pas les confondre avec
les questions d'un exercice :

```markdown
Pour une suite croissante $(u_n)$, les assertions suivantes sont équivalentes :

i)  la suite $(u_n)$ est majorée ;
ii) la suite $(u_n)$ converge.
```

Une liste sert à ce qui s'énumère : des conditions, des cas, des étapes. Un raisonnement
reste en phrases, parce que la liste fait disparaître les liens entre ses étapes.

L'espacement et l'allure des listes viennent du style commun à tous les supports. S'ils ne
conviennent pas, c'est ce style que l'on corrige, pas le document.

## Le cours comme projet

### C7 — Un cours ouvert, reproductible et versionné

Un cours évolue, et chacun peut le vérifier, le refaire et le critiquer. Il suit les règles
communes aux cours et à la recherche, dans
[`open-documents.md`](https://github.com/ocots/agent-rules/blob/main/open-documents.md)
(`ocots/agent-rules`). Pour l'auteur d'un cours, cela veut dire :

- **Ne dire que ce qui a été vérifié** (`OPN`, `FRM`). Une démonstration rédigée, une preuve
  en Lean, un TP que l'on relance augmentent chacun la confiance, et aucun n'est exigé
  partout. Les énoncés écrits en Lean ne sont pas tous relus par l'auteur : le cours le dit.
- **Mettre à l'épreuve les énoncés importants** (`CRS5`, `FRM3`) : un modèle, qui vérifie les
  hypothèses, et un contre-modèle pour chaque hypothèse nécessaire. Pour « toute suite
  croissante et majorée converge », une suite constante est un modèle limite, croissant sans
  l'être strictement ; la suite des entiers et $((-1)^n)$ sont les deux contre-modèles.
- **Inviter le lecteur à contribuer** (`CTB`) : un doute ou une question suffit pour ouvrir
  une issue dans le dépôt public, et un étudiant peut le faire.
- **Laisser refaire les preuves et les calculs** (`RPR`). Les sources du texte, elles, ne
  sont pas publiées (`OPN5`) : le texte est déjà en entier dans le PDF et sur le site.

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| exacte, par le moteur | la construction s'arrête sinon | C5 : un renvoi mène à une étiquette qui existe, aucune étiquette n'est posée deux fois, un exemple s'écrit `exa:` et un exercice `exo:` |
| exacte, par le moteur | la construction s'arrête sinon | C3, seulement ceci : chaque notation de `notations.toml` a un symbole, un groupe et une description dans la langue construite |
| exacte, par le moteur | la construction s'arrête sinon | C7, seulement ceci : un contre-modèle désigne une hypothèse que l'énoncé nomme |
| aucune | un humain ou un agent lit le texte | tout le reste, y compris la typographie (C4) et le choix des mots (C2) |

Le moteur fait aussi ce qui demandait des règles dans la version 2 : il écrit « Théorème » ou
« Section » devant le numéro, met les renvois en liens et numérote les objets.
