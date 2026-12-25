<!-- LTeX: language=fr-FR -->

# Versions et journal

Comment un cours change de version, et comment on le dit aux étudiants. Lire d'abord
[`communes.md`](communes.md). Un cours en LaTeX reste sur la version 2, qui n'a pas de
règle à ce sujet.

Une version est un tag `vX.Y.Z` posé sur `main`. Le moteur
([`doc-engine`](https://github.com/ocots/doc-engine)) en tire le numéro et l'affiche avec
l'année et un lien vers le journal : on ne l'écrit nulle part à la main.

**Le lecteur** du journal est un étudiant qui a déjà le cours, souvent imprimé. Il se
demande une chose : est-ce que ma feuille est encore bonne ?

C'est un guide. Un cours qui s'écarte d'une règle pour une bonne raison reste tel quel, et
la raison est écrite dans la source.

---

### VC4 — Le journal dit à l'étudiant ce qui change pour lui

Le fichier `content/journal.md` a une entrée par version, `## X.Y.Z`, la plus récente en
haut. Les changements pas encore publiés vont sous `## À venir`, au moment où on les fait :
à la publication, il ne reste qu'à relire l'entrée et à remplacer ce titre par le numéro.

Une entrée est en français courant. Elle dit **où** regarder, **ce qui** change, et ce que
l'étudiant doit **faire** s'il a l'ancienne version. Ce qui ne se voit pas dans le cours
(outils, réglages, fichiers déplacés) n'y est pas.

> Avant : « Corrections dans le TD 1. »
>
> Après : « **TD 1, exercice 2, question 3** : l'énoncé demandait de montrer que la suite
> est croissante ; elle est décroissante. Corrigez votre feuille si vous l'avez imprimée
> avant cette version. »

- **Une erreur est dite telle quelle** : ce qui était faux, puis ce qui est juste. Un
  étudiant l'a peut-être apprise. Si elle a été signalée dans une issue publique, l'entrée
  la lie.
- **Un changement de numéros est dit** : si l'exercice 1.4 devient le 1.5, les notes prises
  en cours ne renvoient plus au bon endroit.
- **Celui qui a signalé une erreur est remercié**, par son nom seulement s'il l'a accepté.

Ces points appliquent à un cours les règles `OPN1`, `CTB3` et `CTB4` des
[documents ouverts](https://github.com/ocots/agent-rules/blob/main/open-documents.md).

### VC2 — Le numéro dit où en est le cours

| Ce qui arrive | Numéro |
|---|---|
| le cours se construit : un chapitre, un TD ou un TP de plus | `0.1.0`, `0.2.0`… |
| le cours est complet pour la première fois | `1.0.0` |
| une erreur ou une coquille est corrigée en cours d'année | correctif : `1.0.1` |
| la rentrée, sans changement de contenu | correctif : `1.0.2` |
| la rentrée, avec un contenu qui a changé | mineure : `1.1.0` |
| le plan du cours change | majeure : `2.0.0` |

Il y a **une version à chaque rentrée**, même si rien n'a changé : elle porte la nouvelle
année, et l'étudiant sait que le cours qu'il lit est bien celui de son année.

**Seule la version de l'année est en ligne** : la suivante la remplace, à la même adresse.
Un étudiant qui arrive par un vieux lien ou par une recherche tombe ainsi sur le bon cours.
Les anciennes versions restent dans l'historique du dépôt public, et leurs entrées dans le
journal.

Le numéro situe le cours, il ne promet rien de plus : c'est le journal qui dit si une
feuille est encore bonne.

### VC5 — La rentrée se prépare en quatre gestes

1. Changer `year` dans `content/metadata.toml`.
2. Écrire l'entrée du journal, même courte : « Année 2027-2028. Le contenu ne change pas. »
3. Fusionner.
4. Poser le tag sur `main`.

L'entrée vient avant le tag, parce que la construction d'une version sans entrée échoue.

Les notes, les listes et les copies de l'année passée ne sont jamais dans le dépôt, ni
avant ni après la rentrée : les ranger ailleurs, et les supprimer quand leur durée de
conservation est passée.

---

## Ce qui est vérifié

| Garantie | Ce qu'elle veut dire | Ce qu'elle couvre |
|---|---|---|
| exacte, par le moteur | la construction s'arrête | VC4, en partie : une version a son entrée dans le journal |
| exacte, par le moteur | la publication le fait | VC2, en partie : la nouvelle version remplace l'ancienne en ligne |
| signalée, par le moteur | un avertissement, la construction continue | VC4, en partie : il y a une entrée « À venir » hors version, et le journal est traduit si le cours l'est. VC5, en partie : `year` est rempli |
| aucune | un humain ou un agent relit | tout le reste : ce que dit l'entrée, le choix du numéro, l'année mise à jour |

Le moteur ne voit pas qu'une entrée est vide, ni que `year` est resté celui de l'an dernier.
