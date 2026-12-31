---
type: Outil
description: "Outil d'infrastructure as code de HashiCorp : installation, principales commandes, fournisseurs cloud, alternatives et exemples d'expérimentation."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - DevOps
    - Infrastructure as code
search:
    boost: 5
---

# Terraform

[Terraform](https://www.terraform.io/) est un outil **Infrastructure as code (IaC)** développé par HashiCorp.

## Cas d'utilisation

* Gestion **as code** des ressources d'un fournisseur cloud (AWS, Azure, GCP, clouders européens...)
* Création d'environnements **reproductibles**, faciles à supprimer et à recréer
* Configuration de services disposant d'un fournisseur (Kubernetes, Docker...)

## Points clés

* L'infrastructure est décrite dans un dossier à l'aide de fichiers HCL (voir [registry.terraform.io - google_compute_instance - Example Usage](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/compute_instance#example-usage))
* Les [providers](https://registry.terraform.io/browse/providers) correspondent aux systèmes cibles (AWS, Azure, GCP,...)

## Installation

* [learn.hashicorp.com - Install Terraform](https://learn.hashicorp.com/tutorials/terraform/install-cli) : Procédure d'installation de l'exécutable.
* [terraform/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/terraform/install.sh) ajoute le dépôt HashiCorp et assure l'installation du package :

```bash
curl -sS https://mborne.github.io/outils/terraform/install.sh | bash
```

## Utilisation

### Principales commandes

| Commande                                                                       | Description                                                            |
| ------------------------------------------------------------------------------ | ---------------------------------------------------------------------- |
| [terraform init](https://www.terraform.io/docs/cli/commands/init.html)         | Préparation du répertoire de travail (téléchargement des modules & co) |
| [terraform validate](https://www.terraform.io/docs/cli/commands/validate.html) | Contrôle du fichier de configuration                                   |
| [terraform plan](https://www.terraform.io/docs/cli/commands/plan.html)         | Visualisation des changements à appliquer sur l'infrastructure         |
| [terraform apply](https://www.terraform.io/docs/cli/commands/apply.html)       | Création ou modification de l'infrastructure                           |
| [terraform destroy](https://www.terraform.io/docs/cli/commands/destroy.html)   | Destruction de l'infrastructure                                        |

### Quelques fournisseurs

La page [registry.terraform.io - providers](https://registry.terraform.io/browse/providers) met en avant les principaux fournisseurs de cloud public :

* [AWS d'Amazon](https://registry.terraform.io/providers/hashicorp/aws/latest)
* [Azure de Microsoft](https://registry.terraform.io/providers/hashicorp/azurerm/latest)
* [Google Cloud Platform](https://registry.terraform.io/providers/hashicorp/google/latest)

Nous trouvons aussi les clouders européens :

* [OVHcloud](https://registry.terraform.io/providers/ovh/ovh/latest/docs)
* [Scaleway](https://registry.terraform.io/providers/scaleway/scaleway/latest) pour [https://www.scaleway.com](https://www.scaleway.com).
* [Hetzner Cloud Provider](https://registry.terraform.io/providers/hetznercloud/hcloud/latest/docs) pour [https://www.hetzner.com/cloud](https://www.hetzner.com/cloud)

Ainsi que les environnements d'exécution suivants :

* [kubernetes](https://registry.terraform.io/providers/hashicorp/kubernetes/latest)
* [docker](https://registry.terraform.io/providers/kreuzwerker/docker/latest)

### Exemples

Quelques exemples écrits pour **débuter avec Terraform** :

* [mborne/gke-playground](https://github.com/mborne/gke-playground) - Construction d'une petite zone d'atterrissage avec Terraform avec Google Kubernetes Engine (GKE) (**en français**)
* [mborne/gce-playground](https://github.com/mborne/gce-playground) - Utilisation de Terraform et de Ansible avec Google Compute Engine (GCE) (**en français**)
* [mborne/kvmbox](https://github.com/mborne/kvmbox) - Création de VM [KVM](../kvm/index.md) avec le fournisseur [libvirt](../libvirt/index.md) et [cloud-init](../cloud-init/index.md), et génération d'un inventaire [Ansible](../ansible/index.md) (en cours de construction, pour remplacer [mborne/vagrantbox](https://github.com/mborne/vagrantbox))
* [examples/docker-helloworld](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/terraform/examples/docker-helloworld/README.md) - Démarrage d'un conteneur nginx sur le démon Docker local

## Points d'attention

* **Licence** : Terraform n'est plus sous licence libre. [OpenTofu](../opentofu/index.md) en est un **fork** open source, créé suite à ce changement.
* **État (*state*)** : le fichier `terraform.tfstate` décrit les ressources créées et peut contenir des secrets en clair. Ne pas le versionner et choisir avec soin son stockage (voir [OpenTofu - Stockage de l'état](../opentofu/index.md#stockage-de-letat)).

## Ressources

Pour aller plus loin :

* [blog.stephane-robert.info - Formation de A à Z sur Terraform](https://blog.stephane-robert.info/docs/infra-as-code/provisionnement/terraform/introduction/)
* [roadmap.sh - Terraform](https://roadmap.sh/terraform)
* [registry.terraform.io - Providers](https://registry.terraform.io/browse/providers)
* [www.vagrantup.com - Vagrant vs. Terraform](https://www.vagrantup.com/intro/vs/terraform)
