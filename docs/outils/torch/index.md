---
type: Outil
description: Installation de PyTorch avec le support CUDA dans un environnement conda dédié.
tags:
    - Outil
    - IA
    - GPU
    - Python
search:
    boost: 5
---

# torch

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

* Alternative avec un projet Python : [Installation de PyTorch avec CUDA à l'aide de uv](../uv/pytorch-cuda.md)
