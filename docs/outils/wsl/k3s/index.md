---
type: Guide pratique
description: Procédure pour installer K3S dans une instance WSL dédiée, avec mise en garde sur les interfaces réseau partagées entre instances.
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Guide pratique
    - DevOps
    - Kubernetes
    - WSL
    - Windows
---

# WSL - Création d'un cluster Kubernetes local avec K3S

Cette fiche illustre l'installation de [K3S](../../k3s/index.md) dans une instance [WSL](../index.md) dédiée.

> ⚠️ K3S crée de nombreuses interfaces réseau (`flannel.1`, `cni0`, `veth*`...) qui seront visibles depuis toutes les instances WSL (voir [WSL - Isolation partielle entre instances WSL](../index.md#isolation-partielle-entre-instances-wsl)) : privilégier une instance dédiée et éviter de l'utiliser en parallèle de Docker.

## Pré-requis

- [WSL2](../index.md#installation)
- `systemd` activé dans l'instance (voir [WSL - Configuration](../index.md#configuration)), ce qui est le cas par défaut avec l'image `Ubuntu-24.04`

## Création de l'instance

```bash
wsl --install Ubuntu-24.04 --name k3s --location C:\WSL\k3s --no-launch
```

`--no-launch` évite la création interactive d'un utilisateur : les commandes ci-dessous sont exécutées en `root` (`-u root`).

## Installation de K3S

Avec la méthode officielle (voir [K3S - Installation](../../k3s/index.md#installation)) :

```bash
wsl -d k3s -u root -- sh -c 'curl -sfL https://get.k3s.io | sh -'
wsl -d k3s -u root -- kubectl get nodes
```

## Nom du nœud

Toutes les instances WSL partagent le nom d'hôte de Windows, qui devient le nom du nœud K3S. Pour utiliser plusieurs instances comme nœuds d'un même cluster, donner un nom unique à chacune avec `K3S_NODE_NAME` :

```bash
wsl -d k3s -u root -- sh -c 'curl -sfL https://get.k3s.io | K3S_NODE_NAME=k3s-server sh -'
```

## Arrêt de K3S

Pour retirer les interfaces réseau de K3S avant d'utiliser Docker dans une autre instance :

```bash
wsl -d k3s -u root -- k3s-killall.sh
```

K3S redémarre au prochain lancement de l'instance (service `k3s` activé).

## Suppression de l'instance

```bash
wsl --terminate k3s
wsl --unregister k3s
```

## Ressources

- [www.grottedubarbu.fr - K3S on WSL2](https://www.grottedubarbu.fr/k3s-on-wsl2/)
