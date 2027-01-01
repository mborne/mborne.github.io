---
type: Outil
description: "Éditeur de code extensible de Microsoft : installation sous Debian et Ubuntu, principales commandes, export des extensions et développement à distance."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - Programmation
search:
    boost: 2
---

# Visual Studio Code

[Visual Studio Code](https://code.visualstudio.com/) (VSCode) est un éditeur de code multi-plateforme de Microsoft, extensible à l'aide de plugins.

## Cas d'utilisation

* Édition et débogage de code dans de **nombreux langages** à l'aide d'extensions
* Développement **à distance** dans une VM (SSH), une instance WSL ou un conteneur

## Installation

[vscode/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/vscode/install.sh) procède à l'installation sous Debian et Ubuntu à partir du dépôt APT de Microsoft :

```bash
curl -sS https://mborne.github.io/outils/vscode/install.sh | bash
```

Pour les autres systèmes, voir [code.visualstudio.com - Download](https://code.visualstudio.com/download).

## Utilisation

```bash
# ouvrir le dossier courant
code .

# comparer deux fichiers
code --diff a.txt b.txt

# installer une extension
code --install-extension ms-python.python
```

[vscode/list-plugins.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/vscode/list-plugins.sh) génère les commandes à exécuter pour **réinstaller ses extensions sur un autre poste** :

```bash
curl -sS https://mborne.github.io/outils/vscode/list-plugins.sh | bash
```

### Guides

Pour travailler dans un environnement de développement isolé du poste de travail :

* [Lima - Création d'une VM de DEV](../lima/devbox-vscode/index.md)
* [Multipass - Création d'une VM de DEV](../multipass/devbox-vscode/index.md)
* [WSL - Création d'une instance de DEV](../wsl/devbox-vscode/index.md)

## Points d'attention

* **WSL** : installer VSCode sous Windows et non dans l'instance, l'extension WSL faisant le lien entre les deux.
* **Extensions** : elles s'exécutent avec les droits de l'utilisateur, vérifier leur éditeur avant de les installer.

## Ressources

* [code.visualstudio.com - Command Line Interface](https://code.visualstudio.com/docs/configure/command-line)
* [code.visualstudio.com - Remote Development](https://code.visualstudio.com/docs/remote/remote-overview)
* [code.visualstudio.com - Visual Studio Code on Linux](https://code.visualstudio.com/docs/setup/linux)
