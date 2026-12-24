---
type: Outil
description: "Gestionnaire de projets et de dépendances Python : installation, liens vers les guides officiels, PyTorch avec CUDA, proxy, miroir, cache et CI."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - Programmation
    - Python
    - Gestion des dépendances
search:
    boost: 2
---

# uv

[uv](https://docs.astral.sh/uv/) (Astral) est un gestionnaire de projets et de dépendances [Python](../python/index.md) écrit en Rust. Il remplace en un seul binaire **pip**, **[virtualenv](../python/virtualenv.md)**, **pip-tools**, **pipx** et **pyenv** (pour les versions de Python des projets).

Il est utilisé pour construire ce site (`uv sync --locked` puis `uv run zensical build`).

## Cas d'utilisation

* gestion des dépendances d'un projet (`pyproject.toml`) avec un **fichier de verrouillage** (`uv.lock`) ;
* création des **environnements virtuels** ;
* installation des **versions de Python** ;
* exécution de **scripts** autonomes et d'**outils** sans installation préalable.

## Installation

* Le [script officiel](https://docs.astral.sh/uv/getting-started/installation/) installe `uv` et `uvx` dans `~/.local/bin` (`UV_INSTALL_DIR` pour un autre dossier). L'URL peut fixer la version :

    ```bash
    curl -LsSf https://astral.sh/uv/0.13.9/install.sh | sh
    # ou la dernière version
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

* Mise à jour (installation par le script officiel uniquement) :

    ```bash
    uv self update
    ```

* Alternatives : `pipx install uv`, `pip install uv` ou l'image Docker `ghcr.io/astral-sh/uv`.

## Utilisation

Les guides officiels couvrent les principaux usages :

* [docs.astral.sh - uv - Working on projects](https://docs.astral.sh/uv/guides/projects/) : `uv init`, `uv add`, `uv run`, `uv.lock` et `uv sync --locked --no-dev` pour la production.
* [docs.astral.sh - uv - Installing and managing Python](https://docs.astral.sh/uv/guides/install-python/) : `uv python install` et `uv python pin`.
* [docs.astral.sh - uv - The pip interface](https://docs.astral.sh/uv/pip/) : projets existants avec `requirements.txt` (`uv pip compile`, `uv pip sync`), migration avec [Migrating from pip to a uv project](https://docs.astral.sh/uv/guides/migration/pip-to-project/).
* [docs.astral.sh - uv - Running scripts](https://docs.astral.sh/uv/guides/scripts/) : scripts autonomes avec leurs dépendances (PEP 723).
* [docs.astral.sh - uv - Using tools](https://docs.astral.sh/uv/guides/tools/) : `uvx` et `uv tool install`.
* [docs.astral.sh - uv - Using uv in Docker](https://docs.astral.sh/uv/guides/integration/docker/) : construction d'images (penser à exécuter l'application avec un utilisateur non root, voir [Docker - Les bonnes pratiques](../docker/bonnes-pratiques/index.md#ne-pas-executer-les-conteneurs-en-tant-quutilisateur-root)).

Guide complémentaire :

* [uv - Installation de PyTorch avec CUDA](pytorch-cuda/index.md)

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
* [docs.astral.sh - uv - Using uv in GitHub Actions](https://docs.astral.sh/uv/guides/integration/github/)
* [docs.astral.sh - uv - Environment variables](https://docs.astral.sh/uv/reference/environment/)
* [github.com - astral-sh/uv](https://github.com/astral-sh/uv)
