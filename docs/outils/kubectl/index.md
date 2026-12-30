---
type: Outil
description: "Client en ligne de commande de Kubernetes : installation, plugins avec krew, autocomplétion et astuces d'édition avec nano."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - DevOps
    - Kubernetes
search:
    boost: 5
---

# kubectl

[kubectl](https://kubernetes.io/docs/reference/kubectl/) est le client en ligne de commande de [Kubernetes](../kubernetes/index.md).

## Cas d'utilisation

* Consultation et modification des ressources d'un cluster Kubernetes (`get`, `describe`, `apply`, `edit`...)
* Diagnostic des déploiements (`logs`, `exec`, `port-forward`...)
* Extension des fonctionnalités avec des plugins (ex : authentification OIDC)

## Installation

* [kubectl/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/kubectl/install.sh) assure l'installation de la dernière version du **binaire amd64** :

```bash
curl -sS https://mborne.github.io/outils/kubectl/install.sh | bash
```

## Configuration

### Activer l'autocomplétion et configurer des raccourcis en bash

Voir [kubernetes.io - kubectl Quick Reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/)

### Configurer nano pour indenter facilement

Pour `kubectl edit` avec `EDITOR=nano`, définir `.nanorc` comme suit permet d'utiliser TAB et SHIFT+TAB sur plusieurs lignes :

```bash
set tabstospaces true
set tabsize 2
```

## Utilisation

### Plugins

* [krew](https://krew.sigs.k8s.io/docs/user-guide/setup/install/) permet de les installer
* <https://krew.sigs.k8s.io/plugins/> présente un catalogue
* [kubelogin](https://github.com/int128/kubelogin?tab=readme-ov-file#kubelogin--) permet de s'authentifier avec OIDC (voir [developer.okta.com - How to Secure Your Kubernetes Cluster with OpenID Connect and RBAC](https://developer.okta.com/blog/2021/11/08/k8s-api-server-oidc))

### Exemples

* [github.com - mborne/k8s-exemples](https://github.com/mborne/k8s-exemples?tab=readme-ov-file#k8s-exemples)

## Ressources

* [kubernetes.io - kubectl Cheat Sheet](https://kubernetes.io/docs/reference/kubectl/cheatsheet/)
* [kubernetes.io - GETTING STARTED](https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands)
* [kubernetes.io - Installer et configurer kubectl](https://kubernetes.io/fr/docs/tasks/tools/install-kubectl/)
