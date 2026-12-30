---
type: Outil
description: Génération de certificats de développement reconnus localement grâce à une autorité racine ajoutée aux stores, avec mises en garde sur les risques.
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - Sécurité
    - Génération de certificats
search:
    boost: 2
---

# mkcert

Offre une solution rapide pour générer des certificats reconnus par le système et le(s) navigateur(s) installés.

!!!warning "Mise en garde"
    - **Ne pas utiliser en entreprise** (par exemple à l'IGN).
    - **Comprendre le risque d'attaque man in the middle sur HTTPS en cas de vol du rootCA généré par mkcert**

## Cas d'utilisation

* Génération de certificats HTTPS de développement reconnus par le système et les navigateurs (ex : `localhost`, domaines locaux d'une devbox)

## Principe de fonctionnement

* Génère un certificat racine autorité
* Ajoute ce certificat aux différents stores (système, navigateurs,...)
* Génère des certificats de développement à l'aide de ce certificat racine

## Installation

* [github.com - FiloSottile/mkcert - Installation](https://github.com/FiloSottile/mkcert#installation)
* [github.com - FiloSottile/mkcert - Latest release](https://github.com/FiloSottile/mkcert/releases/latest)
* [mkcert/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/mkcert/install.sh) assure le téléchargement du binaire en `/usr/local/bin/mkcert` :

```bash
curl -sS https://mborne.github.io/outils/mkcert/install.sh | bash
```

## Utilisation

* [mborne/docker-devbox - traefik/mkcert.md](https://github.com/mborne/docker-devbox/blob/8304f8a6a1ea195b5f099e2ecbd89c0fba70f54c/traefik/mkcert.md)
* [mborne/docker-devbox - cert-manager - mkcert](https://github.com/mborne/docker-devbox/tree/8304f8a6a1ea195b5f099e2ecbd89c0fba70f54c/cert-manager#mkcert)

## Ressources

* [github.com - FiloSottile/mkcert](https://github.com/FiloSottile/mkcert)
* [issue #377 - possibility to limit down the rootCA on a specific domain](https://github.com/FiloSottile/mkcert/issues/377) à surveiller (refactoring nécessaire pour signer à l'aide d'un "intermediateCA.{cert|key}" en supprimant "rootCA.key"?)
