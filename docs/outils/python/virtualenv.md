---
type: Outil
description: Création d'environnements Python isolés, illustrée par l'installation de Jupyter dans un environnement virtuel.
tags:
    - Outil
    - Programmation
    - Python
    - Gestion des dépendances
---

# virtualenv

[virtualenv](https://virtualenv.pypa.io/en/latest/index.html) est un outil permettant de créer des environnements Python isolés.

## Installation

```bash
sudo apt-get install python3-virtualenv
```

## Utilisation

Par exemple, pour installer [jupyter](https://jupyter.org/) :

```bash
# création d'un environnement virtuel
python -m venv ~/jupyter-venv
# activation de l'environnement virtuel
source ~/jupyter-venv/bin/activate

# installation de jupyter dans l'environnement virtuel
pip install jupyter

# démarrage notebook (ouvrir l'URL qui s'affiche)
jupyter-notebook python/examples/jupyter-helloworld/

# désactivation de l'environnement virtuel
deactivate
```

!!!tip "uv"

    [uv](../uv/index.md) offre une alternative plus rapide pour créer les environnements virtuels (`uv venv`) et installer les dépendances (`uv pip install`), ainsi qu'une gestion de projet avec fichier de verrouillage (`uv.lock`).

## Ressources

* [gist.github.com - mborne - Ansible dans un environnement virtuel Python](https://gist.github.com/mborne/eeb3a0177fe27f5ed393a00eded0a86f)
