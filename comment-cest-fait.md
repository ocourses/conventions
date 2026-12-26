<!-- LTeX: language=fr-FR -->

# Comment ce cours est fait

*[English version](comment-cest-fait.en.md)*

Ce texte s'adresse au **lecteur** d'un cours — étudiant ou simple curieux. Il
explique comment le cours est écrit, relu et mis à jour. Les documents qu'il
cite sont publics : chacun peut aller y voir le détail.

## Des règles écrites, ouvertes et versionnées

Le cours n'est pas rédigé au fil de la plume : il suit des règles explicites,
publiées dans ce dépôt, et un gabarit de composition, publié à côté.

- **Les conventions** (ce dépôt) disent quel texte autour des énoncés, dans
  quel ordre, avec quelles notations : le socle commun est dans
  [`communes.md`](communes.md), puis un fichier par support —
  [`poly.md`](poly.md) pour le polycopié, [`slides.md`](slides.md) pour les
  transparents, [`td.md`](td.md) pour les TD, [`exam.md`](exam.md) pour les
  sujets d'examen.
- **Le template** ([`ocots/latex-template`](https://github.com/ocots/latex-template))
  dit comment tout cela se compose : commandes, environnements, rendu.

Le fil conducteur des conventions, en une phrase : on évite d'enchaîner des
énoncés sans texte autour — chaque théorème est amené par une phrase qui dit
pourquoi il arrive, et suivi d'une phrase qui exploite ce qu'il apporte.

Chaque cours **épingle une version** de ces règles : sa propre page « Comment
ce cours est fait » indique laquelle, et c'est celle-ci qui fait foi pour lui
— pas nécessairement la plus récente.

## Une méthode de relecture explicite

Le cours est relu par passes, selon une méthode écrite dans
[`methode.md`](methode.md). En résumé :

- une passe est **soit de forme, soit de fond**, jamais les deux mélangées :
  une passe de forme ne touche pas au fond mathématique ; un changement de fond
  est soumis à l'auteur, parfois après son intégration ;
- le travail avance par **salves** petites et cohérentes, chacune vérifiée, et
  relue par l'agent, avant d'être enregistrée ;
- quelques règles sont **vérifiées par l'outil qui construit le cours** ; les
  autres, souvent les plus importantes, se relisent à l'œil : l'outil ne certifie
  rien ;
- chaque passe laisse une **trace** : ce qui était décidé, ce qui a changé, ce
  qui reste à vérifier.

## Une rédaction assistée d'un agent

La rédaction et les relectures sont menées **avec l'assistance d'un agent
conversationnel**. L'agent propose ; l'auteur décide de ce qui est intégré. Il ne
relit pas pour autant chaque modification dans le détail : une erreur peut lui
échapper, et la signaler est une bonne façon de contribuer.

Chaque changement passe par une *pull request*, qui dit ce qui a changé, pourquoi,
et ce qui a été vérifié. Elle est dans le dépôt de travail du cours, qui n'est pas
public ; le journal du cours, lui, l'est.

Les règles que suivent les agents sont publiées dans
[`ocots/agent-rules`](https://github.com/ocots/agent-rules).

## Plusieurs façons de vérifier, aucune parfaite

Rien ne garantit qu'un cours est sans erreur. Plusieurs moyens augmentent la
confiance, chacun à sa manière :

- les **démonstrations rédigées**, que l'on peut relire et refaire ;
- pour une partie des énoncés, une preuve en **Lean**, vérifiée par
  ordinateur ;
- des **modèles**, qui vérifient les hypothèses d'un énoncé, et des
  **contre-modèles**, qui montrent qu'on ne peut pas retirer l'une d'elles ;
- des **calculs et des figures** que l'on peut relancer.

Lean vérifie la preuve de l'énoncé *formel* ; il ne sait pas si cet énoncé dit
la même chose que la phrase du cours. L'auteur ne relit pas systématiquement
cette correspondance : comparer les deux est une bonne façon de contribuer.

## Un cours ouvert, qui évolue

Le cours n'est pas figé : il est corrigé et complété au fil des versions, et son
journal dit ce qui a changé. L'idée est d'être le plus transparent possible,
pour que chacun puisse relire, refaire et reproduire.

**Une erreur, un oubli, un résultat que vous n'arrivez pas à reproduire ?**
Ouvrez une *issue* dans le dépôt public du cours, dont l'adresse est sur le site
et dans le PDF. Indiquez si possible la page et la section. Même un doute ou une
question est utile, et il n'est pas nécessaire de proposer une correction.
