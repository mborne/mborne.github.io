---
type: Index
description: Typologie des pages du site (concept, guide pratique, outil, panorama...) inspirée d'OKF, avec la liste des pages regroupées par type.
search:
    exclude: true
---

# Types de page

Chaque page du site porte un **type** dans son en-tête YAML (champ `type`), inspiré de l'[Open Knowledge Format (OKF)](../ia/llm/okf/index.md). Ce type est généralement repris comme premier tag de la page pour permettre de retrouver les pages de même nature.

## Typologie

| Type                     | Usage                                                                                          |
| ------------------------ | ---------------------------------------------------------------------------------------------- |
| Site                     | Page d'accueil du site.                                                                        |
| Thème                    | Page d'accueil d'un thème (Programmation, Architecture, DevOps, DevSecOps, IA, Documentation). |
| Rubrique                 | Page d'accueil d'une sous-section d'un thème, renvoyant principalement vers d'autres pages.    |
| Index                    | Page construite principalement par des listes de tags (outils, tags, types).                   |
| Concept                  | Explication d'une notion (programmation, réseau, DevOps, IA...).                               |
| Point de vue             | Réflexion argumentée, prise de recul ou position défendue sur un sujet.                        |
| Patron de conception     | Fiche d'un patron de conception.                                                               |
| Outil                    | Fiche d'un outil ou d'un service (aide-mémoire, installation, utilisation).                    |
| Langage de programmation | Fiche d'un langage de programmation.                                                           |
| Guide pratique           | Procédure pas à pas pour réaliser une tâche.                                                   |
| Bonnes pratiques         | Recommandations sur un sujet.                                                                  |
| Tutoriel                 | TP guidé.                                                                                      |
| Panorama                 | Sélection commentée d'outils ou de ressources sur un thème.                                    |
| Retour d'expérience      | Enseignements tirés d'expérimentations.                                                        |
| Exemple de code          | Présentation d'un dossier d'exemples de code.                                                  |
| Information légale       | Page présente par obligation légale (mentions légales, cookies).                               |
| Journal                  | Historique des évolutions groupé par date.                                                     |
| Document                 | Type de repli, lorsqu'aucun autre type ne convient.                                            |

## Rédaction assistée par IA

Les pages rédigées avec l'aide d'une IA portent dans leur en-tête le champ `generated` d'OKF, qui précise le modèle utilisé (ex : `by: Claude (Opus 5.5)`). Elles sont signalées par le badge « Rédaction assistée par IA » affiché avant les tags (le modèle est indiqué au survol).

## Pages par type

<!-- material/tags types -->
