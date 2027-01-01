<!-- LTeX: language=fr-FR -->

# Illustrations

Quand une figure aide, ce qu'elle doit montrer, et d'où elle vient. Lire d'abord
[`communes.md`](communes.md). La page vaut pour tout ce que l'étudiant lit : chapitre, TD,
transparents, site.

Une figure est un dessin, une courbe ou un tableau de nombres. Sa forme (annonce, légende,
place) est dans [P13](poly.md#p13--figures), sa lisibilité en projection dans
[SL7](slides.md#sl7--figures-lisibles-en-projection). Quand l'étudiant agit, ce n'est plus une
figure mais une activité : voir [WEB21](site.md#web21--une-activité-se-fait-une-figure-se-regarde).

**Le lecteur** regarde souvent la figure avant de lire le texte. Il doit y voir l'idée, et
rien de faux.

C'est un guide. Un passage qui s'écarte d'une règle pour une bonne raison reste tel quel, et la
raison est écrite à côté, dans la source.

---

### ILL1 — Une figure montre ce qu'une phrase explique mal

Une figure est utile dans l'un de ces cas :

| Elle montre | Par exemple |
|---|---|
| une définition à l'œuvre | la bande autour de la limite, et le rang à partir duquel les termes y restent |
| l'idée d'une preuve | une suite croissante, retenue entre $\ell - \varepsilon$ et $\ell$ |
| un résultat en nombres | la vitesse de convergence de deux suites, sur le même graphique |
| une hypothèse qui manque | une fonction discontinue qui saute par-dessus la valeur cherchée |

Une figure qui répète la phrase d'à côté est retirée. Un chapitre n'a pas de nombre de figures
à atteindre : $(-1)^n$ ne converge pas, et personne n'a besoin de la voir sauter.

### ILL2 — Chercher les figures quand le texte est écrit

Une fois les énoncés, les preuves et les exemples en place, et avant les exercices, on relit
le chapitre en se posant trois questions :

1. Où dessinerait-on au tableau ?
2. Quelle preuve a une idée qui se dessine, et que les calculs cachent ?
3. Quel résultat laisse une question à laquelle un calcul répond : à quelle vitesse, à partir
   de quand, laquelle des deux méthodes ?

La figure va là où l'étudiant en a besoin : après la définition qu'elle montre, avant la preuve
dont elle donne l'idée, après le résultat qu'elle met en nombres.

### ILL3 — Une figure montre, elle ne prouve pas

- **Le texte dit quoi regarder, et ce qu'on en conclut.** Ce qui se voit seulement est donné
  comme tel ; ce qui se démontre l'est, ou renvoie à la preuve.
- **Le dessin ne dit pas plus que l'énoncé.** L'étudiant retient ce qu'il a vu : une suite
  croissante quelconque a des paliers et des sauts inégaux, un triangle quelconque n'est pas
  isocèle.
- **Un calcul dit ce qu'il a calculé** : les valeurs des paramètres sont dans la légende ou dans
  le texte, et une échelle logarithmique est signalée.

> Avant : « On voit sur la figure que l'écart est divisé par $4$ à chaque rang. »
>
> Après : « Les points semblent alignés. Un calcul le confirme :
> $2 - v_{n+1} = \frac{2 - v_n}{2 + v_{n+1}}$, et comme $v_{n+1}$ tend vers $2$, l'écart finit
> par être divisé par $4$, à peu près, à chaque rang. »

### ILL4 — Une figure se refait à partir de ses sources

Dans un an, il faudra changer une couleur, une valeur ou une notation. Tout ce qui produit la
figure est donc dans le dépôt, à la même version que le texte, et pas seulement l'image.

- **Une formule suffit ?** Elle est écrite dans la source de la figure, avec un commentaire qui
  dit ce qui est tracé.
- **Il faut un calcul ?** Un script écrit les données dans un fichier, et la figure lit ce
  fichier. On ne recopie pas de nombres à la main. Le script fixe ses paramètres, et sa graine
  dès qu'il y a de l'aléatoire ; les versions des paquets sont figées.
- **Une image vient d'ailleurs ?** Sa source et sa licence sont dites.

Avec le moteur ([`doc-engine`](https://github.com/ocots/doc-engine)), le nom de la figure suffit
à tout retrouver :

| Pour `fig:<nom>` | Fichier |
|---|---|
| la figure | `content/figures/<nom>.tex` |
| sa version interactive, facultative | `content/figures/<nom>.ojs` |
| les données qu'elle lit | `data/<données>.csv` |
| le script qui les écrit | `code/experiments/<données>.jl`, relancé par `./build data` |

Ce que doit contenir un document que d'autres peuvent refaire est dans les
[documents ouverts](https://github.com/ocots/agent-rules/blob/main/open-documents.md) (`OPN4`,
`RPR3`, `RPR4`).

---

### ILL5 — Une image de carte se lit en petit

Sur la page d'accueil d'un site, la carte d'un chapitre a une image d'environ 200 px de large.
Une figure du chapitre, avec ses étiquettes, y devient illisible : la carte a son propre
dessin, fait pour cette taille.

- **Une idée par image** : celle que l'on veut associer au chapitre. Ni résumé, ni schéma
  complet.
- **Un même cadre** pour toutes les cartes du cours, et un dessin qui le remplit.
- **Deux étiquettes au plus**, courtes, sans légende ni graduations.
- **Des traits épais**, des points et des pointes de flèches bien visibles.
- **Une image fixe**, sans animation.
- **Un dessin simple, mais exact** : ses courbes sont calculées à partir de leur formule, écrite
  dans la source, sans coordonnées recopiées à la main
  ([ILL4](#ill4--une-figure-se-refait-à-partir-de-ses-sources)).

> Avant : la commande saturée du chapitre, avec ses axes, ses graduations, une légende et
> trois valeurs de la limite $a$ ; les instants de bascule sont tapés à la main.
>
> Après : une seule valeur de $a$, la commande, ses deux limites et l'étiquette $u$ ; les
> instants de bascule sont calculés depuis $a$.

Le cadre, les épaisseurs en points et le rôle des couleurs sont fixés par le cours.

Avec le moteur, l'image d'une carte se déclare par `picture` dans `content/structure.toml` ;
sans cette ligne, la carte prend la première figure du chapitre.

### ILL6 — Des courbes que chacun distingue

Une figure qui superpose plusieurs courbes se lit aussi pour qui distingue mal les couleurs,
sur une feuille imprimée en noir et blanc, ou par une projection pâle. La couleur ne suffit
donc jamais à distinguer deux courbes.

- **Deux signes au moins par courbe** : la couleur, et le style du trait (plein, tirets,
  points-tirets) ou le marqueur (cercle, carré, triangle). Un marqueur est réservé aux courbes
  de quelques points ; une courbe très échantillonnée ne se distingue que par son trait.
- **Une palette sûre** : celle d'Okabe et Ito, faite pour les daltoniens, plutôt que la palette
  par défaut de la bibliothèque. Elle est réglée une fois, pour tout le document, et non à
  chaque figure.
- **Une légende pour chaque courbe**, dans chaque panneau d'une figure à plusieurs : un
  panneau qui ne reprend que les couleurs d'un autre oblige à deviner. Une légende courte se
  place là où elle ne cache rien.
- **Les références se voient d'un coup d'œil** : une valeur visée ou une borne est en noir,
  plus fine, en pointillés, et elle est légendée.
- **Un même objet garde son style** d'un panneau à l'autre et d'une figure à l'autre
  ([WEB11](site.md#web11--une-couleur-un-rôle-défini-par-le-cours) pour le site).
- **Un style de trait par courbe se donne par une fonction**, dans un fichier de réglages
  partagé, pour que chaque figure l'appelle au lieu de le recopier ; le langage de la figure ne
  change rien à la règle.

> Avant : trois trajectoires du même trait, distinguées par la couleur seule ; le panneau de
> droite n'a pas de légende.
>
> Après : trois couleurs d'Okabe-Ito, trois styles de trait, et la même légende sur les deux
> panneaux, avec la cible en pointillés noirs fins.

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| exacte, par le moteur | la construction s'arrête | ILL4, en partie : la source de la figure existe, ainsi que les données qu'elle lit et un script du même nom ; la version interactive ne lit que les données de la figure |
| signalée, par le moteur | un avertissement dans la version de relecture | ILL4, en partie : une figure, des données ou un script ne servent à rien |
| aucune | un humain ou un agent relit | tout le reste : l'utilité d'une figure, sa place, ce qu'elle laisse croire, la graine ; ILL5 ; ILL6 |

Le moteur ne relance pas les scripts : il ne voit pas que des données ne correspondent plus au
script qui les a écrites.
