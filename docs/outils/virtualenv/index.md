---
type: Outil
description: Création d'environnements Python isolés, illustrée par l'installation de Jupyter dans un environnement virtuel.
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - Programmation
    - Python
    - Gestion des dépendances
---

# virtualenv

[virtualenv](https://virtualenv.pypa.io/en/latest/index.html) est un outil permettant de créer des environnements Python isolés.

## Cas d'utilisation

* Isolation des dépendances de chaque **projet Python**, sans modifier le Python du système
* Installation d'un **outil Python** dans un dossier dédié, facile à supprimer

## Installation

```bash
sudo apt-get install python3-virtualenv
```

## Utilisation

Par exemple, pour installer [jupyter](https://jupyter.org/) :

```bash
# création d'un environnement virtuel
virtualenv ~/jupyter-venv
# activation de l'environnement virtuel
source ~/jupyter-venv/bin/activate

# installation de jupyter dans l'environnement virtuel
pip install jupyter

# démarrage notebook (ouvrir l'URL qui s'affiche)
jupyter-notebook python/examples/jupyter-examples/

# désactivation de l'environnement virtuel
deactivate
```

!!!tip "uv"

    [uv](../uv/index.md) gère automatiquement l'environnement virtuel d'un projet (`.venv` créé par `uv sync` et utilisé par `uv run`) avec un fichier de verrouillage (`uv.lock`).

## Ressources

* [gist.github.com - mborne - Ansible dans un environnement virtuel Python](https://gist.github.com/mborne/eeb3a0177fe27f5ed393a00eded0a86f)
