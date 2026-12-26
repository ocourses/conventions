<!-- LTeX: language=fr-FR -->

# Méthode — conduire une passe de relecture

Comment on relit ou corrige un cours, quel que soit le support. Lire d'abord
[`communes.md`](communes.md) et la page du support. Pour un cours en LaTeX, les commandes
sont dans [`latex.md`](latex.md#la-méthode-en-latex).

**Le lecteur** est celui qui mène la passe, l'auteur ou un agent, puis celui qui en relit la
trace un an plus tard.

C'est un guide. Une coquille n'a pas besoin d'une passe : une branche, une correction, la
vérification. Les erreurs citées dans les exemples sont inventées.

---

## Avant de commencer

**Choisir la forme ou le fond.** Une passe ne mélange pas les deux.

- **La forme** : amorces, transitions, place des boîtes, typographie, notations. Aucun
  contenu mathématique ne change.
- **Le fond** : une preuve manquante ou fausse, un énoncé incorrect, un plan à revoir. Chaque
  point est décidé avec l'auteur avant d'écrire.

**Noter la version des conventions**, en tête du [suivi](#le-suivi-est-le-plan-le-journal-et-le-bilan).

**Construire le cours, et noter les avertissements de départ.** Sans eux, on ne saura pas
dire si un avertissement est nouveau. Garder aussi une copie des PDF, pour comparer.

```bash
./build test
./build pdf
./build review
cp -R out ../avant    # hors du dépôt
```

## Une salve

Une passe avance par salves : un fichier, ou quelques points qui vont ensemble. Pour
chacune :

1. montrer le texte avant et après, et attendre l'accord de l'auteur si c'est lui qui mène la
   relecture ;
2. éditer ;
3. [vérifier](#la-vérification-suit-chaque-salve) ;
4. commiter, avant d'ouvrir la salve suivante : si la séance est coupée, rien n'est perdu.

**Un accord ancien se relit sur la source du jour.** Une partie des corrections a pu être
faite entre-temps.

> Sur cinq corrections approuvées dans un chapitre, trois étaient déjà dans la source quand
> on les a reprises. La salve n'en contenait plus que deux.

**Ce qui sort du périmètre se note dans le suivi**, et ne se corrige pas. C'est la matière de
la passe suivante.

> Pendant une passe de forme, une majoration paraît fausse.
>
> Avant : la corriger au passage, dans le commit « améliore les transitions ».
>
> Après : l'écrire dans le suivi, « preuve de la proposition 2.3.1 : la majoration est
> fausse pour $n = 0$ », et le dire à l'auteur.

**Une correction mécanique est une salve à part**, dans sa propre PR : la même espace ajoutée
dans trente fichiers cacherait la phrase qu'il faut relire.

## La vérification suit chaque salve

Après chaque salve, avant de la commiter :

1. **`./build test`** : tout passe.
2. **`./build review`** : comparer les avertissements à ceux du départ. Un avertissement
   nouveau se corrige. Si le texte est juste, l'exemption s'écrit dans la source avec sa
   raison : `<!-- ocots-lint: ignore P5 — quatre remarques indépendantes -->`.
3. **Regarder la page** dans le site de relecture (`./build serve`), et pas seulement la
   phrase corrigée.
4. **`./build pdf`** : regarder les pages du chapitre, jusqu'à la fin. Une ligne de plus
   déplace les coupures : une figure s'éloigne de son texte, une page reste presque vide.
5. **Relire le diff**, et n'y garder que ce qui était demandé.
6. **Voir si [la traduction](#les-traductions) doit suivre.**

`./build review` ne refait que les pages touchées, en quelques secondes. `./build pdf` refait
tous les PDF : pour des salves courtes qui se suivent, une seule fois après la dernière
suffit, avant de demander la relecture. L'option `--lang fr` limite les deux commandes à une
langue.

## Les traductions

Quand une salve change ce que dit le texte, la traduction change dans la même salve. Si ce
n'est pas possible, le suivi nomme le fichier et le passage à reprendre.

Quand la salve ne change que la façon de le dire, la traduction reste telle quelle.

> « Considérons la suite » devient « On considère la suite » : l'anglais, « Consider the
> sequence », ne change pas. Une hypothèse ajoutée à un théorème s'ajoute aussi en anglais.

Le moteur signale un fichier qui n'a pas de traduction. Il ne voit pas qu'une traduction est
en retard sur l'original.

## Une relecture de jugement commence par une liste

[P1](poly.md#p1--placement-des-hypothèses),
[P3](poly.md#p3--une-phrase-damorce-motivée-avant-chaque-boîte),
[P4](poly.md#p4--un-résultat-qui-nest-pas-exploité-na-pas-été-posé) et
[P7](poly.md#p7--ouverture-de-chapitre-et-de-section) se jugent : aucun outil ne les vérifie.
Le risque est de sauter une boîte.

Avant de juger, dresser donc la liste des sections et des boîtes du chapitre, dans l'ordre :

```bash
grep -nE '^#{1,4} |^:{3,} *\{#' content/1-suites/suites.qmd
```

Le titre d'une boîte y figure aussi, sous la boîte. Une boîte sans étiquette n'y est pas :
l'ajouter à la main.

Puis répondre pour chaque ligne, même quand il n'y a rien à dire :

| Objet | Question |
|---|---|
| une section | s'ouvre-t-elle sur un texte qui dit où l'on va ? (P7) |
| un résultat | s'il est cité de loin, dit-il ses hypothèses ? (P1) |
| une boîte | la phrase qui l'amène dit-elle pourquoi elle arrive ? (P3) |
| un résultat | le texte qui suit s'en sert-il ? Un exemple qui l'applique suffit. (P4) |

> | Objet | Constat |
> |---|---|
> | `def:serie` | rien à dire |
> | `prop:reste` | rien à dire |
> | `thm:comparaison` | P4 : le texte qui suit ne s'en sert pas |

## Le suivi est le plan, le journal et le bilan

Une passe qui relit tout un cours, ou tout un support, a son dossier dans le dépôt de cours :
`reports/<nom-de-la-passe>/`. Un seul fichier suffit pour commencer, `00-suivi.md`. Une
relecture ponctuelle a son fichier dans `.agents/runs/`.

Le suivi contient :

- **la version des conventions**, en tête. Sans elle, une règle citée ne se retrouve plus :

  ```text
  Conventions : ocourses/conventions vX.Y.Z (commit 1a2b3c4)
  ```

  ```bash
  git -C conventions describe --tags --always
  ```

- **le but** : ce qu'on améliore, ce qu'on ne touche pas, décidé avec l'auteur et daté ;
- **ce qui est propre au cours** : les mots et les notations choisis, les objets dont on ne
  redit pas l'hypothèse à chaque section (P7) ;
- **les avertissements de départ** ;
- **le journal** : une entrée par salve, avec son commit ;
- **le bilan** : ce qui a changé, ce qui a été noté hors périmètre, et ce qui reste à vérifier
  à la main.

Les branches, les commits et les PR suivent les
[règles communes aux dépôts](https://github.com/ocots/agent-rules/blob/main/RULES.md).

## Format d'un rapport de relecture

Quand la passe donne un rapport et non des corrections, chaque point a un niveau :

| Niveau | Contenu |
|---|---|
| **Bloquant** | une erreur de fond, un énoncé faux, une incohérence |
| **Important** | une imprécision, une notation qui change, un renvoi qui ne mène pas au bon endroit |
| **Mineur** | la typographie, le style, la présentation |

Un point dit **où** (`fichier:ligne`, ou le nom de l'exercice), **ce qui ne va pas**, et **ce
qu'on propose**.

> Avant : « La preuve du théorème 2.3.2 est à revoir. »
>
> Après : « **Bloquant**, `series.qmd:131`, preuve de `thm:comparaison` : la somme est majorée
> sans dire que les termes sont positifs. Proposition : ajouter l'hypothèse à l'énoncé. »

Celui qui relit signale les erreurs de fond, et ne les corrige pas. Il peut corriger une
coquille, dans un commit à part.

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| exacte, par le moteur | `./build test` échoue | les fichiers Quarto s'assemblent dans chaque langue, les feuilles de style sont valides |
| signalée, par le moteur | un avertissement, la construction continue | P2 et P5 ; un fichier sans traduction |
| aucune | un humain ou un agent relit | tout le reste : le jugement, les coupures de page, une traduction en retard, le suivi |

Une construction sans avertissement ne dit donc pas que les règles sont respectées.
