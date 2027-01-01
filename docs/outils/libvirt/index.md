---
type: Outil
description: "Bibliothèque et démon de gestion d'hyperviseurs (QEMU/KVM, Xen, LXC) : installation, commandes virsh et création scriptée d'une VM Ubuntu avec cloud-init."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - DevOps
    - Virtualisation
search:
    boost: 5
---

# libvirt

libvirt est une bibliothèque C et un démon (libvirtd / virtd) qui fournit :

- Une API uniforme pour gérer différents hyperviseurs ([QEMU](../qemu/index.md) / [KVM](../kvm/index.md), Xen, LXC, etc.),
- Des outils en ligne de commande (`virsh`, `virt-install`, `virt-manager`),
- Une gestion centralisée des VM (stockage, réseau, snapshots, etc.).

## Cas d'utilisation

- Création et administration de **VM Linux** sur un poste ou un serveur, en ligne de commande ou avec une interface graphique
- Création **scriptée** de VM à partir d'images cloud et de [cloud-init](../cloud-init/index.md)
- Mise en place de **réseaux virtuels** entre VM (NAT, bridge, DHCP et DNS intégrés)
- Fournisseur de VM pour d'autres outils (ex : [Vagrant](../vagrant/index.md))

## Installation

Le script [libvirt/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/libvirt/install.sh) installe la base libvirt ainsi que les outils utiles pour gérer des VM localement ([QEMU](../qemu/index.md) via `qemu-kvm`, `virt-install`...) et ajoute l'utilisateur aux groupes `libvirt` et `kvm` :

```bash
curl -sS https://mborne.github.io/outils/libvirt/install.sh | bash
```

## Utilisation

### Commandes courantes

```bash
# lister les machines virtuelles
virsh list --all

# afficher les réseaux libvirt
virsh net-list

# démarrer une interface graphique de gestion
virt-manager &
```

### Création d'une VM

!!! warning "ATTENTION"
    - genisoimage et mkpasswd sont installés s'ils sont absents
    - Le dossier `/var/lib/libvirt/disks` est créé et utilisé pour le stockage des disques.

Le script [libvirt/create-ubuntu-server.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/libvirt/create-ubuntu-server.sh) illustre :

- Le téléchargement d'une image [ubuntu cloud](https://cloud-images.ubuntu.com/)
- La création d'un disque basé sur cette image et redimensionné avec [qemu-img](../qemu/index.md#images-de-base-backing-file)
- La génération d'un disque [cloud-init](../cloud-init/index.md) au format ISO avec **genisoimage**
- Le démarrage de la VM à l'aide de **virt-install** (`--virt-type kvm`)

```bash
# Créer une VM node-1
curl -sS https://mborne.github.io/outils/libvirt/create-ubuntu-server.sh | UBUNTU_PASSWORD=ChangeIt VM_NAME=node-1 bash

# Vérifier qu'elle est démarrée
virsh list

# Inspecter les fichiers
ls -lh /var/lib/libvirt/disks

# Se connecter
virsh console node-1

# Pour supprimer la VM :
virsh destroy node-1
virsh undefine node-1

# Pour supprimer ses données :
rm -rf /var/lib/libvirt/disks/node-1.*
```

### Guides

- [libvirt - Configuration de la résolution de nom](dns-resolved/index.md)

## Points d'attention

- **Création d'un réseau local** : le réseau `default` crée sur l'hôte un bridge `virbr0` (`192.168.122.0/24`, NAT, DHCP et DNS avec `dnsmasq`), qui peut entrer en conflit avec un réseau existant. La plage se modifie avec `sudo virsh net-edit default`.
- **Groupe `libvirt`** : ses membres pilotent le démon système (`qemu:///system`) sans mot de passe, ce qui équivaut à un accès `root` sur l'hôte.
- **Prise en compte des groupes** : après l'installation, se reconnecter pour que l'ajout aux groupes `libvirt` et `kvm` soit effectif.

## Ressources

- [libvirt.org](https://libvirt.org/)
- [documentation.ubuntu.com - libvirt](https://documentation.ubuntu.com/server/how-to/virtualisation/libvirt/)
- [phoenixnap.com - How to Install KVM on Ubuntu 20.04](https://phoenixnap.com/kb/ubuntu-install-kvm)
- [computingforgeeks.com - Install KVM Hypervisor on Ubuntu 22.04|20.04](https://computingforgeeks.com/install-kvm-hypervisor-on-ubuntu-linux/)
