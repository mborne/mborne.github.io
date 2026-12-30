---
type: Outil
description: Client ACME en ligne de commande pour obtenir et renouveler des certificats SSL/TLS, avec script d'installation pour Ubuntu.
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - Sécurité
    - Génération de certificats
search:
    boost: 2
---

# certbot

[Certbot](https://certbot.eff.org/) est un outil en ligne de commande qui automatise l’obtention et le renouvellement de certificats SSL/TLS via le protocole ACME.

## Cas d'utilisation

* Obtention de certificats SSL/TLS auprès d'une autorité ACME (ex : [Let's Encrypt](../letsencrypt/index.md)).
* Renouvellement automatique de ces certificats.

## Installation

* [certbot/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/certbot/install.sh) ajoute le dépôt "ppa:certbot/certbot" et installe le package :

```bash
curl -sS https://mborne.github.io/outils/certbot/install.sh | bash
```

## Ressources

* [certbot.eff.org - instructions](https://certbot.eff.org/instructions) guide en fonction du cas d'utilisation.
