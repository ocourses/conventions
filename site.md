<!-- LTeX: language=fr-FR -->

# Règles de rédaction — pages interactives d'un cours

Une page interactive fait manipuler, jouer ou répondre, là où le polycopié fait
lire. Ces règles servent à ce qu'un étudiant retrouve les mêmes gestes d'un
cours à l'autre, et à ce qu'on ne réinvente pas une page à chaque fois.

Prérequis : [`communes.md`](communes.md), pour la langue
([C1](communes.md#c1--langue-et-registre)) et les notations
([C2](communes.md#c2--cohérence-terminologique-et-notationnelle)). Les règles
propres au LaTeX (macros, labels, listes) ne s'appliquent pas ici.

> **C'est un guide.** Chaque règle s'ouvre sur son **principe**, en gras : c'est
> lui qu'on suit. Ce qui vient après dit comment on l'a tenu jusqu'ici ; les
> tailles et les durées sont des repères. Quand une page demande autre chose, on
> garde le principe, on change le moyen, et le guide du cours le dit en une
> ligne.

### Deux façons d'offrir des pages interactives

| | **Un site séparé** | **Des activités dans le cours** |
|---|---|---|
| Exemple | `automatique`, `mesure-integration`, calcul différentiel | `demo-course` |
| Pour | un polycopié en PDF, qui n'a pas de site | un cours fait avec [`doc-engine`](https://github.com/ocots/doc-engine), qui a déjà le sien |
| On y entre par | un accueil, avec son catalogue | une carte dans le chapitre, ou la page « Activités » |
| Une page | un module, affiché par un gabarit commun | une page complète, ouverte par-dessus le cours ou seule |
| Briques | [`site-kit`](https://github.com/ocourses/site-kit), monté dans `site/socle/` | `site-kit`, monté dans `render/site-kit/`, aux couleurs de `design-tokens` |
| Règles | [WEB1 à WEB20](#toute-page-interactive) | les mêmes, et [WEB21 à WEB24](#les-activités-dun-cours) |

Un nouveau cours fait avec `doc-engine` prend la seconde. Quand une règle se
tient autrement dans l'une et dans l'autre, elle le dit sous **Site séparé** et
**Activité** ; sinon, elle vaut pour les deux. Les jeux et les quiz ont en plus
[leurs règles](#les-jeux-et-les-quiz), où qu'ils soient.

> **État.** `WEB1`–`WEB20` viennent des trois sites séparés. `WEB21`–`WEB25`
> viennent d'un essai de deux activités, un atelier et un jeu. `WEB26` est écrite
> avant tout quiz. Tout reste à relire avec l'auteur.

**Versions.** Un nom de brique (`champ()`, `verifieCours`) s'entend dans la
version de `site-kit` que le cours épingle : v0.1.0 au moins pour un site séparé,
v0.6.0 pour des activités, avec `doc-engine` v0.4.0 et `design-tokens` v0.19.0. Une
relecture cite la version des conventions **et** celle de `site-kit`.

**Ce qui vérifie une règle** est dit à la fin de chacune : un test de `site-kit`,
un test du cours, le moteur du cours, ou la relecture.

**Ce qui reste dans le cours.** Le guide du cours (`site/CONVENTIONS.md` d'un
site séparé, la documentation du dépôt sinon) ne garde que ses arbitrages : le
rôle de ses couleurs
([WEB11](#web11--une-couleur-un-rôle-défini-par-le-cours)), ses notations, ses
briques propres, et ce qu'il fait autrement qu'ici.

Identifiants : `WEB1`, `WEB2`, … (voir [`README.md`](README.md#citer-une-règle--épingler-la-version)).

---

# Toute page interactive

## WEB1 — Un cadre commun, sans copie modifiée

**Toutes les pages d'un cours ont le même cadre, et il vient des dépôts
partagés.** On sait toujours où l'on est, comment revenir, et où sont les
réglages. Ce qu'un cours ajoute passe par les points d'extension prévus, jamais
par une copie modifiée d'un fichier partagé.

Une page qui fait régler une figure a, à gauche, une boîte à onglets (« À
essayer », « Ce que dit le cours ») et, à droite, les réglages et la figure. Un
onglet sans contenu n'est pas montré. L'en-tête a deux lignes : d'où l'on vient,
puis le titre.

**Site séparé.** `index.html` et `illustration.html` sont des **copies exactes**
des modèles du socle (`socle/modeles/`) ; le reste passe par `site.config.js`,
les modules d'illustration, `css/cours.css`, `pagesDuTheme` et les sections
`#theme-<id>` de l'accueil. Un cours qui greffe un bloc sur l'accueil (le
simulateur d'automatique) garde son `index.html`, construit sur le modèle.

- L'en-tête donne « ← Accueil · thème », puis le titre et sa source, tirés du
  catalogue.
- « ← Page précédente » et « Page suivante → » suivent l'ordre du catalogue
  ([WEB16](#web16--le-catalogue-suit-lordre-du-poly)). Le retour à l'accueil
  revient à la carte de la page quittée.
- « ← Accueil » s'écrit ainsi sur **toutes** les pages, y compris celles que le
  cours écrit lui-même.

**Activité.** La page est écrite par le cours, avec les feuilles et les briques
partagées ; son en-tête et ses deux ouvertures sont décrits dans
[WEB23](#web23--une-page-complète-ouverte-par-dessus-le-cours).

Vérifié par : `verifieModeles` et `verifieCours` (tests d'un site séparé) ;
relecture pour une activité.

## WEB2 — Tout tient dans la fenêtre sur grand écran

**Le lecteur voit ensemble ce qu'il règle et ce qui change.** Sur grand écran,
une page qui fait régler une figure tient donc dans la fenêtre, et ses cartes ne
défilent pas. Si le contenu ne tient pas, on réduit les figures, pas la
lisibilité du texte.

- « Grand écran » : au-delà de 900 px de large et 620 px de haut. La page prend
  alors la hauteur de la fenêtre (1000 px au plus), et la boîte de gauche celle
  de la colonne de droite.
- Entre 900 et 1200 px de large, si le contenu ne tient plus, seule la zone de
  l'illustration défile, jamais la page entière.
- Sur un écran plus petit, une seule colonne, qui défile normalement ; la figure
  passe avant le texte du cours. Une figure n'y prend pas toute la hauteur : son
  réglage ou son verdict reste visible à côté d'elle.
- Les actions de l'en-tête restent sur une ligne ; c'est le titre qui cède.

Une page qui se lit de haut en bas (un quiz, une suite de questions) peut
défiler : chaque question tient alors dans la fenêtre avec sa réponse.

Vérifié par : la feuille de `site-kit` ; relecture aux tailles de
[WEB20](#web20--vérifier-avant-de-livrer).

## WEB3 — Les canevas remplissent leur carte, et ce sont eux qui cèdent

**Quand la place manque, la figure rétrécit, pas le texte.** Un canevas se crée
par `toile()` : un repère orthonormé garde ses proportions et se centre, les
autres s'étirent. On ne lui fixe pas de hauteur en pixels. Une carte de colonne
ne descend pas sous la hauteur de son texte.

Vérifié par : relecture ; lint possible (hauteur en pixels sur un canevas).

## WEB4 — La mise en page par les classes du socle

**On compose avec les dispositions qui existent avant d'en écrire une.**
`site-kit` a `.grille-2` (deux cartes côte à côte), `.deux-colonnes` (deux cartes
empilées à gauche, une sur toute la hauteur à droite) et la rangée `principale`
(deux fois plus haute). Un contenu annexe va dans un bloc `repliable()`, fermé
par défaut. Une disposition propre à un cours est dans sa feuille de style, et
son guide la décrit.

**Un choix qui modifie toute la page** (le système, la suite, l'étape) se fait
par des boutons radio au-dessus des cartes qu'il modifie (`barreOutils`,
`choixRadios`), pas dans l'une d'elles.

Vérifié par : le contrat JS ↔ CSS de `site-kit` (toute classe posée par une
brique existe dans sa feuille) ; relecture.

## WEB5 — Une mise en page qui ne bouge pas quand une valeur change

**Pendant un geste ou une animation, seul ce qu'on règle bouge.** Un texte qui
affiche une valeur ne change ni de largeur ni de nombre de lignes, et la figure
voisine ne change pas de taille.

- **Un nombre garde sa largeur pendant le geste** : ni le « − » qui apparaît,
  ni une décimale ou un chiffre de plus ne font bouger ce qui le suit. La forme
  dépend de ce que fait la grandeur :

  | La grandeur… | Forme | Fonctions de `format.js` |
  |---|---|---|
  | varie dans une plage connue (réglage, aire, intégrale) | virgule fixe | `latexNombreFixe`, `latexPositifFixe`, `latexComplexeFixe`, `latexMatriceFixe` |
  | traverse plusieurs ordres de grandeur (erreur, écart qui tend vers 0) | notation scientifique **à largeur fixe** : signe réservé, mantisse à décimales fixes, exposant à largeur fixe | `nombreScientifique` (texte) ; `latexScientifiqueFixe` (LaTeX, v0.3.0) |
  | ne change pas pendant le geste | la forme la plus courte | `latexNombre`, `texte`, `latexNombreFinal` |
  | est une étiquette d'axe | mêmes décimales pour toutes ; scientifique aux extrêmes | `etiquettesAxe` |
  | s'écrit dans un journal (ligne ajoutée, jamais réécrite) | libre | `texte`, `nombreCourt` |

  Le seuil entre virgule fixe et notation scientifique est celui de `site-kit` :
  moins de 10⁻³ ou au-delà de 10⁵. Une notation scientifique dont la largeur
  varie (`latexScientifique`, `nombreCourt`) ne convient pas à une valeur qui
  bouge.
- Quand la phrase elle-même change (nom du cas, verdict), on réserve sa
  **hauteur** (`.verdict`, `.bloc-maths`, rangée `hauteur-fixe`). Si elle porte
  une valeur qu'on suit des yeux, cette valeur va plutôt dans une formule ou un
  tableau à part, de largeur fixe.
- Un élément qui n'a de sens que dans un mode reste en place, grisé ou vide.
- Un texte ou un tableau qui change se construit à part, puis remplace l'ancien
  d'un coup (`replaceChildren`) : le vider d'abord étire le canevas voisin.

Vérifié par : relecture, au glisser ; test de `site-kit` sur la largeur des
fonctions « fixes » du tableau (`tests/format.test.js`).

## WEB6 — Un seul corps de texte, des formules du même corps

**Tout ce qui se lit est au même corps**, celui de `site-kit` (`--taille-texte`) : le cours, les
essais, les notes, les verdicts, et les formules. Une légende ou une étiquette
d'axe peut être un cran plus petite, le même partout. Les tailles sont dans les
feuilles de style, jamais dans un module.

Vérifié par : la feuille de `site-kit` ; lint possible (`font-size` dans un
module).

## WEB7 — « Ce que dit le cours » énonce, sans démontrer

**La page rappelle l'énoncé qu'elle fait travailler, au plus près du cours et
avec ses notations, sans démonstration.** Le lecteur n'a pas à quitter la page
pour savoir de quoi elle parle.

- Une énumération de cas est une liste à puces.
- Une formule qu'on retient va **seule sur sa ligne**, centrée (`$$…$$`), entre
  deux phrases qui l'introduisent et la commentent ; les petites formules de
  commentaire restent dans le texte.

**Site séparé.** Le rappel est l'onglet « Ce que dit le cours » (`rappel` du
module), et la source est sous le titre.

**Activité.** Un lien mène à l'énoncé dans le cours. Quand l'énoncé change dans
le cours, le rappel change avec lui.

Vérifié par : relecture.

## WEB8 — Les notations du poly, les opérateurs en romain

**Les notations sont celles du texte que la page fait travailler**
([C2](communes.md#c2--cohérence-terminologique-et-notationnelle)), dans le texte
comme sur les figures. Tout opérateur s'écrit en romain, jamais en italique
(`\det`, `\log`, `\operatorname{tr}`, `\mathrm d\mu`…) ; sur un axe, on passe des
segments `[['tr ', false], ['A', true]]`.

Vérifié par : relecture ; les notations propres à un cours sont dans son guide.

## WEB9 — Typographie française, à l'affichage

**La typographie est celle du texte affiché**, puisqu'il ne passe pas par LaTeX.
Pour une page en français :

- Espaces insécables avant « : », « ; », « ! », « ? » et à l'intérieur des
  guillemets : `typographie()` et `rendTexte()` les posent. La ponctuation qui
  suit une formule reste collée à elle.
- Guillemets « … » et apostrophe **’** dans les textes affichés. C'est l'inverse
  des sources LaTeX ([C4](communes.md#c4--typographie)), où l'apostrophe est `'`.
- Nombres à la française : `2{,}5` dans une formule (`latexNombre`), jamais une
  virgule nue. Une saisie accepte la virgule et le point.

Une page dans une autre langue suit la typographie de cette langue.

Vérifié par : les tests de `typographie`, `rendTexte` et `format.js` ; lint
possible (apostrophe droite dans un texte affiché).

## WEB10 — Une figure se lit avec sa légende en bulle

**Toute figure qui a plus de deux éléments à expliquer a sa légende à portée de
main** : des pastilles (ligne, tirets, point, cercle, flèche, aplat) et ce que
chacune représente. Jamais de longue phrase de légende sous la figure.

- D'ordinaire, dans la bulle « i » en haut à droite de la carte (`boutonInfo`),
  avec ce qu'on peut faire à la souris.
- Écrite sur une ligne au-dessus de la figure, quand il faut la lire pour savoir
  quoi faire, comme dans un jeu.

Vérifié par : relecture.

## WEB11 — Une couleur, un rôle défini par le cours

**Une couleur dit toujours la même chose dans un cours.** Aucune n'est écrite en
dur : tout passe par les variables communes, qui ont une valeur claire et une
valeur sombre. Les canevas les lisent par `couleurs()` et se redessinent au
changement de thème.

- Chaque variable a **un seul rôle**, le même sur toutes les pages. Le guide du
  cours en donne le tableau (« Condition initiale : `--perturbation` », « Limite :
  `--equilibre` »…).
- `--alerte` ne sert qu'à ce qui échoue ou est instable, jamais à distinguer des
  courbes. Des séries comparées prennent `--serie-1` à `--serie-4`, qui n'ont pas
  d'autre rôle.
- **Rappels croisés** : un même objet a la même couleur dans toutes les figures
  de la page.
- La couleur ne porte jamais seule une information : la forme du point, le trait
  ou le texte la disent aussi.
- Une carte n'a ni liseré coloré ni fond teinté ; seul un verdict a son liseré.
  Les bulles ont `--fond-bulle` et `--bord-bulle`.

**Site séparé.** Les variables sont celles de `theme.css` ; un module se redessine par
`outils.surTheme`.

**Activité.** Les mêmes rôles, aux couleurs du cours : `theme-ocots.css` à la
place de `theme.css`. La page suit le thème choisi sur le site.

Vérifié par : le contrat JS ↔ CSS de `site-kit` ; lint possible (couleur
littérale dans une feuille du cours ou dans un module).

## WEB12 — Le glossaire du poly, déclaré par chaque page

**Un terme défini dans le cours n'est pas redéfini dans la page : on y montre la
définition du cours.** Un terme que le cours ne définit pas s'explique par
`infobulle()`.

**Site séparé.** Le glossaire du cours (`glossaire` de `site.config.js`) reprend
la définition au plus près du poly, avec sa source. Une page déclare dans
`termes` ceux qu'elle emploie ; leur première occurrence est soulignée, avec la
définition en infobulle. Un texte construit par l'illustration passe par
`outils.glossaire(element, termes)`. Un terme du poly qui manque s'ajoute au
glossaire.

**Activité.** Pas de second glossaire : le cours a déjà son index. Un lien mène à
la définition.

Vérifié par : `verifieCours` (chaque terme déclaré est au glossaire) ; relecture
pour une activité.

## WEB13 — Deux mémoires : l'URL pour l'expérience, le navigateur pour le confort

**Ce qu'on peut vouloir montrer à un autre est dans l'adresse ; ce qui ne
regarde que le lecteur est dans son navigateur.** Un réglage va dans l'une des
deux, et dans une seule.

- **L'URL** : les paramètres mathématiques, le cas, le point choisi. Un
  aller-retour par l'URL ne change pas le résultat (10 chiffres significatifs).
- **Le navigateur** : le mode d'animation, les blocs repliés, l'onglet ouvert. La
  page marche sans stockage (navigation privée).
- **Ni l'un ni l'autre** : le zoom d'une courbe, une partie en cours. Un jeu ou
  un quiz court repart du début ; un long peut garder l'avancement dans le
  navigateur.
- Une valeur lue d'un mauvais type, non finie ou hors des choix permis est
  remplacée par la valeur par défaut : la page reste cohérente.
- Tout l'état d'une page tient en un endroit : « Réinitialiser » et les essais
  passent par une même fonction (`applique(etat)`), qui redessine tout.

**Site séparé.** Ces deux mémoires sont `etat` et `preferences` du module ; l'état
courant est dans `outils.etat`.

Vérifié par : tests de `site-kit` (`lisEtat`, `versRecherche`, `Preferences`) ;
`verifieCours` pour un site séparé ; relecture pour l'état oublié.

## WEB14 — Plusieurs moyens de régler une valeur, dont le clavier

**Tout ce qui se fait à la souris se fait aussi au clavier et au doigt.** Une
grandeur réglable passe par `champ()` : un curseur, des boutons ▲ ▼ (un pas rond,
qui se répète maintenu) et la saisie au clavier (↑ ↓ d'un pas, PageHaut, PageBas
ou Maj pour dix pas). Une boîte de nombre seule reçoit les mêmes boutons par
`ajoutePas()`. Une grandeur qui se divise plus qu'elle ne se soustrait (une
tolérance, un pas) a un curseur logarithmique (`echelle: 'log'`).

- **Un geste dont l'effet ne se voit pas sur la figure est dit.** Une phrase
  sous le canevas, dans sa carte, donne la consigne tant qu'aucun geste n'a eu
  lieu, puis dit ce que le dernier geste a fait (« Le point 4 rejoint le bloc
  {4, 5}. »). Sa place est réservée ([WEB5](#web5--une-mise-en-page-qui-ne-bouge-pas-quand-une-valeur-change)),
  et la cible se dit par son contenu, pas par son numéro. Ce n'est pas la
  légende ([WEB10](#web10--une-figure-se-lit-avec-sa-légende-en-bulle)) :
  elle dit ce qu'on *peut* faire, la phrase dit ce qu'on *vient* de faire. Un
  clic dont l'effet se voit sur la figure n'en a pas besoin.
- Un point qu'on fait glisser se saisit par `glisse()` (souris et tactile) ; le
  curseur dit ce qui se saisit (`.saisissable`) ou se clique (`.cliquable`).
- Un point qui se colle à un lieu remarquable (axe, parabole Δ = 0, droite
  ap = 1) prend une valeur **exacte**, calculée par une fonction pure et
  testée : Δ vaut 0, pas 10⁻³.
- Les onglets se parcourent aux flèches ; les bulles s'ouvrent au focus et se
  ferment avec Échap ; un bouton qui ne porte qu'un symbole a un `aria-label`,
  et un verdict qui change est annoncé (`role="status"`).
- Le zoom d'une courbe temporelle : molette autour du curseur, glisser pour
  déplacer, boutons +, −, ↺ ; le temps reste ≥ 0.
- **Remettre aux valeurs de départ s'écrit « ↺ »** (`bouton-lien`), avec un
  `aria-label` et un `title` qui disent ce qui est remis : « Valeurs par
  défaut », « Zoom initial ». Si l'action efface aussi la mémoire du navigateur
  ([WEB13](#web13--deux-mémoires--lurl-pour-lexpérience-le-navigateur-pour-le-confort)),
  elle demande confirmation. Un seul sens de « ↺ » par page : si une page a aussi
  à relancer une simulation depuis sa condition initiale, ce bouton garde un
  libellé en toutes lettres (« Réinitialiser »).

Vérifié par : tests de `site-kit` (`champ`, `ajoutePas`, onglets, infobulles) ;
tests du cours pour l'aimantation ; relecture au clavier.

## WEB15 — Une animation sobre, et pas de calcul qui fige le geste

**Ce qui bouge montre quelque chose, et le lecteur peut toujours l'arrêter.**

- On n'anime que ce qui bouge ; une figure immobile n'est pas redessinée à
  chaque image. `prefers-reduced-motion` est respecté : rien ne bouge
  (`outils.mouvementReduit` dans un site séparé) tant que le lecteur ne lance pas
  lui-même l'animation.
- **Dans une activité, le lecteur a la main** : une grandeur qui parcourt une
  suite ou le temps peut s'animer en boucle, avec une courte pause, par une case
  « animer » ; toucher au curseur l'arrête.
- **Une illustration sans réglage**, dans la page du cours ou un transparent, peut
  démarrer seule. Elle a un bouton pause visible, utilisable au clavier. Elle
  s'arrête hors de l'écran, et montre son image finale si le lecteur a demandé
  moins de mouvement. Dans un cours, `animation` (`ocots-interactive.js` de
  `design-tokens`) fait tout cela.
- Ce qui se recalcule lentement ne s'efface jamais : l'ancien résultat reste
  affiché pendant le calcul, le nouveau apparaît en fondu (350 ms, sans fondu
  si le mouvement est réduit), et un calcul relancé abandonne le précédent.
- Ce qui ne dépend que des paramètres est gardé en mémoire, car le dessin peut
  être refait à chaque image.

Vérifié par : relecture ; `scripts/fumee.py` de `site-kit` pour les erreurs.

## WEB16 — Le catalogue suit l'ordre du poly

**On présente les pages dans l'ordre du cours**, puis par difficulté : jamais un
objet avant la section qui le définit, ni un exercice qui suppose une page encore
à venir. Une page qui couvre deux sections se place à la première.

**Site séparé.** Cet ordre est écrit dans le catalogue ; c'est aussi l'ordre de
lecture (« Page suivante → »).

**Activité.** La page « Activités » est calculée : l'énoncé travaillé (`about`)
donne le chapitre et la place.

Vérifié par : `verifieCours` (identifiants uniques, parcours bien formé) ; le
moteur pour les activités ; relecture.

## WEB17 — Un essai décrit exactement ce qu'on voit

**Quand une page annonce ce qu'on va voir, on le voit.**

- Un essai fixe **tous** les paramètres dont dépend son texte, pour que le texte
  reste vrai même si le lecteur a déplacé un curseur ; s'il le faut, il fixe
  aussi des préférences.
- Son texte disparaît, ou reste vrai, quand les réglages ne sont plus les siens.
- Le point de départ reste visible dans le cadre de la figure.
- Un essai qui demande de se déplacer part d'un **cas voisin** et laisse faire
  le déplacement (« Depuis n = 5, augmentez n »).
- Toute affirmation (nature, valeur, verdict) est **vérifiée par calcul** avant
  d'être écrite, par un test du cours.

Vérifié par : `verifieCours` (réglages et préférences d'un essai connus, du bon
type) ; tests du cours pour les affirmations.

## WEB18 — Le code du cours : testé sous Node, sans effet à l'import

**Les calculs d'une page sont séparés de son affichage, et testés contre le
cours** (valeurs, ensembles, aimantation, contre-exemples). Le module qui les
porte se charge sous Node, sans navigateur : il ne touche pas au DOM quand on
l'importe.

Le code est dans la langue du cours (noms et commentaires), commenté au niveau du
fichier voisin.

**Site séparé.** Le module d'illustration porte les deux : il exporte ses
fonctions mathématiques et n'affiche rien avant `monte`.

**Activité.** Les calculs sont dans un module à part, que les pages importent.

Vérifié par : `verifieCours` (charge chaque module sous Node) ; tests du cours.

## WEB19 — Une brique du socle plutôt qu'une copie

**Ce qui sert à deux cours est partagé, et s'améliore là où il est partagé.**
Avant d'écrire une brique, on cherche dans `site-kit`. S'il en a une qui ne
suffit pas, on l'améliore par une PR chez lui, et le cours monte de version ; on
ne la recopie pas. Une brique propre à un cours y reste, dans un fichier à elle,
jusqu'à ce qu'un second cours en ait besoin.

Vérifié par : relecture ; `scripts/verifie-cours.py` de `site-kit` (les tests des
cours tournent avec son code).

## WEB20 — Vérifier avant de livrer

**On ouvre la page comme un étudiant l'ouvrira, y compris de travers.**

1. Les tests du cours passent, et `git diff --check` ne dit rien.
2. Trois écrans : un ordinateur, une fenêtre basse, un téléphone. Rien ne déborde,
   rien ne se cache, et [WEB2](#web2--tout-tient-dans-la-fenêtre-sur-grand-écran)
   est tenue. Repères : 1504 × 856, 1504 × 600, 390 × 844, et 1200 × 800 pour une
   page à deux colonnes.
3. Aucune erreur JavaScript.
4. Recharger après un réglage : le réglage revient. Mettre une valeur absurde
   dans l'URL : la page reste cohérente.
5. Cliquer chaque « Essayer », ou jouer chaque tour, **mauvais coups compris** :
   la page montre ce qu'elle annonce.
6. Faire le tour de la page au clavier.
7. Les deux thèmes, clair et sombre, si l'on a touché aux couleurs.

**Site séparé.** Les tests sont ceux de `npm test` dans `site/`.

**Activité.** On vérifie les deux ouvertures
([WEB23](#web23--une-page-complète-ouverte-par-dessus-le-cours)), et le PDF autour
de la carte ([WEB22](#web22--une-carte-est-amenée-par-une-phrase)).

Vérifié par : la CI du cours pour le point 1 ; la relecture pour les autres.
`scripts/fumee.py` de `site-kit` cherche les erreurs JavaScript sur une liste de
pages, et `scripts/styles-calcules.py` compare deux versions d'un site.

---

# Les activités d'un cours

Elles sont déclarées dans `content/activities.toml` ; le moteur en tire les
cartes, la page « Activités » et les liens du PDF et des transparents.

## WEB21 — Une activité se fait, une figure se regarde

**Une activité donne au lecteur quelque chose à décider ; sinon, c'est une
figure.** Une figure se regarde dans le fil du texte, presque sans réglage, et
elle est numérotée. Une activité demande de régler, de chercher ou de répondre :
il lui faut de la place et quelques minutes.

- Elle fait travailler **un énoncé** du cours (`about`), et d'abord une seule
  difficulté de cet énoncé.
- Le cours se lit **sans elle** : aucune définition, aucun résultat, aucune
  méthode exigée n'est seulement dans une activité.
- Sa carte dit ce qu'on y fait : **Manipuler** (régler et observer), **Jouer**
  (relever un défi), **Se tester** (répondre).

Vérifié par : le moteur (énoncé existant, type connu) ; relecture.

## WEB22 — Une carte est amenée par une phrase

**Une carte n'arrive jamais seule : une phrase dit ce que l'activité apporte de
plus que ce qu'on vient de lire**
([P3](poly.md#p3--une-phrase-damorce-motivée-avant-chaque-boîte)). Les deux sont
dans le même bloc :

```markdown
::: {activity="atelier-epsilon-n"}
Toutes les suites n'entrent pas dans la bande aussi sagement. L'atelier permet
d'en essayer d'autres, et de régler $\varepsilon$.
:::
```

- Le PDF n'a **ni la phrase ni la carte** : les paragraphes autour s'enchaînent
  sans elles, et rien ailleurs ne renvoie à cette phrase.
- On la place là où elle sert : d'ordinaire après l'énoncé et sa figure, ou au
  début des exercices pour s'échauffer.
- Le résumé de la carte dit en une phrase ce qu'on va y faire ou y comprendre,
  pas comment la page est faite. La durée est celle d'un étudiant qui découvre
  l'activité.

Une activité qui n'est placée dans aucun chapitre reste sur la page
« Activités ».

Vérifié par : le moteur (une phrase dans le bloc, une activité placée une seule
fois et entre les blocs du chapitre, page et vignette présentes) ; relecture.

## WEB23 — Une page complète, ouverte par-dessus le cours

**Une activité a son adresse, et l'ouvrir ne fait pas perdre sa place dans le
cours.** Un clic sur la carte l'ouvre par-dessus le cours ; un lien partagé, Ctrl
ou Cmd + clic et un téléphone mènent à la page seule. Les deux ouvertures se
valent.

- **Seule**, la page se comprend sans le cours autour : l'en-tête donne « ← Retour
  au cours », qui ramène à la carte (à la page « Activités » si elle n'est pas
  dans un chapitre), le type, le chapitre et l'énoncé, puis le titre de la carte.
- **Par-dessus le cours**, le lien de retour disparaît : on ferme par ✕, par Échap
  ou par le bouton Retour du navigateur. La page charge pour cela
  `ocots-activity.js` (design-tokens). Un lien vers le cours sort de la fenêtre
  (`target="_top"`).
- Sans KaTeX, les formules restent en LaTeX ; sans JavaScript, la page dit qu'elle
  en a besoin.

Vérifié par : les tests de design-tokens pour la fenêtre ; relecture des deux
ouvertures.

## WEB24 — Dans le PDF et les transparents, un lien

**Une activité n'est ni dans le PDF ni dans les transparents, mais elle ne s'y
perd pas.** Le moteur y écrit « À faire sur le site », le titre et l'adresse : en
note de bas de page dans le PDF, sur la première diapositive de l'énoncé dans les
transparents.

- On n'écrit pas ce lien à la main. Il lui faut l'adresse du site (`site`, dans
  `content/metadata.toml`) ; sans elle, le PDF ne donne que le titre.
- Une activité **n'est pas numérotée** : on la cite par son titre.
- Elle peut n'exister que dans une langue : sans titre dans l'autre, ni la carte
  ni le lien n'y paraissent.

Vérifié par : le moteur, et ses tests.

---

# Les jeux et les quiz

## WEB25 — Un jeu où perdre apprend quelque chose

**La règle du jeu est l'énoncé, et un coup perdu montre pourquoi.** On gagne en
faisant ce que la définition ou le théorème demande, rien de plus : un $N$ plus
grand que nécessaire gagne, et le jeu le dit.

- **Un coup perdu a sa raison**, la plus concrète possible : un contre-exemple
  calculé pour ce coup (« $u_8$ est hors de la bande ») plutôt que « Faux ». Un
  coup illisible (une lettre, un nombre négatif) n'est pas perdu : on dit ce qui
  est attendu.
- **La figure ne donne pas la réponse avant le coup.** Après, elle la montre.
- **Le verdict est juste** ([WEB18](#web18--le-code-du-cours--testé-sous-node-sans-effet-à-limport)).
  « Pour tout $n \geq N$ » ne se vérifie pas sur les termes affichés : le verdict
  vient d'un raisonnement exact, et la page ne présente jamais quelques cas
  réussis comme une preuve.
- **On prend son temps** : on rejoue autant qu'on veut, sans pénalité. Un
  chronomètre ou un score ne se justifie que si la vitesse est ce qu'on travaille.
- Les tours vont du plus simple au plus fin, et la fin dit ce que l'on vient
  d'établir.

Vérifié par : tests du cours pour les verdicts et les contre-exemples ;
relecture.

## WEB26 — Un quiz qui explique chaque réponse

**On apprend autant de la réponse que de la question.** Chaque réponse a son
explication, la bonne comme les mauvaises : pourquoi elle est juste, ou quelle
erreur y mène.

- Une mauvaise réponse est une **erreur que font les étudiants** (quantificateurs
  échangés, hypothèse oubliée), pas un piège de lecture.
- La question porte sur le sens d'un énoncé ou le choix d'une méthode ; un calcul
  long reste un exercice.
- Le quiz ne note pas : il peut dire combien de réponses sont justes, mais rien
  n'est envoyé.

Vérifié par : relecture.
