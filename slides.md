<!-- LTeX: language=fr-FR -->

# Transparents

Ce qui change pour les transparents d'un chapitre : ce qu'on choisit de montrer, ce qui vient du
poly, ce que porte une diapositive, quand la salle travaille. Lire d'abord
[`communes.md`](communes.md). Les moyens cités sont ceux de
[`doc-engine`](https://github.com/ocots/doc-engine) ; un cours en LaTeX reste sur la version 2,
et ce qui lui est propre est dans [`latex.md`](latex.md#transparents).

**Le lecteur** est un étudiant en séance. Il écoute l'enseignant et regarde l'écran en même
temps ; il ne peut pas revenir en arrière. Pour revoir le cours, il a le poly.

C'est un guide. Un passage qui s'écarte d'une règle pour une bonne raison reste tel quel, et la
raison est écrite à côté, dans la source.

Les transparents d'un chapitre ont leur propre fichier (`suites.slides.qmd`), qui raconte le
chapitre et y inclut des blocs du poly. Sans ce fichier, le moteur fait une diapositive par bloc :
c'est un point de départ, pas un cours.

---

## Le discours

### SL12 — Un discours, pas un déroulé

Les transparents racontent comment on arrive aux résultats importants. Ils ne montrent ni tous
les résultats ni tous les exemples : le reste est dans le poly. Pour une notion ou un résultat
central, l'ordre type est :

1. un exemple traité à la main, qui montre le besoin ;
2. l'énoncé, avec ses hypothèses ;
3. ce dont la preuve a besoin, sans forcément la suivre ;
4. le résultat au travail sur un exemple, puis un cas où une hypothèse manque ;
5. une généralisation, quand elle sert, en disant ce qu'elle ajoute ;
6. un lien avec un autre domaine, même sans résultat à retenir.

> Avant : la définition d'une suite convergente, l'unicité de la limite, puis trois exemples.
>
> Après : « $u_n = \frac{2n + 1}{n + 3}$ s'approche de $2$ : comment le dire ? », et la définition
> répond à la question.

Pour choisir, on part des objectifs du cours : une diapositive qui n'en sert aucun est à retirer,
ou à marquer comme bonus ([SL16](#sl16--le-bonus-est-signalé)). Un même exemple qui revient d'une
section à l'autre aide à suivre.

### SL13 — Un titre qui dit ce qu'il faut retenir

Le titre d'une diapositive est une phrase : ce qu'il faut en retenir, ou la question à laquelle
elle répond.

> Avant : « Théorème de la limite monotone »
>
> Après : « Croissante et majorée : elle converge, vers sa borne supérieure »

La suite des titres raconte alors le chapitre ; on la relit seule pour le vérifier. Le plan et les
diapositives d'organisation gardent un titre de thème.

### SL14 — Ouverture et « À savoir faire »

Le chapitre s'ouvre sur une diapositive sans titre, qui dit ce qu'il apporte en une phrase et une
formule (`::: opening`). Le plan vient ensuite, écrit par le moteur.

Il se ferme sur « À savoir faire » (`::: skills`) : les gestes attendus, chacun avec l'exercice du
poly qui le fait travailler. C'est ce sur quoi l'étudiant sera évalué.

> Avant : « Connaître les suites monotones. »
>
> Après : « Utiliser le théorème de la limite monotone pour une suite définie par récurrence
> (`@exo:racine`). »

### SL16 — Le bonus est signalé

Ce qui va au-delà de l'attendu (une preuve plus longue, un résultat d'ouverture, un lien) est
marqué dans le titre : `### Sans majorant, elle tend vers $+\infty$ {.bonus}`. L'étudiant sait que
ce n'est pas exigé, et l'enseignant sait quoi sauter quand le temps manque.

## Ce qui vient du poly

### SL1 — Le polycopié est la référence, dans un seul sens

Tout résultat montré vient du poly ; tout le poly n'est pas montré. Un énoncé qui manque au poly
s'écrit d'abord dans le poly, puis les transparents l'incluent :

```markdown
::: {include="thm:monotone" proof="short"}
:::
```

Un énoncé du poly peut être trop général pour la séance. Les transparents en écrivent alors une
version simplifiée : un cas particulier, ou des hypothèses plus fortes. Elle reste vraie, et elle
dit de quel énoncé elle vient (`::: {simplifies="thm:operations"}`).

> Avant : « Les limites passent aux opérations. »
>
> Après : « Si $u_n \to \ell$ et $v_n \to \ell'$, alors $u_n + v_n \to \ell + \ell'$ », cas
> particulier du théorème sur les opérations.

L'exemple qui amène une notion, les questions posées à la salle et ce qui concerne l'organisation
du cours n'ont pas à être dans le poly.

### SL2 — Un énoncé garde le numéro du poly

Un énoncé inclus porte le même numéro à l'écran et dans le poly : l'étudiant passe de l'un à
l'autre pendant la séance. C'est le moteur qui l'écrit, même quand les transparents sautent des
résultats ou suivent un autre découpage. On cite donc par un renvoi (`@thm:monotone`), jamais par
un numéro tapé. Un énoncé simplifié n'a pas de numéro.

### SL5 — Une preuve : courte, en idée ou au poly

| La preuve | Sur la diapositive |
|---|---|
| est courte et éclaire l'énoncé | elle y est, complète (`proof="full"`) ou en version courte (`proof="short"`) |
| est longue | son idée, en une ou deux phrases ou par une figure (`::: idea`) |
| n'aide pas à comprendre | un renvoi au poly (`proof="poly"`) |

Dire de quoi la preuve a besoin est souvent plus utile que la dérouler.

> Avant : la preuve de la limite d'une somme, avec ses deux rangs et leur maximum.
>
> Après : « L'inégalité triangulaire, avec $\frac{\varepsilon}{2}$ pour chacune des deux suites. »

Une preuve longue ne se montre en entier que si elle est ce que l'on veut enseigner, ou en bonus.
Elle prend alors plusieurs diapositives, plutôt que d'être tassée sur une seule.

## La diapositive

### SL3 — Une idée par diapositive

Une diapositive porte un énoncé, un exemple ou une étape de raisonnement. Si elle déborde, on la
coupe ; on ne réduit pas les caractères.

Une idée peut tenir dans deux blocs courts : une définition et la figure qui la montre, deux
exemples du même phénomène. Ils vont ensemble s'ils tiennent sans être tassés. Deux blocs qui se
suivent dans le poly sans dépendre l'un de l'autre ne se regroupent pas pour remplir l'écran.

### SL9 — Aérer quand la place le permet

Une diapositive qui a de la place s'en sert : la formule sur laquelle on s'arrête a sa ligne, les
étapes d'un calcul vont à la ligne, deux phrases qui disent deux choses sont séparées. On change
la disposition, on n'ajoute pas de texte.

### SL4 — Le transparent n'est pas le polycopié

Le texte est bref, et c'est l'enseignant qui fait la liaison. Les phrases qui amènent et exploitent
une boîte dans le poly ([P3](poly.md#p3--une-phrase-damorce-motivée-avant-chaque-boîte),
[P4](poly.md#p4--un-résultat-qui-nest-pas-exploité-na-pas-été-posé)) ne sont donc pas demandées ici :
le titre de la diapositive porte le fil.

> Avant : « Une suite qui ne fait que croître sans dépasser un plafond ne peut pas osciller :
> chaque terme est au-dessus des précédents, et tous restent sous le plafond. »
>
> Après : « croissante : pas d'oscillation ; majorée : un plafond ».

Quand un paragraphe du poly sert aussi à l'écran, il peut avoir une version courte, écrite à côté
de l'autre dans le chapitre.

### SL6 — Une pause : progression, pas décoration

Une pause (`. . .`) sépare ce qu'on commente de ce qui suit : le second bloc d'une paire, la réponse
à une question, un résultat inattendu. Une liste qu'on lit d'un trait n'en a pas besoin.

### SL11 — En gras, l'hypothèse à ne pas oublier

Dans le texte d'une diapositive, le gras attire l'œil sur une hypothèse que l'étudiant oublie. Il
peut aussi ouvrir les points d'une liste. Une conclusion n'est pas en gras.

> Avant : « La suite est croissante et majorée, donc **elle converge**. »
>
> Après : « La suite est **croissante** et **majorée**, donc elle converge. »

### SL7 — Figures lisibles en projection

Une figure se lit du fond de la salle : traits épais, étiquettes assez grandes, peu d'éléments. On
le vérifie en plein écran, pas dans l'éditeur. Le poly et les transparents incluent la même figure :
si elle ne se lit pas à l'écran, on la refait pour les deux.

### SL8 — Le thème est un réglage global

Les couleurs, les polices et la page de titre viennent du moteur et du style commun ; le logo et les
auteurs, de `content/metadata.toml`. Aucune couleur ni taille ne se règle dans une diapositive.

## Faire travailler la salle

### SL10 — Un ou deux temps de manipulation par chapitre

Pendant quelques minutes, les étudiants font eux-mêmes un geste que le cours attend d'eux. Deux
formes :

- **« Exercice : le démontrer. »** Un calcul ou une preuve courte, avec une seule idée : revenir à
  une définition, appliquer une méthode que l'on vient de voir.
- **« Qu'allons-nous montrer ? »** Une trentaine de secondes pour dire ce qu'il faut établir, sans
  le faire.

L'énoncé vient du poly : un résultat, un exemple ou un exercice. Ce qui demande plusieurs idées ou
un long calcul va en TD.

L'invite reste seule à l'écran, et la réponse vient après une pause. Le bloc `::: invite` s'en charge
pour ce qui est dans `::: answer` et pour la preuve d'un énoncé inclus. Un exemple qui contient déjà
sa solution la montrerait tout de suite : on écrit alors la question, et la réponse à part.

> Avant : « Exercice : le démontrer. », puis l'exemple du poly, avec sa solution.
>
> Après :
>
> ```markdown
> ::::: invite
> Exercice : le démontrer.
>
> La suite $u_n = \frac{1}{n + 1}$ converge vers $0$.
>
> :::: answer
> Soit $\varepsilon > 0$ et $N \ge 1/\varepsilon$. Pour $n \ge N$, on a…
> ::::
> :::::
> ```

« Laissé en exercice » n'est pas un temps de manipulation : personne ne cherche en séance.

### SL15 — Questions éclair, à main levée

Une question éclair a deux à quatre réponses possibles et se règle en trente secondes, à main levée
(`::: quiz`). Trois ou quatre par chapitre suffisent, en plus des temps de manipulation. Les
meilleures portent sur une erreur courante.

> Avant : « La définition est-elle claire ? »
>
> Après : « Une suite bornée converge-t-elle toujours ? — oui — non »

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| exacte, par le moteur | la construction s'arrête sinon | SL1, seulement ceci : un bloc inclus existe et ne l'est qu'une fois, aucun bloc du cours n'est écrit dans les transparents, un énoncé simplifié désigne un énoncé du cours |
| exacte, par le moteur | la construction s'arrête sinon | SL5, seulement ceci : la version de la preuve demandée existe |
| aucune | un humain ou un agent lit le texte et regarde l'écran | tout le reste : SL3, SL4, SL6 à SL16, et le contenu de SL1 et SL5 |

Le moteur ne voit pas un théorème écrit comme du texte ordinaire, ni une réponse affichée avec sa
question, ni une diapositive qui déborde.

Il fait aussi ce qui demandait des règles dans la version 2 : il reporte les numéros du poly (SL2),
compose la page de titre et le plan, et marque les bonus. Les transparents traduits incluent les
mêmes blocs, dans le même ordre ; sinon, la construction s'arrête.
