---
type: Exemple de code
description: "Exemple Terraform / OpenTofu démarrant un conteneur nginx sur le démon Docker local, pour découvrir le cycle init, plan, apply et destroy."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Exemple de code
    - DevOps
    - Infrastructure as code
    - Docker
---

# docker-helloworld

Démarrage d'un conteneur nginx avec le fournisseur [kreuzwerker/docker](https://registry.terraform.io/providers/kreuzwerker/docker/latest/docs).

## Pré-requis

* [Terraform](../../index.md) ou [OpenTofu](../../../opentofu/index.md) (remplacer `terraform` par `tofu`)
* [Docker](../../../docker/index.md)

## Utilisation

```bash
terraform init
terraform plan
terraform apply
# vérifier l'accès
curl http://localhost:8000
# supprimer le conteneur et l'image
terraform destroy
```
