---
type: Outil
description: "Outil open source de détection de secrets (tokens, clés API, mots de passe) dans les dépôts Git : installation et scan du dépôt et de l'historique."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - Sécurité
    - Scanner de secret
search:
    boost: 2
---

# Gitleaks

[Gitleaks](https://github.com/gitleaks/gitleaks#readme) est un outil open source pour détecter des secrets (tokens, clés API, mots de passe, etc.) dans les dépôts Git.

## Cas d'utilisation

* Recherche de secrets dans le **contenu** d'un dépôt
* Recherche de secrets dans l'**historique** git

## Installation

* [gitleaks/gitleaks - releases](https://github.com/gitleaks/gitleaks/releases)
* [gitleaks/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/gitleaks/install.sh) procède au téléchargement de l'archive Linux et à l'installation du binaire dans `/usr/local/bin` :

```bash
curl -sS https://mborne.github.io/outils/gitleaks/install.sh | bash
```

## Utilisation

```bash
# scan du dépôt courant
gitleaks detect --source .

# scan de l'historique git
gitleaks git --verbose
```

## Ressources

* [github.com - gitleaks/gitleaks](https://github.com/gitleaks/gitleaks#readme)
* [github.com - gitleaks/gitleaks - Documentation](https://github.com/gitleaks/gitleaks/tree/master/docs)
