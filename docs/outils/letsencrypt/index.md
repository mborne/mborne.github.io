---
type: Outil
description: "Autorité de certification gratuite basée sur le protocole ACME : challenges HTTP et DNS, outils associés (certbot, traefik, lego, cert-manager) et mises en garde."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - Sécurité
    - Génération de certificats
    - DNS
search:
    boost: 5
---

# LetsEncrypt

[Let's Encrypt](https://letsencrypt.org/) fournit gratuitement des certificats serveurs signés par une autorité de certification reconnue par les navigateurs et les systèmes. L'idée de base est de lever le frein financier pour la généralisation de l'utilisation de HTTPS.

## Cas d'utilisation

* Création de certificats pour des serveurs exposés sur internet (challenge HTTP)
* Création de certificats pour des applications non exposées sur internet (ex : site intranet) grâce aux challenges DNS
* [Création d'un certificat wildcard](./wildcard/index.md) grâce aux challenges DNS

## Principe

La création des certificats s'appuie sur le protocole [ACME](https://datatracker.ietf.org/doc/html/rfc8555) qui est mis en oeuvre via une API. Ce protocole contrôle la propriété des domaines avec des [challenges](https://letsencrypt.org/docs/challenge-types/) apportant soit :

* La preuve du contrôle du serveur (challenge HTTP)
* La preuve du contrôle du domaine (challenge DNS).

## Utilisation

* [certbot](../certbot/index.md) permet de gérer la création de certificat en ligne de commande pour des serveurs nginx, apache,...
* [traefik](https://doc.traefik.io/traefik/https/acme/) intègre la génération automatique de certificats LetsEncrypt.
* [lego](https://go-acme.github.io/lego/) automatise le traitement des challenges DNS en faisant appel à l'[API des providers](https://go-acme.github.io/lego/dns/).
* [cert-manager](https://cert-manager.io/) utilisable en contexte Kubernetes met lui à disposition une [implémentation du protocole ACME](https://cert-manager.io/docs/configuration/acme/).

## Points d'attention

* L'autorité de certification intermédiaire doit être diffusée au niveau du serveur web (i.e. de configurer le serveur web avec **fullchain.pem**)
    * Firefox embarque la CA racine et la CA intermédiaire, ce n'est pas le cas des store ubuntu et ça pose problème pour des clients en ligne de commande tel `curl`.
* [www.sslshopper.com](https://www.sslshopper.com/ssl-checker.html) permet de vérifier que c'est bien le cas si le domaine est exposé.
* L'utilitaire [openssl](https://www.sslshopper.com/article-most-common-openssl-commands.html) sera votre ami si ça se complique.

## Ressources

* [letsencrypt.org - How It Works](https://letsencrypt.org/how-it-works/)
* [letsencrypt.org - Chain of trust (chaîne de certification)](https://letsencrypt.org/certificates/)
