---
type: Outil
description: "Outil de création de clusters Kubernetes de développement dont les nœuds sont des conteneurs Docker : installation, utilisation et ressources."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - DevOps
    - Kubernetes
search:
    boost: 2
---

# Kind

[Kubernetes in docker (kind)](https://kind.sigs.k8s.io/) permet d'installer un cluster de développement où les noeuds sont des conteneurs docker.

## Cas d'utilisation

* Création d'un cluster Kubernetes de **développement** ou de **test** sur un poste disposant de Docker
* Tests de déploiement en **CI**

## Installation

* Le script [kind/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/kind/install.sh) reprend la méthode [Installing From Release Binaries](https://kind.sigs.k8s.io/docs/user/quick-start/#installing-from-release-binaries) pour Linux :

```bash
curl -sS https://mborne.github.io/outils/kind/install.sh | bash
```

## Utilisation

* [kind.sigs.k8s.io - Quick Start](https://kind.sigs.k8s.io/docs/user/quick-start/)
* [mborne/docker-devbox - kind/quickstart.sh](https://github.com/mborne/docker-devbox/tree/master/kind#readme)

## Ressources

* [kind.sigs.k8s.io - Setting Up An Ingress Controller](https://kind.sigs.k8s.io/docs/user/ingress/#setting-up-an-ingress-controller)
* [kind.sigs.k8s.io - Installing MetalLB using default manifests](https://kind.sigs.k8s.io/docs/user/loadbalancer/#installing-metallb-using-default-manifests)
