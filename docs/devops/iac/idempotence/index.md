---
type: Bonnes pratiques
description: Illustration par un exemple et un contre-exemple de l'idempotence attendue des scripts de déploiement (ajout de clés SSH).
tags:
    - Bonnes pratiques
    - DevOps
    - Infrastructure as code
---

# L'idempotence des scripts de déploiement

## Cas d'école

Je souhaite configurer l'authentification SSH en renseignant les clés publiques (ex : <https://github.com/mborne.keys>) pour un utilisateur (ex : `mborne`).

## Contre-exemple

J'ajoute les clés en question au fichier `/home/${USER}/authorized_keys` : **Pas bien!** (avec plusieurs exécutions, le fichier grossira inutilement)

## Exemple

Je m'assure que les clés en question sont bien dans le fichier `/home/${USER}/authorized_keys` : **Bien!**
