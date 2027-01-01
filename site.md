<!-- LTeX: language=fr-FR -->

# Le site : pages et activités

Ce qui vaut pour les pages du site d'un cours : celles où l'on manipule, où l'on joue et où
l'on se teste, et les chapitres eux-mêmes, qu'on lit sur un téléphone, en thème sombre ou au
clavier. Lire d'abord [`communes.md`](communes.md).

Un cours qui a un site séparé (`automatique`, `mesure-integration`, calcul différentiel)
suit la [version 2 de cette page](https://github.com/ocourses/conventions/blob/v2.17.0/site.md).

**Le lecteur** est un étudiant qui vient de lire un énoncé du cours, et qui a quelques
minutes. Il touche à tout avant de lire les consignes : la page doit lui répondre tout de
suite, et lui donner envie de prévoir ce qui va se passer.

C'est un guide. Un passage qui s'écarte d'une règle pour une bonne raison reste tel quel,
et la raison est écrite à côté, dans la source.

---

## Choisir et placer

### WEB21 — Une activité se fait, une figure se regarde

Une activité donne quelque chose à décider : une valeur à régler, un coup à jouer, une
réponse à choisir. Sinon, c'est une figure, et sa place est dans le fil du texte.

Un atelier ou un jeu fait travailler un seul énoncé, et d'abord une seule difficulté de cet
énoncé. Un quiz peut porter sur tout un chapitre. Le cours se lit sans l'activité : rien de
ce qui est exigé ne se trouve seulement là.

> Dans l'atelier ε–N, on règle $\varepsilon$ et on lit le rang $N$. La difficulté
> travaillée : il ne suffit pas d'entrer dans la bande, il faut y rester.

### WEB22 — Une phrase amène la carte

Elle dit ce que l'activité apporte de plus que ce qu'on vient de lire, comme la phrase
d'amorce d'une boîte ([P3](poly.md#p3--une-phrase-damorce-motivée-avant-chaque-boîte)). Le
PDF n'a ni cette phrase ni la carte : les paragraphes autour s'enchaînent sans elles.

> Avant : « Voici une activité interactive sur la convergence. »
>
> Après : « Toutes les suites n'entrent pas dans la bande aussi sagement. L'atelier permet
> d'en essayer d'autres, et de régler $\varepsilon$. »

Le résumé de la carte dit ce qu'on va y faire ou y comprendre, pas comment la page est
faite. La durée est celle d'un étudiant qui découvre l'activité.

### WEB23 — La page s'ouvre seule ou par-dessus le cours

Un clic sur la carte ouvre l'activité par-dessus le cours, et la fermer ramène où l'on
était. La même page a son adresse, que l'on peut envoyer : elle se comprend alors seule,
avec l'énoncé travaillé dans son en-tête et un lien de retour vers le cours.

### WEB24 — Dans le PDF et les transparents, un lien

Le lecteur du PDF apprend que l'activité existe, et où la trouver. Le moteur écrit ce lien :
on ne l'écrit pas à la main. Une activité n'est pas numérotée ; on la cite par son titre.

---

## Ce que la page dit

### WEB7 — Rappeler l'énoncé, sans le démontrer

La page donne l'énoncé qu'elle fait travailler, au plus près du cours, avec un lien vers
lui. Le lecteur n'a pas à la quitter pour savoir de quoi elle parle. Un terme défini dans le
cours n'est pas redéfini : un lien mène à sa définition. Quand l'énoncé change dans le cours,
le rappel change aussi.

### WEB8 — Les notations du cours, jusque sur les figures

Une grandeur porte le même nom dans le cours, dans les réglages et sur les axes
([C2](communes.md#c2--cohérence-terminologique-et-notationnelle)). Sinon, l'étudiant doit
deviner que deux lettres désignent le même objet.

### WEB17 — Un essai pose une question, et montre ce qu'il annonce

Un essai est un bouton qui règle la page sur un cas intéressant. Son texte fait prévoir ou
chercher avant de donner la réponse : c'est l'étudiant qui trouve, et la figure qui confirme.

> Avant : « De $\varepsilon = 0{,}5$ à $0{,}25$, le rang passe de $N = 7$ à $N = 17$. »
>
> Après : « Pour $\varepsilon = 0{,}5$, $N = 7$ ; pour $\varepsilon = 0{,}25$, $N = 17$.
> Prévoir $N$ pour $\varepsilon = 0{,}125$, puis taper cette valeur pour vérifier. »

L'essai fixe tous les réglages dont son texte dépend. La question reste affichée pendant
qu'on y répond, et disparaît dès qu'elle n'a plus de sens. Chaque valeur annoncée est
vérifiée par un calcul.

---

## Manipuler

### WEB2 — Voir ensemble ce qu'on règle et ce qui change

Sur un ordinateur, le réglage, la figure et le verdict tiennent dans la fenêtre, sans
défiler. Quand la place manque, la figure rétrécit, pas le texte. Sur un téléphone, la page
défile, mais le réglage ou le verdict reste visible à côté de la figure.

Un quiz se lit de haut en bas et peut défiler ; chaque question tient alors dans la fenêtre
avec sa réponse.

### WEB5 — Rien ne bouge, sauf ce qu'on règle

Pendant un geste, un nombre garde sa largeur, un texte sa hauteur et une figure sa taille.
Une page qui saute détourne le regard de ce qu'il fallait voir.

> $\varepsilon$ passe de $1$ à $0{,}95$ : le verdict garde sa place, et la figure ne descend
> pas d'une ligne.

### WEB10 — La légende est à portée de regard

Une figure qui a plus de deux éléments à expliquer a une légende courte : une pastille et
quelques mots pour chacun. Elle est au-dessus de la figure quand il faut la lire pour savoir
quoi faire, dans la bulle « i » de la carte sinon.

### WEB11 — Une couleur, un rôle défini par le cours

Un même objet garde sa couleur sur toutes les figures et toutes les pages du cours. La
couleur n'est jamais seule à porter une information : la forme du point, le trait ou un mot
la disent aussi, pour qui distingue mal les couleurs. Le rouge d'alerte est réservé à ce qui
échoue.

> Un terme dans la bande pour de bon est un disque plein ; un terme dans la bande, dont un
> suivant ressort, est un cercle vide de la même couleur.

### WEB13 — Un réglage se partage par l'adresse de la page

Les réglages mathématiques sont dans l'adresse : l'envoyer, c'est montrer la même figure. Ce
qui ne regarde que le lecteur (l'onglet ouvert, l'animation) reste dans son navigateur. Une
partie en cours n'est ni dans l'un ni dans l'autre. Une adresse abîmée donne les réglages de
départ, jamais une page cassée.

### WEB14 — Régler sur la figure, au curseur, au clavier et au doigt

- Le bouton gauche agit sur l'objet ; le bouton droit, ou Maj + gauche, sur la vue. La
  molette zoome.
- Une grandeur qui se lit sur une figure se règle aussi sur cette figure.

> Le bord de la bande est à la hauteur $\ell + \varepsilon$ : on le saisit, et
> $\varepsilon$ suit.

Un geste n'est jamais le seul moyen : la même grandeur a son curseur et sa case, où l'on
tape une valeur exacte. Tout se fait au clavier. Au doigt, saisir l'objet n'empêche pas de
faire défiler la page en touchant ailleurs. Un bouton « ↺ » remet les réglages de départ.

### WEB15 — Une animation montre quelque chose, et s'arrête

On anime une grandeur qui parcourt une suite ou le temps, quand le mouvement montre ce que
l'image fixe ne montre pas. Cela vaut pour une activité comme pour une figure du texte.

- Le lecteur la lance et l'arrête, par un bouton pause que le clavier atteint ; toucher au
  réglage l'arrête aussi.
- Rien ne bouge tout seul pour qui a demandé moins de mouvement à son appareil
  (`prefers-reduced-motion`) : il voit l'image fixe, et lance l'animation s'il le veut.
- Rien ne clignote plus de trois fois par seconde.
- Une image fixe dit la même chose, pour le PDF, les transparents et ce lecteur-là ; le texte
  de la figure ([WEB30](#web30--une-figure-a-un-texte-qui-dit-ce-quelle-montre)) décrit le
  mouvement et l'état final.

> Avant : une figure qui rejoue sans fin la convergence de la suite, dès l'ouverture de la
> page.
>
> Après : l'image de la suite, un bouton « Lancer » qui déroule les termes, et un bouton
> « Pause » ; la description dit que les termes finissent par rester dans la bande.

---

## Jouer, se tester

### WEB25 — Un jeu où perdre apprend quelque chose

On gagne en faisant ce que l'énoncé demande, rien de plus, et un coup perdu montre sa
raison : un contre-exemple calculé pour ce coup.

> Avant : « Faux, essayez encore. »
>
> Après : « Avec $N = 6$ et $\varepsilon = 0{,}5$, le terme $u_8$ est hors de la bande. »

Le verdict vient d'un raisonnement exact : « pour tout $n \geq N$ » ne se vérifie pas sur les
termes affichés. La figure ne donne pas la réponse avant le coup. Un coup illisible n'est pas
perdu : la page dit ce qu'elle attend. On rejoue autant qu'on veut, sans pénalité.

### WEB26 — Un quiz qui explique chaque réponse

Chaque réponse a son explication, la bonne comme les mauvaises. Une mauvaise réponse est une
erreur que font les étudiants, pas un piège de lecture : l'explication dit d'où elle vient.

> « Il suffit qu'une infinité de termes soient dans la bande. » — Non : la suite
> $((-1)^n)$ a une infinité de termes égaux à $1$, et ne converge pas vers $1$.

La question porte sur le sens d'un énoncé ou le choix d'une méthode ; un calcul long reste un
exercice. Le quiz peut compter les bonnes réponses, mais rien n'est envoyé.

---

## Lire les pages du cours

Ces règles valent pour tous les chapitres du site, activités comprises. Les pages sont lues
sur un téléphone, en thème sombre, au clavier : un lecteur ne choisit pas ce qu'il a.

### WEB27 — Sur un téléphone, rien ne fait défiler la page en largeur

Écran de référence : 390 × 844, comme pour [WEB20](#web20--ouvrir-la-page-comme-un-étudiant-louvrira).
Une formule ou un tableau trop large défile dans son cadre, et la page ne bouge pas. Quand
une formule se coupe, c'est à un endroit qui a un sens : avant un signe `=` ou `+`, pas au
milieu d'une fraction. Une figure reste lisible sans zoomer : ses étiquettes et ses chiffres
se lisent à la taille du texte.

> Avant : une équation de quatre lignes dépasse l'écran, et toute la page glisse de côté
> quand on la lit.
>
> Après : l'équation défile dans son cadre, ou se coupe avant chaque `=` ; le titre et la
> marge ne bougent pas.

### WEB28 — En thème sombre, une figure garde son sens et ses contrastes

Les couleurs d'une figure viennent du thème ([WEB11](#web11--une-couleur-un-rôle-défini-par-le-cours)),
jamais d'un blanc ou d'un noir écrit en dur. Sur le fond du thème, un texte a un contraste
d'au moins 4,5 : 1, et un trait ou un symbole qui porte une information d'au moins 3 : 1
(WCAG 1.4.3 et 1.4.11). Une figure dont une courbe disparaît en sombre a perdu son sens.

> Avant : une courbe bleu nuit, lisible sur fond clair, qui s'efface sur fond sombre.
>
> Après : la couleur du rôle « suite » dans le thème, lisible dans les deux.

### WEB29 — Tout s'atteint au clavier, dans l'ordre de la page

Le menu, la recherche, le plan de la page, les liens, les blocs que l'on plie et les boutons
d'une figure. L'élément atteint se voit toujours. L'ordre du clavier suit l'ordre de lecture,
et on sort de tout ce où l'on est entré, par Échap ou par Tab (WCAG 2.1.2, 2.4.3 et 2.4.7).
Pour une activité, [WEB14](#web14--régler-sur-la-figure-au-curseur-au-clavier-et-au-doigt)
donne aussi le geste équivalent.

### WEB30 — Une figure a un texte qui dit ce qu'elle montre

Le texte d'une figure dit ce qu'on y lit, pas ce qu'elle est. Il complète la légende
([P13](poly.md#p13--figures)) : un lecteur qui ne voit pas la figure en retire la même chose.
Une figure purement décorative a un texte vide. Pour une figure animée, il décrit le
mouvement et l'état final ([WEB15](#web15--une-animation-montre-quelque-chose-et-sarrête)).

> Avant : « Graphique de la suite. »
>
> Après : « Les termes de la suite entrent dans la bande autour de 1 à partir du rang 7, et
> n'en sortent plus. »

---

## Construire et livrer

### WEB1 — Un cadre commun, fait de briques partagées

Toutes les activités ont le même cadre : en haut, d'où l'on vient et le titre ; à gauche,
« À essayer » et « Ce que dit le cours » ; à droite, les réglages et la figure. L'étudiant
retrouve ses gestes d'une page à l'autre. Un jeu ou un quiz garde l'en-tête, et dispose le
reste à sa façon.

Le cadre vient de [`site-kit`](https://github.com/ocourses/site-kit). Une brique qui ne
suffit pas s'améliore là-bas, elle ne se recopie pas dans le cours.

### WEB18 — Les calculs à part, et testés

Les calculs d'une activité sont dans un module sans affichage, testé contre les valeurs du
cours. Un verdict faux fait plus de mal qu'une page absente. Les tests couvrent les rangs
annoncés, les contre-exemples et les valeurs limites.

### WEB20 — Ouvrir la page comme un étudiant l'ouvrira

Y compris de travers. Avant de livrer :

1. les deux ouvertures, seule et par-dessus le cours ;
2. trois écrans : un ordinateur (1504 × 856), une fenêtre basse (1504 × 600), un téléphone
   (390 × 844) ;
3. chaque essai, ou chaque tour, mauvais coups compris ;
4. toute la page au clavier, puis au doigt ;
5. l'adresse après un réglage, puis une adresse absurde ;
6. les thèmes clair et sombre ;
7. le PDF autour de la carte.

La console du navigateur ne montre aucune erreur.

---

## Dans la source

**La carte.** L'activité est déclarée dans `content/activities.toml`, avec sa page et sa
vignette dans `render/activites/`. Le chapitre la place, avec sa phrase, entre deux de ses
blocs :

```markdown
::: {activity="atelier-epsilon-n"}
Toutes les suites n'entrent pas dans la bande aussi sagement. L'atelier permet d'en
essayer d'autres, et de régler $\varepsilon$.
:::
```

Une activité qu'aucun chapitre ne place reste sur la page « Activités », que le moteur range
dans l'ordre du cours. Sans l'adresse du site (`site`, dans `content/metadata.toml`), le PDF
ne donne que le titre.

**La page.** Les briques sont dans `site-kit`, les couleurs et la fenêtre dans
`design-tokens`.

| Pour | Utiliser |
|---|---|
| une grandeur à régler (WEB14) | `champ()` : curseur, ▲ ▼, saisie ; `echelle: 'log'` pour une tolérance ou un pas |
| un objet à saisir (WEB14) | `glisse()`, et la classe `.saisissable` |
| les deux coordonnées d'un point que l'on saisit aussi à la souris (WEB14) | `champsPoint()` : deux `champ()` côte à côte, l'un sous l'autre sur téléphone |
| une grandeur qui est l'échelle de la figure (WEB14) | `moletteLog()`, en décades ; pas avec `zoomable()`, qui prend aussi la molette |
| le bouton droit sur la vue (WEB14) | `boutonVue`, ou `zoomable({ deplacer: 'droit' })` |
| un choix qui change toute la page | `choixRadios`, au-dessus des cartes |
| une figure qui s'adapte à sa carte (WEB2) | `toile()`, sans hauteur en pixels |
| une disposition (WEB2) | `.grille-2`, `.deux-colonnes`, `principale`, avant d'en écrire une |
| un nombre qui change (WEB5) | `latexNombreFixe`, ou `latexScientifiqueFixe` s'il traverse plusieurs ordres de grandeur |
| un texte qui change (WEB5) | une hauteur réservée (`.verdict`), et `replaceChildren` |
| une couleur (WEB11) | les variables de `theme-ocots.css`, lues par `couleurs()` ; `--alerte` pour l'échec seulement |
| un texte affiché | `rendTexte()` : formules et espaces insécables ; tailles dans la feuille de style |
| l'ouverture par-dessus le cours (WEB23) | `ocots-activity.js` ; `target="_top"` sur un lien vers le cours |

- L'état de la page tient en un endroit, et une seule fonction, `applique(etat)`, redessine
  tout : le curseur, le geste, les essais et « ↺ » passent par elle.
- Un verdict qui change a `role="status"`, un bouton qui n'a qu'un symbole a un `aria-label`.
- Si l'échelle est la grandeur elle-même, comme $\varepsilon$, la molette peut la régler, en
  échelle logarithmique (`moletteLog`). Quand le bouton gauche déplace un point du plan, la molette zoome
  sans déplacer la vue.
- Une valeur qui se colle à un cas remarquable est exacte, pas approchée à $10^{-3}$.
- Un calcul lent laisse l'ancien résultat affiché jusqu'au nouveau.

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| exacte | la construction du cours s'arrête | WEB21, en partie : l'énoncé travaillé existe, et le type est connu. WEB22, en partie : la carte a sa phrase, est entre deux blocs du chapitre et n'est placée qu'une fois ; l'activité est déclarée, sa page et sa vignette existent |
| exacte | le moteur l'écrit | WEB24, et l'ordre de la page « Activités » |
| exacte, si le cours a ces tests | un test échoue | WEB17, WEB18 et WEB25, en partie : les valeurs annoncées, les rangs et les contre-exemples que les tests citent |
| exacte, dans un chapitre | la construction du cours s'arrête | WEB26, en partie : une question posée par `::: quiz` a une bonne réponse et une explication |
| aucune | un humain ou un agent ouvre la page | tout le reste |

Le moteur ne lit pas les pages d'activité : il ne voit ni un rappel qui n'est plus celui du
cours, ni un essai dont le texte est faux, ni une réponse de quiz sans explication.

Il ne lit pas non plus ce qu'un lecteur voit d'un chapitre : WEB27 à WEB30 et WEB15 sont
jugées sur les pages construites. Ce qui dépasse la largeur d'un téléphone sera mesuré
(ocots/doc-engine#136). Un vrai téléphone, un lecteur d'écran et un vidéoprojecteur restent
des essais de l'auteur : un audit les met dans « Non vérifié ».
