---
type: Outil
description: "Création de VM de développement reproductibles à partir d'un Vagrantfile : installation, utilisation, licence et alternatives."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - DevOps
    - Infrastructure as code
    - Virtualisation
search:
    boost: 5
---

# Vagrant

[Vagrant](https://www.vagrantup.com/) permet de créer des machines virtuelles de manière simple et reproductible à partir d'un fichier `Vagrantfile` (i.e. *as code*).

!!!warning "Licence et disparition des box publiques"

    Vagrant n'est plus sous licence libre et le registre public de box ferme le 31 décembre 2026 : voir [Points d'attention](#points-dattention).

## Cas d'utilisation

* Création d'une **VM de développement** partageable avec le code d'un projet
* Création de **plusieurs VM** pour tester un déploiement (ex : avec [Ansible](../ansible/index.md))
* **Apprentissage** de la création de VM *as code*

## Points clés

* Vagrant supporte plusieurs systèmes de virtualisation tels VirtualBox et VMware (voir [www.vagrantup.com - providers](https://www.vagrantup.com/docs/providers)).
* Il s'appuie sur des images de VM au format `.box`, propres à un système de virtualisation (`virtualbox`, `libvirt` (KVM)...).
* Une box désignée par son seul nom (ex : `ubuntu/jammy64`) est téléchargée depuis le registre public de HashiCorp, qui ferme (voir [Points d'attention](#points-dattention)). Une box peut aussi être désignée par une URL ou un fichier local.

## Installation

* [https://www.vagrantup.com/downloads](https://www.vagrantup.com/downloads) permet le **téléchargement pour Windows et MacOS** et donne les instructions pour l'**utilisation du dépôt APT pour l'installation sur une machine Debian/Ubuntu**
* [vagrant/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/vagrant/install.sh) ajoute au besoin le dépôt hashicorp et installe l'exécutable vagrant :

```bash
curl -sS https://mborne.github.io/outils/vagrant/install.sh | bash
```

* [vagrant/install-vagrant-libvirt.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/vagrant/install-vagrant-libvirt.sh) assure l'installation du [plugin "vagrant-libvirt" pour KVM](https://github.com/vagrant-libvirt/vagrant-libvirt) :

```bash
curl -sS https://mborne.github.io/outils/vagrant/install-vagrant-libvirt.sh | bash
```

## Utilisation

Création et utilisation d'une VM jetable :

```bash
# Si vagrant dans WSL2
export VAGRANT_WSL_ENABLE_WINDOWS_ACCESS="1"

# Si utilisation de KVM (nécessite une box compatible, ce qui n'est pas le cas de l'exemple)
export VAGRANT_DEFAULT_PROVIDER=libvirt

# Préparation d'un dossier pour la VM
mkdir vagrant/helloworld
cd vagrant/helloworld

# Création du Vagrantfile dans ce dossier avec le nom et l'URL de la box
# (box Ubuntu 24.04 pour VirtualBox du dépôt mborne/vagrantbox)
vagrant init vagrantbox/ubuntu-24.04 https://github.com/mborne/vagrantbox/releases/download/box-ubuntu-24.04-20261213.0/ubuntu-24.04-virtualbox.box

# Afficher l'aide de vagrant
vagrant -h

# Démarrage de la VM
vagrant up

# Ouverture d'un terminal
vagrant ssh
```

### Guides

* [TP de prise en main](prise-en-main/index.md), dans le cadre du cours [DevOps avec des VM](https://mborne.github.io/cours-devops/vm.html)

## Points d'attention

* **Disparition des box publiques** : HashiCorp [ferme son registre](https://developer.hashicorp.com/hcp/docs/vagrant/hcp-vagrant-eol) HCP Vagrant (ex Vagrant Cloud) le **31 décembre 2026**.
    * Les `Vagrantfile` désignant une box par son seul nom (`generic/ubuntu2204`, `bento/ubuntu-24.04`...) ne fonctionneront plus, sauf si la box est déjà présente sur le poste (`vagrant box list`).
    * Canonical [ne publie plus de box](https://documentation.ubuntu.com/public-images/public-images-explanation/vagrant) depuis Ubuntu 24.04. Celles des versions 20.04 et 22.04 sont hébergées sur [cloud-images.ubuntu.com](https://cloud-images.ubuntu.com/).
    * Pour continuer à utiliser Vagrant, désigner la box par son URL (`config.vm.box_url`), après l'avoir au besoin construite et hébergée soi-même (ex : [mborne/vagrantbox](https://github.com/mborne/vagrantbox/blob/HEAD/docs/box.md), à partir de l'image cloud d'Ubuntu).
* **Licence** : HashiCorp a [modifié la licence](https://fr.wikipedia.org/wiki/Vagrant#Licence) de ses produits, dont Vagrant. L'outil n'est plus recommandé par le [SILL](https://code.gouv.fr/sill/detail?name=Vagrant) depuis le 25 septembre 2023.
* **Pérennité** : contrairement à [Terraform](../terraform/index.md), forké en [OpenTofu](../opentofu/index.md), Vagrant ne semble pas trouver de successeur.
* **Alternatives** : [Multipass](../multipass/index.md) avec [cloud-init](../cloud-init/index.md) pour des VM, ou les conteneurs avec [Docker](../docker/index.md), désormais largement plus utilisés pour les environnements de développement.

## Ressources

* [Vagrant - getting started](https://learn.hashicorp.com/collections/vagrant/getting-started) qui guide pour **débuter en l'absence d'un proxy HTTP** (par exemple sur une machine perso connectée à une box internet standard).
* [developer.hashicorp.com - Deprecation of HCP Vagrant](https://developer.hashicorp.com/hcp/docs/vagrant/hcp-vagrant-eol)
* [gist.github.com - wpscholar/vagrant-cheat-sheet.md](https://gist.github.com/wpscholar/a49594e2e2b918f4d0c4#file-vagrant-cheat-sheet-md) qui liste les **principales commandes de vagrant**.
