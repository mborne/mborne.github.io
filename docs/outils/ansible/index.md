---
type: Outil
description: "Gestionnaire de configuration sans agent (SSH) : points clés, installation sur Ubuntu ou en venv, principaux exécutables, exemples de rôles et ressources."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - DevOps
    - Infrastructure as code
search:
    boost: 5
---

# Ansible

Ansible est un outil permettant d'automatiser la configuration et le déploiement de systèmes.

## Cas d'utilisation

* **Configuration** de machines et de VM (paquets, fichiers, services) depuis un poste d'administration.
* **Déploiement** d'applications et de clusters (ex : Kubernetes avec K3S) sur un parc de machines.
* Partage de **rôles réutilisables** entre projets (Ansible Galaxy).

## Points clés

* Ansible utilise le **format YAML** pour décrire les tâches à exécuter.
* Les scripts de déploiement sont **déclaratifs** et **idempotents** (rejouer un script ne provoque pas d'effet de bord).
* Ansible fonctionne **sans agent** (connexion SSH ou appel d'API sur les systèmes administrés).
* Les tâches sont organisées en **playbooks**, eux-mêmes structurés en **rôles réutilisables**.
* Ansible peut gérer des infrastructures complexes via des **inventaires statiques ou dynamiques**.
* Ansible **doit être exécuté sur un hôte Linux** (c.f. [docs.ansible.com - Can Ansible run on Windows?](https://docs.ansible.com/ansible/latest/user_guide/windows_faq.html#can-ansible-run-on-windows)) mais est **capable de gérer des machines windows avec Ansible** à l'aide de [modules dédiés](https://docs.ansible.com/ansible/latest/collections/ansible/windows/index.html#modules).

## Pré-requis

* Une machine ou VM sous Linux (c.f. [docs.ansible.com - Can Ansible run on Windows?](https://docs.ansible.com/ansible/latest/user_guide/windows_faq.html#can-ansible-run-on-windows))
* [Configurer les variables d'environnement pour utilisation d'un proxy sortant](../../devops/reseau/flux/proxy-sortant/proxy-env-vars.md)

## Installation

* [docs.ansible.com - Installation Guide](https://docs.ansible.com/ansible/latest/installation_guide/index.html#installation-guide) documente l'installation.
* [ansible/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/ansible/install.sh) traite le cas Ubuntu avec l'ajout du dépôt "ppa:ansible/ansible" et l'installation du package :

```bash
curl -sS https://mborne.github.io/outils/ansible/install.sh | bash
```

* [ansible/create-venv.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/ansible/create-venv.sh) exploite `python3 -m venv ~/ansible-venv` pour isoler l'installation :

```bash
# Pour créer ~/ansible-venv :
curl -sS https://mborne.github.io/outils/ansible/create-venv.sh | bash

# Pour l'utiliser :
source ~/ansible-venv/bin/activate
```

* Pour tester l'installation :

```bash
ansible --version
ansible -l localhost -m ping localhost
```

## Utilisation

### Les principaux exécutables

Ansible se décompose en plusieurs programmes :

| Exécutable                                                                            | Fonction                                                                                                         |
|---------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| [ansible](https://docs.ansible.com/ansible/latest/cli/ansible.html)                   | Exécuter une tâche sur les machines d'un inventaire                                                              |
| [ansible-playbook](https://docs.ansible.com/ansible/latest/cli/ansible-playbook.html) | Exécuter une liste de tâche (playbook) sur les machines d'un inventaire                                          |
| [ansible-galaxy](https://docs.ansible.com/ansible/latest/cli/ansible-galaxy.html)     | Création et téléchargement de playbook partagés via [galaxy.ansible.com](https://galaxy.ansible.com/) ou via git |
| [ansible-vault](https://docs.ansible.com/ansible/latest/cli/ansible-vault.html)       | Gestion de fichiers chiffrés pour le stockage des secrets                                                        |

### Exemples

Les exemples du cours [DevOps avec des VM](https://mborne.github.io/cours-devops/vm.html) :

* [github.com - mborne/vagrantbox](https://github.com/mborne/vagrantbox#vagrantbox) qui permet de configurer des VM de DEV avec Ansible.
* [github.com - mborne/geostack-deploy - ansible](https://github.com/mborne/geostack-deploy/tree/master/ansible#readme) qui illustre le déploiement de GeoStack sur les VM [vagrantbox](https://github.com/mborne/vagrantbox#vagrantbox)
* [github.com - mborne/k3s-deploy](https://github.com/mborne/k3s-deploy#k3s-deploy) qui permet de déployer un cluster Kubernetes avec [K3S](https://k3s.io/) sur les VM [vagrantbox](https://github.com/mborne/vagrantbox#vagrantbox).

Quelques **rôles ansible** principalement écrits pour expérimenter des déploiements sur Raspberry PI et sur une VM perso bon marché (<https://www.quadtreeworld.net/>) :

* [mborne/ansible-docker-ce](https://github.com/mborne/ansible-docker-ce) permet de **déployer docker (community edition)** en suivant les recommandations de [docker-bench-for-security](https://github.com/docker/docker-bench-security?tab=readme-ov-file#docker-bench-for-security).
* [mborne/ansible-traefik](https://github.com/mborne/ansible-traefik) permet de **déployer traefik en tant que service systemd** (pour éviter le partage de réseau dans docker et faciliter le filtrage par IP)
* [mborne/ansible-ufw](https://github.com/mborne/ansible-ufw) permet de configurer [Uncomplicated Firewall (UFW)](https://doc.ubuntu-fr.org/ufw) avec ansible.
* [mborne/ansible-nfs-server](https://github.com/mborne/ansible-nfs-server) permet de déployer un serveur NFS (pour expérimenter le stockage ReadWriteMany (RWX) dans Kubernetes)

Quelques exemples complémentaires :

* [github.com - geerlingguy/ansible-for-devops](https://github.com/geerlingguy/ansible-for-devops?tab=readme-ov-file#ansible-for-devops-examples) pour les exemples associés au livre [Ansible for DevOps](https://www.ansiblefordevops.com/) de Jeff Geerling qui met à disposition de nombreuses ressources pour ansible (c.f. <https://ansible.jeffgeerling.com/>).
* [github.com - osm-fr/ansible-scripts](https://github.com/osm-fr/ansible-scripts#readme) qui illustre l'utilisation de Ansible pour la gestion des [serveurs openstreetmap.fr](https://github.com/osm-fr/ansible-scripts/blob/master/hosts)

## Ressources

* [docs.ansible.com - Basic Concepts](https://docs.ansible.com/ansible/latest/network/getting_started/basic_concepts.html)
* [docs.ansible.com - Getting started with Ansible](https://docs.ansible.com/ansible/latest/getting_started/index.html)
    * [docs.ansible.com - How to build your inventory](https://docs.ansible.com/ansible/2.9/user_guide/intro_inventory.html)
* [docs.ansible.com - Best Practices](https://docs.ansible.com/ansible/2.9/user_guide/playbooks_best_practices.html#best-practices)
* [Ansible Galaxy](https://galaxy.ansible.com/) qui présente les dépôt de playbook partagés.
* [blog.stephane-robert.info - Maîtriser Ansible](https://blog.stephane-robert.info/docs/infra-as-code/gestion-de-configuration/ansible/introduction/) pour un **cours complet en Français**.
