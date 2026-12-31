---
type: Concept
description: "Principaux concepts de Docker : images, conteneurs, volumes et réseaux, avec leur principe et les commandes utiles pour chacun."
tags:
    - Concept
    - DevOps
    - Docker
    - Conteneurs
---

# Docker - Les principaux concepts

## Les images

Une image est fonctionnellement équivalente à l'image d'une VM.

### Points clés sur les images

* La commande [docker build](https://docs.docker.com/engine/reference/commandline/build/) est utilisée pour construire une image à partir d'un fichier [Dockerfile](https://docs.docker.com/engine/reference/builder/).
* Il est possible (et recommandé) d'exclure des fichiers à l'aide de `.dockerignore`.
* Il est possible d'utiliser des arguments de construction (`ARG`) par exemple pour construire plusieurs versions d'une application avec un seul `Dockerfile`.

### Commandes pour les images

* [docker pull](https://docs.docker.com/engine/reference/commandline/pull/) pour télécharger une image à partir d'un dépôt (DockerHub par défaut)
* [docker build](https://docs.docker.com/engine/reference/commandline/build/) pour construire une image à partir d'un [Dockerfile](https://docs.docker.com/engine/reference/builder/).
* [docker tag](https://docs.docker.com/engine/reference/commandline/tag/) pour créer une image à partir d'une image existante.
* [docker login](https://docs.docker.com/engine/reference/commandline/login/) pour s'authentifier au besoin sur un dépôt.
* [docker push](https://docs.docker.com/reference/cli/docker/push/) pour envoyer une image sur un dépôt.

## Les conteneurs

Un conteneur docker est fonctionnellement l'instance d'une image docker.

### Commandes pour les conteneurs

* [docker ps](https://docs.docker.com/engine/reference/commandline/ps/) pour **lister les conteneurs**
* [docker run](https://docs.docker.com/engine/reference/commandline/run/) pour **démarrer un nouveau conteneur**
* [docker exec](https://docs.docker.com/engine/reference/commandline/exec/) pour **lancer une commande dans un conteneur existant**
* [docker stop](https://docs.docker.com/engine/reference/commandline/stop/) pour **arrêter un conteneur**
* [docker start](https://docs.docker.com/engine/reference/commandline/start/) pour **démarrer un conteneur arrêté**
* [docker rm](https://docs.docker.com/engine/reference/commandline/rm/) pour **supprimer un conteneur** (avec `-f` pour forcer l'arrêt du conteneur)
* [docker restart](https://docs.docker.com/engine/reference/commandline/restart/) pour redémarrer un conteneur
* [docker logs](https://docs.docker.com/engine/reference/commandline/logs/) pour accéder aux **journaux d'un conteneur**
* [docker stats](https://docs.docker.com/engine/reference/commandline/stats/) pour analyser les **ressources consommées** par les conteneurs
* [docker inspect](https://docs.docker.com/engine/reference/commandline/inspect/) permet la récupération d'information bas niveau sur les objets docker (conteneurs, volumes, réseaux,...)

## Les volumes

Les volumes docker permettent de réaliser des montages dans les conteneurs. L'utilisation de ces derniers est fondamentale pour **externaliser le stockage des fichiers des conteneurs afin que ceux-ci survivent à la recréation des conteneurs**.

### Volume nommé et volume mappé

Nous soulignerons l'existence de **volumes nommés** (`docker run -v <volume-name>:/data`) et de **volumes mappés** (`docker run -v /path/on/host:/data`). Nous préférerons l'utilisation de volumes nommés en notant **une différence de comportement au lancement d'un conteneur** :

* Le contenu d'**un volume nommé est initialisé à partir du contenu de l'image**
* Le contenu d'**un volume mappé est initialisé à vide**

### Commandes pour les volumes

* [docker volume ls](https://docs.docker.com/engine/reference/commandline/volume_ls/) pour **lister les volumes**
* [docker volume create](https://docs.docker.com/engine/reference/commandline/volume_create/) pour **créer un volume**
* [docker volume inspect](https://docs.docker.com/engine/reference/commandline/volume_inspect/) pour **récupérer des informations détaillées sur un volume** (dont le chemin de stockage effectif)
* [docker volume rm](https://docs.docker.com/engine/reference/commandline/volume_rm/) pour **supprimer un volume**
* `docker run -v` pour monter un volume dans un conteneur

## Les réseaux

Les réseaux docker sont fonctionnellement équivalents à des réseaux privés.

### Points clés sur les réseaux

* Docker définit plusieurs réseaux par défaut :
    * `bridge` qui est un réseau virtuel créé par docker et **utilisé par défaut avec `docker run`** (voir `docker0` dans `ip link`)
    * `host` qui permet de désactiver l'isolation réseau
    * `none` qui permet de désactiver le réseau
* Docker permet la création de nouveaux réseaux (ex : `docker create network devbox`)
* Docker fonctionne avec un **modèle d'isolation par défaut** (**deux conteneurs doivent partager un même réseau pour communiquer entre eux**)
* Un conteneur peut être attaché à un ou plusieurs réseaux (ex : `docker run --network devbox ...`)
* Un serveur DNS est intégré à docker (`ping db` fonctionnera depuis `app` sur un même réseau)
* Il existe un [driver réseau overlay](https://docs.docker.com/network/overlay/) lié à [Swarm](https://docs.docker.com/engine/swarm/) qui permet la communication entre conteneurs sur plusieurs hôtes.

### Commandes pour les réseaux

* [docker network ls](https://docs.docker.com/engine/reference/commandline/network_ls/) pour lister les réseaux.
* [docker network create](https://docs.docker.com/engine/reference/commandline/network_create/) pour créer un réseau.
* [docker network inspect](https://docs.docker.com/engine/reference/commandline/network_inspect/) pour récupérer des informations détaillées sur un réseau.
* [docker network rm](https://docs.docker.com/engine/reference/commandline/network_rm/) pour supprimer un réseau.
* `docker run --network` pour connecter un conteneur à un réseau (par défaut `bridge`).

## Ressources

* [docs.docker.com - About storage drivers](https://docs.docker.com/storage/storagedriver/) présente le **système de fichier par couche** des conteneurs et les différentes implémentations (ex : [overlay2](https://docs.docker.com/storage/storagedriver/overlayfs-driver/)).
* [www.linkedin.com - Linux technologies fundamental to containers](https://www.linkedin.com/pulse/linux-technologies-fundamental-containers-hossein-abedinzadeh-x9fjf)
* [docs.docker.com - Volumes](https://docs.docker.com/storage/volumes/)
* [docs.docker.com - Back up, restore, or migrate data volumes](https://docs.docker.com/storage/volumes/#back-up-restore-or-migrate-data-volumes)
* [docs.docker.com - Create a service which creates an NFS volume](https://docs.docker.com/storage/volumes/#create-a-service-which-creates-an-nfs-volume)
* [docs.docker.com - Create CIFS/Samba volumes](https://docs.docker.com/storage/volumes/#create-cifssamba-volumes)
* [docs.docker.com - Networking overview](https://docs.docker.com/network/)
