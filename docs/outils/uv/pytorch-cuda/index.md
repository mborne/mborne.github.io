---
type: Guide pratique
description: Procédure pour installer PyTorch avec le support CUDA dans un projet uv en déclarant l'index de wheels PyTorch correspondant à la version de CUDA du pilote.
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Guide pratique
    - IA
    - Python
    - GPU
    - Gestion des dépendances
---

# uv - Installation de PyTorch avec CUDA

Les paquets PyPI de [PyTorch](../../torch/index.md) ne ciblent pas forcément la version de CUDA voulue. PyTorch publie les versions compilées pour CUDA sur un **index dédié par version de CUDA** (`cu128`, `cu130`...). Ce guide déclare cet index dans un projet [uv](../index.md) pour que `uv.lock` fige une version de PyTorch compatible avec le GPU.

## Pré-requis

* [uv](../index.md#installation)
* Un GPU NVIDIA avec son pilote :
    * sous Linux : pilote NVIDIA (voir [NVIDIA® CUDA® Toolkit](../../cuda-toolkit/index.md)) ;
    * sous [WSL](../../wsl/index.md) : pilote NVIDIA récent installé côté Windows.

## Choisir l'index PyTorch

`nvidia-smi` affiche la version maximale de CUDA supportée par le pilote :

```bash
nvidia-smi | grep "CUDA Version"
# | NVIDIA-SMI 580.102.01   Driver Version: 581.57   CUDA Version: 13.0 |
```

Choisir un index dont la version est **inférieure ou égale** à celle affichée parmi ceux proposés par [pytorch.org - Get Started - Start Locally](https://pytorch.org/get-started/locally/) (ici `cu130` : `https://download.pytorch.org/whl/cu130`).

## Créer le projet

```bash
uv init --bare torch-cuda
cd torch-cuda
```

## Déclarer l'index PyTorch

Ajouter à `pyproject.toml` l'index et l'associer aux paquets PyTorch. `explicit = true` limite son utilisation aux paquets listés dans `[tool.uv.sources]` (les autres dépendances restent installées depuis PyPI) :

```toml
[tool.uv.sources]
torch = [{ index = "pytorch-cu130" }]
torchvision = [{ index = "pytorch-cu130" }]

[[tool.uv.index]]
name = "pytorch-cu130"
url = "https://download.pytorch.org/whl/cu130"
explicit = true
```

## Installer PyTorch

```bash
uv add torch torchvision
```

`uv.lock` fige alors des versions suffixées par l'index (ex : `torch==2.14.1+cu130`).

## Tester l'installation

```bash
uv run python -c "import torch; print('cuda available :', torch.cuda.is_available(), torch.version.cuda, torch.cuda.get_device_name(0))"
# cuda available : True 13.0 NVIDIA GeForce RTX 3060 Laptop GPU
```

Si `torch.cuda.is_available()` renvoie `False`, vérifier que la version de l'index n'est pas supérieure à la `CUDA Version` affichée par `nvidia-smi`.

## Pour aller plus loin

* [docs.astral.sh - uv - Using uv with PyTorch](https://docs.astral.sh/uv/guides/integration/pytorch/) : configuration multi-plateformes (ex : index CPU sous macOS) et choix CPU / GPU par *extras*.
* [Conda - Cas Pytorch avec CUDA](../../conda/index.md#cas-pytorch-avec-cuda) : alternative avec un environnement conda.
