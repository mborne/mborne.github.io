---
type: Outil
description: "Client en ligne de commande de Google Cloud : installation sous Debian et Ubuntu, authentification, choix du projet et accès aux clusters GKE avec kubectl."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - DevOps
    - Cloud
    - Kubernetes
search:
    boost: 2
---

# Google Cloud CLI

[Google Cloud CLI](https://cloud.google.com/sdk/gcloud/reference) (`gcloud`) est l'outil en ligne de commande officiel de Google Cloud.

## Cas d'utilisation

* Gestion des **ressources Google Cloud** (projets, machines virtuelles, clusters...) depuis le terminal ou des scripts
* Accès à un **cluster Kubernetes GKE** avec `kubectl`
* Fourniture des identifiants à des outils tels que [Terraform](../terraform/index.md)

## Installation

[gcloud/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/gcloud/install.sh) procède à l'installation sous Debian et Ubuntu à partir du dépôt APT officiel, avec le plugin d'authentification pour GKE :

```bash
curl -sS https://mborne.github.io/outils/gcloud/install.sh | bash
```

Pour les autres systèmes, voir [cloud.google.com - Install the Google Cloud CLI](https://cloud.google.com/sdk/docs/install).

## Configuration

```bash
# s'authentifier et choisir un projet par défaut
gcloud init

# changer de projet par défaut
gcloud config set project <PROJECT_ID>

# fournir des identifiants aux applications (ex : Terraform)
gcloud auth application-default login
```

## Utilisation

```bash
# afficher la configuration active
gcloud config list

# lister les projets
gcloud projects list

# lister les machines virtuelles
gcloud compute instances list

# configurer kubectl pour un cluster GKE
gcloud container clusters get-credentials <CLUSTER> --region <REGION>
```

## Points d'attention

* **Mises à jour** : avec le dépôt APT, elles passent par `apt-get` et non par `gcloud components update`.
* **Identifiants** : ils sont stockés dans `~/.config/gcloud`, un dossier à ne pas partager avec un conteneur ou une VM sans nécessité.

## Ressources

* [cloud.google.com - gcloud CLI cheat sheet](https://cloud.google.com/sdk/docs/cheatsheet)
* [cloud.google.com - gcloud CLI reference](https://cloud.google.com/sdk/gcloud/reference)
