---
type: Outil
description: "Expérimentations autour de PostgreSQL : chargement de jeux de données dans PostGIS et gestion de l'historique des données."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - DevOps
    - Base de données
---

# PostgreSQL

[PostgreSQL](https://www.postgresql.org/) est un système de gestion de base de données relationnelle libre, étendu aux données spatiales par [PostGIS](https://postgis.net/).

## Cas d'utilisation

* Stockage et interrogation de **données spatiales** avec PostGIS
* **Historisation** des données à l'aide de triggers

## Utilisation

Quelques dépôts d'expérimentation :

* Chargement de données spatiales :
    * [mborne/postgis-integration](https://github.com/mborne/postgis-integration) permet de **charger des jeux de données dans PostGIS (naturalearth, adminexpress, ...)**.
* Historisation des données :
    * [mborne/pghs](https://github.com/mborne/pghs) est une tentative de généralisation du système de **gestion de l'historique des données PostgreSQL** utilisé pour la BDTOPO de l'IGN s'appuyant sur des [trigger PostgreSQL](https://docs.postgresql.fr/13/plpgsql-trigger.html) (2019, **archivé**)
