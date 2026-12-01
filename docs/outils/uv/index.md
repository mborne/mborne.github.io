---
type: Outil
description: "Gestionnaire de projets et de dépendances Python : installation, uv.lock, versions de Python, PyTorch avec CUDA, uvx, proxy, cache et CI."
generated:
    by: Claude (Opus 5.5)
tags:
    - Outil
    - Programmation
    - Python
    - Gestion des dépendances
search:
    boost: 2
---

# uv

[uv](https://docs.astral.sh/uv/) (Astral) est un gestionnaire de projets et de dépendances [Python](../python/index.md) écrit en Rust. Il remplace en un seul binaire **pip**, **[virtualenv](../python/virtualenv.md)**, **pip-tools**, **pipx** et **pyenv** pour la plupart des usages :

* gestion des dépendances d'un projet (`pyproject.toml`) avec un **fichier de verrouillage** (`uv.lock`) ;
* création des **environnements virtuels** ;
* installation des **versions de Python** ;
* exécution d'**outils** sans installation préalable.

Il est utilisé pour construire ce site (`uv sync --locked` puis `uv run zensical build`).

## Installation

* Le [script officiel](https://docs.astral.sh/uv/getting-started/installation/) installe `uv` et `uvx` dans `~/.local/bin` :

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

* Mise à jour (installation par le script officiel uniquement) :

    ```bash
    uv self update
    ```

* Alternatives : `pipx install uv`, `pip install uv` ou l'image Docker `ghcr.io/astral-sh/uv`.

## Utilisation

Les exemples ci-dessous correspondent à la version 0.13.

### Gestion d'un projet

```bash
# créer un projet (pyproject.toml, .python-version, README.md...)
uv init mon-projet
cd mon-projet
# ajouter une dépendance (pyproject.toml et uv.lock sont mis à jour)
uv add requests
# ajouter une dépendance de développement (groupe dev)
uv add --dev pytest
# installer l'environnement (.venv) à partir de uv.lock
uv sync
# exécuter une commande dans l'environnement (synchronisé au besoin)
uv run python -c "import requests; print(requests.__version__)"
uv run pytest
# afficher l'arbre des dépendances
uv tree
# mettre à jour une dépendance ou toutes les dépendances
uv lock --upgrade-package requests
uv lock --upgrade
```

* `pyproject.toml` déclare les dépendances directes et leurs contraintes de version.
* `uv.lock` fige les versions de toutes les dépendances (y compris transitives) pour toutes les plateformes. Il est à **versionner** (voir [Gestion des dépendances](../../architecture/dependances/index.md)).
* `uv run` évite d'activer l'environnement virtuel (`source .venv/bin/activate`).

### Versions de Python

`uv` télécharge au besoin la version de Python demandée (`requires-python` de `pyproject.toml` ou fichier `.python-version`) :

```bash
# lister les versions installées et disponibles
uv python list
# installer une version
uv python install 3.12
# créer un projet avec une version donnée
uv init --python 3.12 mon-projet
# fixer la version du projet courant (.python-version)
uv python pin 3.12
```

### PyTorch avec CUDA

!!!info "Pré-requis"
    [NVIDIA® CUDA® Toolkit](../cuda-toolkit/index.md) (ou pilote NVIDIA récent sous [WSL](../wsl/index.md)).

Les paquets PyPI de [PyTorch](../torch/index.md) ne ciblent pas forcément la version de CUDA voulue. Les versions compilées pour CUDA sont publiées sur un index dédié par version (`cu128`, `cu130`...) à choisir en fonction de la version supportée par le pilote (`CUDA Version` affichée par `nvidia-smi`).

Dans `pyproject.toml`, déclarer l'index et l'associer aux paquets PyTorch (`explicit = true` limite son utilisation à ces paquets) :

```toml
[tool.uv.sources]
torch = [{ index = "pytorch-cu130" }]
torchvision = [{ index = "pytorch-cu130" }]

[[tool.uv.index]]
name = "pytorch-cu130"
url = "https://download.pytorch.org/whl/cu130"
explicit = true
```

```bash
uv add torch torchvision
# tester l'installation de CUDA
uv run python -c "import torch; print('cuda available :', torch.cuda.is_available())"
```

Voir aussi :

* [docs.astral.sh - uv - Using uv with PyTorch](https://docs.astral.sh/uv/guides/integration/pytorch/) (configuration multi-plateformes, choix CPU / GPU par *extras*...)
* [pytorch.org - Get Started - Start Locally](https://pytorch.org/get-started/locally/)
* [Conda - Cas Pytorch avec CUDA](../conda/index.md#cas-pytorch-avec-cuda)

### Outils sans installation

`uvx` (alias de `uv tool run`) exécute un outil dans un environnement temporaire mis en cache, à la manière de `npx` :

```bash
uvx ruff check .
uvx --from 'ruff==0.14.0' ruff --version
# installer durablement un outil (~/.local/bin)
uv tool install ruff
uv tool upgrade --all
```

## Points d'attention

### Proxy sortant

* `uv` utilise les variables `HTTP_PROXY`, `HTTPS_PROXY` et `NO_PROXY` (voir [Proxy sortant - variables d'environnement](../../devops/reseau/flux/proxy-sortant/proxy-env-vars.md)).
* Si le certificat du proxy ou d'un miroir est signé par une autorité interne, `UV_SYSTEM_CERTS=true` (ou `--system-certs`) utilise le magasin de certificats du système.

### Miroir PyPI

`UV_DEFAULT_INDEX` (ou `--default-index`) remplace `https://pypi.org/simple` (`UV_INDEX_URL` est dépréciée).

### Cache

* Les paquets sont mis en cache dans `~/.cache/uv` (`uv cache dir`, `UV_CACHE_DIR`) puis liés dans les environnements.
* Le cache peut devenir volumineux : `uv cache size` puis `uv cache prune` (ou `uv cache clean`).

### CI

* `uv sync --locked` échoue si `uv.lock` n'est pas à jour par rapport à `pyproject.toml` (`--frozen` installe sans vérifier).
* Pour GitHub Actions, voir [astral-sh/setup-uv](https://github.com/astral-sh/setup-uv) (utilisé dans [.github/workflows/ci.yml](https://github.com/mborne/mborne.github.io/blob/main/.github/workflows/ci.yml) pour ce site).

### Python téléchargé

* Les versions installées par `uv python install` proviennent de [python-build-standalone](https://github.com/astral-sh/python-build-standalone) et non des paquets du système.
* `UV_NO_MANAGED_PYTHON=true` (ou `--no-managed-python`) force l'utilisation du Python du système et `UV_PYTHON_DOWNLOADS=never` désactive les téléchargements automatiques.

## Ressources

* [docs.astral.sh - uv](https://docs.astral.sh/uv/)
* [docs.astral.sh - uv - Working on projects](https://docs.astral.sh/uv/guides/projects/)
* [docs.astral.sh - uv - Using uv in GitHub Actions](https://docs.astral.sh/uv/guides/integration/github/)
* [docs.astral.sh - uv - Environment variables](https://docs.astral.sh/uv/reference/environment/)
* [github.com - astral-sh/uv](https://github.com/astral-sh/uv)
