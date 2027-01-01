---
type: Site
description: "Conventions de rédaction du site : organisation des fichiers, structure des pages, métadonnées inspirées d'OKF, vocabulaire de tags et liens."
---

# Conventions

Cette page décrit les conventions suivies par les pages du site. Elles s'appliquent aussi bien aux contributions humaines qu'aux agents IA (le fichier `AGENTS.md` du [dépôt](https://github.com/mborne/mborne.github.io) y renvoie).

## Organisation des fichiers

| Contenu | Emplacement |
| ------- | ----------- |
| Page d'un thème ou d'une rubrique | `docs/<thème>/<rubrique>/index.md` |
| Fiche d'un outil ou d'un langage | `docs/outils/<nom>/index.md` |
| Page complémentaire d'une fiche (guide, concept...) | `docs/outils/<nom>/<sujet>/index.md` (ex : `docs/outils/docker/debug/index.md`) |
| Exemple de code | `docs/outils/<nom>/examples/<exemple>/README.md` |
| Scripts d'installation et utilitaires | À côté de la fiche (ex : `docs/outils/syft/install.sh`) |

- Les pages sont référencées dans le menu (`nav` de `mkdocs.yml`), sauf les fiches outils, accessibles depuis la page [Outils](../outils/index.md) grâce à leurs tags, et les pages du pied de page (mentions légales, cookies).
- Le nom `README.md` est réservé aux dossiers d'exemples de code. Ces dossiers sont exclus du site (plugin `exclude` de `mkdocs.yml`) et liés vers GitHub.
- Une page complémentaire a toujours son sous-dossier : pas de fichier `.md` à côté de `index.md`, ni de dossier intermédiaire sans page d'accueil.
- Une page déplacée conserve son ancienne URL grâce à une redirection (`redirect_maps` de `mkdocs.yml`).

## Structure d'une page

- Un **titre de niveau 1** (`# ...`) qui décrit le sujet de la page. Les libellés du menu sont plus courts : le contexte est donné par le fil d'Ariane.
- Une section **« Points clés »** en tête de page lorsque la page est longue ou qu'elle défend une position.
- Des sections propres au type de page (ex : « Installation » et « Utilisation » pour une fiche outil, « Problème » et « Solution » pour un patron de conception).
- Une section **« Ressources »** en fin de page, avec des liens au format `site - titre` :

    ```markdown
    ## Ressources

    - [github.com - aquasecurity/trivy](https://github.com/aquasecurity/trivy#readme)
    ```

- Les exemples implémentés dans plusieurs langages sont présentés en **onglets**, toujours dans l'ordre **TypeScript, Java, Python, C++, PHP** (un langage non pertinent peut être omis sans changer l'ordre des autres). Le code des exemples est testé.

### Titres

- Fiche d'un outil ou d'un langage : son nom (ex : `# uv`).
- Page complémentaire : `{Outil} - {Sujet}`, avec une majuscule après le tiret (ex : `# uv - Installation de PyTorch avec CUDA`).

### Fiche d'un outil

Une introduction d'une à deux phrases présente l'outil, suivie des sections ci-dessous. Une section sans contenu est omise.

| Section | Contenu |
| ------- | ------- |
| `Cas d'utilisation` | Ce que l'outil permet de faire |
| `Points clés` | Optionnelle : caractéristiques à connaître |
| `Installation` | Paquets, releases, script `install.sh`, systèmes supportés |
| `Configuration` | Optionnelle : authentification, fichiers de configuration |
| `Utilisation` | Commandes courantes, puis liens vers les guides et les exemples |
| `Points d'attention` | Limites, pièges, sécurité |
| `Ressources` | Liens externes |

Un bloc de commandes reste dans la fiche. Une procédure pas à pas devient un guide dans un sous-dossier, lié depuis « Utilisation ».

### Fiche d'un langage de programmation

| Section | Contenu |
| ------- | ------- |
| `Points clés` | Caractéristiques du langage |
| `Installation` | Compilateur, interpréteur, outils de base |
| `Gestion des dépendances` | Gestionnaires de paquets, dépôts publics, construction |
| `Bibliothèques` | Une sous-section par domaine |
| `Exemples` | Exemples de code et expérimentations |
| `Points d'attention` | Versions maintenues, compatibilité |
| `Ressources` | Liens externes |

## Métadonnées

Chaque page commence par un [en-tête YAML](../documentation/markdown/en-tete-yaml/index.md) inspiré de l'[Open Knowledge Format (OKF)](../documentation/markdown/okf/index.md) :

```yaml
---
type: Outil
description: Génération de SBOM pour des images de conteneur ou des dossiers, aux formats CycloneDX et SPDX, à exploiter avec Grype ou Cosign.
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - Sécurité
    - Supply chain
search:
    boost: 2
---
```

| Champ | Obligatoire | Usage |
| ----- | ----------- | ----- |
| `type` | Oui | Type de la page, parmi les [types de page](../types/index.md). |
| `description` | Oui | Une phrase de 80 à 160 caractères, sans Markdown, terminée par un point, qui résume ce que la page apporte. |
| `generated` | Si rédaction assistée par IA | Agent et modèle utilisés (`by: claude-code/claude-opus-5-5`) ou `generated: true` s'il est inconnu (voir ci-dessous). |
| `verified` | Non | Relecture humaine d'une page générée (`- by: human:<identifiant>` et `at: <date>`), champ d'OKF. À renouveler ou à retirer après une modification du contenu. |
| `tags` | Oui, sauf pages du site | Type, domaine et sujets de la page (voir ci-dessous). |
| `search` | Non | Réglages de la recherche (ex : `boost` pour remonter une fiche outil). |

Les pages propres au site (accueil, historique, conventions, mentions légales, cookies, index des tags et des types) ne portent que `type` et `description`.

### Rédaction assistée par IA

Les pages rédigées avec l'aide d'une IA portent le champ `generated` d'OKF. Elles sont signalées par le badge « Rédaction assistée par IA » affiché avant les tags, l'agent et le modèle utilisés étant indiqués au survol. Aucune mention n'est ajoutée dans le texte.

Le champ `by` suit la convention d'acteur d'OKF (`<producteur>/<version>`). Le champ `at`, optionnel, n'est pas renseigné : la date de mise à jour provient de Git.

## Tags

Les tags suivent un vocabulaire contrôlé, dans cet ordre :

1. **Le type** : même valeur que `type`, pour retrouver les pages de même nature depuis la page [Types de page](../types/index.md).
2. **Un tag de domaine** : `Programmation`, `Architecture`, `DevOps`, `Sécurité`, `Documentation`, `IA`, `Données géographiques`.
3. **Zéro à trois tags de sujet**, parmi :

| Domaine | Tags de sujet |
| ------- | ------------- |
| Programmation | `Mémoire`, `Structures de données`, `Système et interfaçage`, `POO`, `Programmation générique`, `Gestion des dépendances`, `C++`, `Java`, `JavaScript`, `Python`, `PHP`, `Rust`, `Go` |
| Architecture | `Patrons de conception`, `API`, `Refactoring` |
| DevOps | `Culture DevOps`, `Virtualisation`, `Conteneurs`, `Docker`, `Kubernetes`, `Infrastructure as code`, `Cloud`, `Livrables`, `Réseau`, `DNS`, `Proxy sortant`, `Linux`, `Windows`, `WSL`, `GPU`, `Base de données`, `Fichiers`, `Gestion de code` |
| Sécurité | `Durcissement`, `Pare-feu`, `Supply chain`, `Scanner de vulnérabilités`, `Scanner de secret`, `Antivirus`, `Génération de certificats`, `Sandboxing agent IA` |
| Documentation | `Docs as code`, `Markdown`, `Schémas` |
| IA | `LLM`, `MCP`, `Synthèse vocale` |
| Données géographiques | `OGC` |

- Un tag de sujet peut être utilisé hors de son domaine (ex : `Supply chain` sur une page DevOps).
- Les tags de langage ne s'appliquent qu'aux pages propres à un langage, pas aux pages comparant plusieurs langages.
- Le type n'est pas répété en sujet (ex : pas de `Patrons de conception` sur une page de type `Patron de conception`).
- Un sujet n'est ajouté au vocabulaire que s'il regroupe plusieurs pages.

Les pages sont listées par domaine et par sujet sur la page [Tags](../tags/index.md), et les fiches outils par sujet sur la page [Outils](../outils/index.md).

## Liens

- Les liens internes sont **relatifs** et pointent vers le fichier Markdown (ex : `[Syft](../outils/syft/index.md)`), ce qui permet de les vérifier au build.
- Un outil ou une notion qui a sa page sur le site est lié vers cette page plutôt que vers un site externe.
- Une notion est expliquée à un seul endroit : les autres pages la résument et renvoient vers elle.
