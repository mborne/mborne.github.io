---
type: Outil
description: "Plateforme de conteneurs : cas d'utilisation, installation, concepts, guides (configuration, bonnes pratiques), points d'attention et alternatives."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - DevOps
    - Conteneurs
    - Docker
search:
    boost: 5
---

# Docker

[Docker](https://www.docker.com/) est une plateforme permettant de construire, distribuer et exécuter des applications dans des **conteneurs**.

Cette fiche complète la présentation [DevOps avec des conteneurs](https://mborne.github.io/cours-devops/conteneurs.html).

## Cas d'utilisation

* **Empaquetage** d'une application et de ses dépendances dans une image, livrable identique du développement à la production
* Démarrage rapide de services (bases de données, serveurs...) pour un **environnement de développement**
* **Déploiement** d'une application composée de plusieurs services avec [docker compose](docker-compose/index.md)
* Exécution d'outils **sans les installer** sur le poste ou dans une chaîne CI/CD

## Points clés

* Docker s'appuie sur les [technologies d'isolation linux (namespaces, cgroups,...) pour apporter des mécanismes de virtualisation](https://www.lemagit.fr/conseil/Conteneurs-Linux-et-Conteneurs-Docker-quelles-differences).
* Les conteneurs démarrent plus rapidement que les VM car **démarrer un conteneur = démarrer un processus isolé**. Ainsi :
    * Il n'est pas nécessaire de démarrer un OS complet pour chaque application.
    * Il n'est pas nécessaire d'allouer de la RAM ou des CPU pour chacun (les conteneurs partagent les ressources de l'hôte)
* Docker amène des concepts et des outils qui facilitent le déploiement des applications en offrant un **cadre générique pour l'empaquetage des applications** (**image docker = livrable universel**)
* Docker s'appuie sur une **API mise à disposition par le démon docker**.
* La **construction et le téléchargement** des images sont optimisés par la mise en cache au niveau des **couches de l'image**.
* Docker amène un **cadre pour l'observabilité** avec la gestion des **journaux applicatifs** et la collecte de **métriques systèmes**.
* Pour travailler avec plusieurs machines, il faut s'intéresser par exemple à Swarm ou Kubernetes.

## Installation

Pour l'**installation de base** :

* [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
* [docker/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/docker/install.sh)

```bash
curl -sS https://mborne.github.io/outils/docker/install.sh | bash
```

Pour **tester l'installation** :

```bash
sudo docker run --rm hello-world
```

Pour **exécuter docker sans sudo**, il suffit d'**appartenir au groupe docker** :

```bash
sudo adduser $USER docker
# puis ouvrir une nouvelle session
```

Pour **ajouter le support GPU**, voir [cuda-toolkit - Support GPU pour Docker](../cuda-toolkit/index.md#support-gpu-pour-docker) et tester comme suit :

```bash
sudo docker run --gpus all nvcr.io/nvidia/k8s/cuda-sample:nbody nbody -gpu -benchmark
```

## Configuration

Le démon n'est pas configuré automatiquement : voir [Docker - La configuration du démon](configuration/index.md) (stockage, réseau, miroir, journaux) et [Travailler derrière un proxy avec Docker](../../devops/reseau/flux/proxy-sortant/proxy-docker.md).

## Utilisation

### Les principaux exécutables

| Nom                                                                 | Fonction                                                                                                                                |
| ------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| [docker](https://docs.docker.com/engine/reference/commandline/cli/) | Client en ligne de commande de l'API pour la gestion des objets docker                                                                  |
| [docker compose](docker-compose/index.md)                           | Plugin permettant de définir et démarrer une stack applicative complète (services, volumes,...) en YAML (fichier `docker-compose.yaml`) |

### Concepts et guides

* [Les principaux concepts](concepts/index.md) : images, conteneurs, volumes et réseaux, avec les commandes associées
* [Orchestration avec docker compose](docker-compose/index.md)
* [Les bonnes pratiques](bonnes-pratiques/index.md)
* [Résoudre les problèmes fréquents](debug/index.md)

### Se former

Pour débuter avec docker :

* [mborne.github.io - DevOps avec des conteneurs](https://mborne.github.io/cours-devops/#2) pour un cours d'introduction à Docker et une découverte sur la base d'exemples d'utilisation ( [github.com - mborne/docker-exemples](https://github.com/mborne/docker-exemples#readme) )
    * [mborne/docker-exemples](https://github.com/mborne/docker-exemples?tab=readme-ov-file#readme) permet de **découvrir docker avec des exemples**
    * [mborne/geostack-deploy - docker](https://github.com/mborne/geostack-deploy/tree/master/docker) illustre le déploiement d'une stack PostGIS et GeoServer avec **docker compose**

Pour approfondir :

* [Cours docker (Cédric ESNAULT)](https://cedric-esnault-ign.github.io/cours_docker/public/#/) pour le niveau 2 du cours précédent (suivant le précédent à l'IGN)
* [container.training - Introduction to Containers](https://container.training/intro-selfpaced.yml.html#1) pour la version longue (~900 slides).

### Exemples

* [mborne/docker-devbox](https://github.com/mborne/docker-devbox) permet de configurer un environnement de développement avec Docker ou [Kubernetes](../kubernetes/index.md).

Quelques exemples d'**images docker** publiées sur [GitHub Container Registry (ghcr.io)](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) à l'aide de **GitHub actions** :

* [mborne/terminal](https://github.com/mborne/terminal) permet de **créer facilement un Pod de debug pour Kubernetes** avec des **outils de débogage (curl, wget, ping, ...)** pré-installés.
* [mborne/crash-test](https://github.com/mborne/crash-test) permet d'**illustrer certaines fonctionnalités de Docker et Kubernetes** (redémarrage automatiques, limites de mémoire, ...)
* [mborne/docker-geoserver](https://github.com/mborne/docker-geoserver) - Construction et publication de l'image [ghcr.io/mborne/geoserver](https://github.com/mborne/docker-geoserver/pkgs/container/geoserver) (**en français**, documentée pour [cours-devops](https://mborne.github.io/cours-devops/#1))

## Points d'attention

* **Scripts d'installation** : ne pas utiliser en entreprise les scripts proposés ci-dessus.
* **Groupe `docker`** : ses membres peuvent obtenir un accès `root` sur l'hôte (voir [docs.docker.com - Docker daemon attack surface](https://docs.docker.com/engine/security/#docker-daemon-attack-surface)).
* **Pare-feu** : les ports exposés avec `-p` ignorent les règles d'[UFW](../ufw/index.md) (voir [Se méfier des expositions de port](bonnes-pratiques/index.md#se-mefier-des-expositions-de-port)).
* **Création de réseaux locaux** : Docker crée un bridge `docker0` et un réseau par stack, qui peuvent entrer en conflit avec un réseau d'entreprise ou un VPN (voir [Configuration du réseau](configuration/index.md#configuration-du-reseau)).

### Alternatives

!!!info "Il existe des alternatives à Docker!"

    Docker n'est pas la seule technologie exploitant l'isolation des processus!

* [Podman](https://podman.io/) est l'une de ces **alternatives à docker**.
* [systemd-nspawn](https://wiki.debian.org/nspawn) en est une autre (avec un nommage explicite sur l'utilisation des namespace linux)
* [www.lemagit.fr - Conteneurs Linux et Conteneurs Docker : quelle(s) différence(s) ?](https://www.lemagit.fr/conseil/Conteneurs-Linux-et-Conteneurs-Docker-quelles-differences)
* [phoenixnap.com - Docker vs containerd vs CRI-O: An In-Depth Comparison](https://phoenixnap.com/kb/docker-vs-containerd-vs-cri-o) présente des **alternatives à docker pour l'exécution de conteneurs** ainsi que la relation entre docker et containerd.

## Ressources

La documentation officielle :

* [docs.docker.com - CLI reference](https://docs.docker.com/reference/cli/docker/) pour la documentation officielle avec une **vue d'ensemble des commandes**.
* [www.docker.com - CLI Cheat Sheet](https://www.docker.com/resources/cli-cheat-sheet/) pour un résumé des **principales commandes**.
* [docs.docker.com - Dockerfile reference](https://docs.docker.com/engine/reference/builder/) pour une **vue d'ensemble des commandes disponibles pour écrire un Dockerfile**.

Pour une installation avec Ansible :

* [galaxy.ansible.com - geerlingguy.docker](https://galaxy.ansible.com/ui/standalone/roles/geerlingguy/docker/documentation/)
* [github.com - mborne/ansible-docker-ce](https://github.com/mborne/ansible-docker-ce)

L'API de docker :

* [docs.docker.com - Develop with Docker Engine API](https://docs.docker.com/engine/api/)
    * [docs.docker.com - Docker Engine API (1.45)](https://docs.docker.com/engine/api/v1.45/#tag/Container) pour les **spécifications OpenAPI**.
    * [www.docker.com - How to deploy on remote Docker hosts with docker-compose](https://www.docker.com/blog/how-to-deploy-on-remote-docker-hosts-with-docker-compose/) qui aborde `DOCKER_HOST` (par défaut `/var/run/docker.sock`) pour **se connecter à l'API docker sur un hôte distant**.
    * [docs.docker.com - Docker Context](https://docs.docker.com/engine/context/working-with-contexts/) pour gérer plusieurs hôtes.
