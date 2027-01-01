---
type: Rubrique
description: "Liens utiles sur Linux : images cloud Ubuntu et Debian, namespaces et cgroups pour les conteneurs, compilation du noyau avec QEMU."
tags:
    - Rubrique
    - DevOps
    - Linux
---

# Linux

## Images cloud

Pour la création de VM ([QEMU](../qemu/index.md), [cloud-init](../cloud-init/index.md)...) :

* <https://cloud-images.ubuntu.com/>
* <https://cloud.debian.org/images/cloud/>

## Conteneurs

* [Les namespaces](namespace/index.md)
* [fr.wikipedia.org - cgroups (control groups)](https://fr.wikipedia.org/wiki/Cgroups)

## Réseau

* [Netplan](netplan/index.md) : configuration réseau en YAML (Ubuntu, images cloud Debian)

## Scripts

* [linux/upgrade.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/linux/upgrade.sh) met à jour les paquets (Debian / Ubuntu) en attendant la fin d'une éventuelle mise à jour automatique :

```bash
curl -sS https://mborne.github.io/outils/linux/upgrade.sh | bash
```

* [linux/load-env.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/linux/load-env.sh) charge les variables d'un fichier `.env` dans le shell courant :

```bash
source load-env.sh .env
```

## Noyau

* [Compilation du noyau et démarrage avec QEMU](compilation-noyau/index.md)
