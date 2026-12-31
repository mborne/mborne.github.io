---
type: Outil
description: Installation de git et outils de gestion de dépôts (GitHub CLI, Gitea CLI, git-manager, satis-gitlab), avec un rappel des conventional commits.
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - DevOps
    - Gestion de code
search:
    boost: 5
---

# git

[git](https://git-scm.com/) est le gestionnaire de versions décentralisé utilisé par GitHub, GitLab et Gitea.

## Cas d'utilisation

* Gestion des **versions** du code et de la documentation
* Travail collaboratif via des forges (GitHub, GitLab, Gitea)

## Installation

```bash
sudo apt-get update
sudo apt-get install -y git
```

## Utilisation

### Gestion des dépôts

* [GitHub CLI (gh)](../gh/index.md) permet de manipuler les dépôts, issues et pull requests GitHub depuis le terminal (`gh auth setup-git` permet à `git` d'utiliser le token de `gh`).
* [GitLab CLI (glab)](../glab/index.md) est l'équivalent pour GitLab (gitlab.com et instances auto-hébergées).
* [Gitea CLI (tea)](../tea/index.md) est l'équivalent pour les instances Gitea (et Forgejo).
* [mborne/git-manager](https://github.com/mborne/git-manager) permet de sauvegarder et de scanner des dépôts GIT depuis des instances GitHub, GitLab ou Gitea.
* [mborne/satis-gitlab](https://github.com/mborne/satis-gitlab) génère un fichier de configuration [SATIS](https://github.com/composer/satis?tab=readme-ov-file#satis) en listant les dépôts GIT contenant un fichier `composer.json`
* [mborne/remote-git](https://github.com/mborne/remote-git) est un client léger écrit en PHP pour lister les dépôts depuis des instances GitHub, GitLab ou Gitea (c'est le coeur de git-manager et satis-gitlab)

## Ressources

* [about.gitlab.com - Git Cheat Sheet](https://about.gitlab.com/images/press/git-cheat-sheet.pdf)
* [www.conventionalcommits.org - Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/#summary)

> chore, docs, feat, fix, refactor, share, style et test
