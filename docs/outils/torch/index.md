---
type: Outil
description: Installation de PyTorch avec le support CUDA dans un environnement conda dédié.
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - IA
    - GPU
    - Python
search:
    boost: 5
---

# torch

[PyTorch](https://pytorch.org/) est une bibliothèque Python d'apprentissage profond, capable d'exploiter les GPU NVIDIA via CUDA.

## Cas d'utilisation

* Entraînement et exécution de **réseaux de neurones** sur GPU

## Installation

* Créer un environnement "torch"

```bash
conda create --name torch 
conda activate torch
```

* Installer pytorch avec CUDA

> [pytorch.org - Get Started - Start Locally](https://pytorch.org/get-started/locally/)

```bash
conda install pytorch torchvision torchaudio pytorch-cuda=12.4 -c pytorch -c nvidia
```

* Alternative avec un projet Python : [uv - Installation de PyTorch avec CUDA](../uv/pytorch-cuda/index.md)
