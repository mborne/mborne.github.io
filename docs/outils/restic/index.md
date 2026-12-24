---
type: Outil
description: "Utilitaire de sauvegarde incrémentale : script d'installation du binaire et liens vers la documentation."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - DevOps
    - Fichiers
search:
    boost: 3
---

# restic

[restic](https://restic.net/) est un utilitaire de sauvegarde avec une approche incrémentale.

## Cas d'utilisation

* **Sauvegarde incrémentale** de dossiers vers un dépôt local ou distant
* **Restauration** de fichiers à partir d'un instantané

## Installation

[restic/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/restic/install.sh) assure le téléchargement du binaire en `/usr/local/bin/restic` :

```bash
curl -sS https://mborne.github.io/outils/restic/install.sh | bash
```

## Utilisation

Voir [restic.net - Quickstart](https://restic.net/#quickstart)

## Ressources

* [restic.net](https://restic.net/) : site officiel
* [blog.stephane-robert.info - Sauvegarder avec Restic](https://blog.stephane-robert.info/docs/cloud/outils/restic/)
