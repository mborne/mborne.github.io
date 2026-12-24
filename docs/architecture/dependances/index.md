---
type: Concept
description: Principes communs aux gestionnaires de dépendances (descripteur, outil CLI, dépôts, numérotation des versions) et exemples pour Java, JavaScript, PHP, Python et Rust.
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Concept
    - Architecture
    - Gestion des dépendances
---

# La gestion des dépendances

## Principe

Un outil de gestion de dépendances s'appuie généralement sur :

* Un **descripteur de projet** qui **liste les dépendances et leurs versions**
* Un **utilitaire en ligne de commande pour télécharger les dépendances** et **construire le projet**
* Au moins un **dépôt public** permettant le téléchargement des dépendances (tout en ayant la **possibilité d'avoir des dépôts privés**)

## Numérotation des versions

Les **versions sont numérotées en respectant des conventions** (ex : `<MAJEUR>.<MINEUR>.<PATCH>`) **donnant un sens aux versions** :

* Changement de `MAJEUR` : changement cassant
* Changement de `MINEUR` : nouvelle fonctionnalité
* Changement de `PATCH` : correctif

Il est ainsi possible de **déclarer des contraintes sur les versions des dépendances** (ex : `^1.4.0` pour « toute version `1.x.y` à partir de `1.4.0` »). Voir [la gestion sémantique de version](../../devops/livrables/semver/index.md).

## Quelques exemples

| Langage | Outil | Descripteur | Dépôt public | Fiche |
| --- | --- | --- | --- | --- |
| Java | [Maven](https://maven.apache.org/) ([Maven in five minutes](https://maven.apache.org/guides/getting-started/maven-in-five-minutes.html)), [Gradle](https://gradle.org/) | `pom.xml` | [Maven Central](https://central.sonatype.com/) | [Java](../../outils/java/index.md) |
| JavaScript | [npm](https://www.npmjs.com/), [yarn](https://yarnpkg.com/) | `package.json` | [npmjs.com](https://www.npmjs.com/) | [JavaScript](../../outils/js/index.md) |
| PHP | [Composer](https://getcomposer.org/) | `composer.json` | [packagist.org](https://packagist.org/) | [PHP](../../outils/php/index.md) |
| Python | [pip](https://pip.pypa.io/), [uv](../../outils/uv/index.md) | `pyproject.toml` | [pypi.org](https://pypi.org/) | [Python](../../outils/python/index.md) |
| Rust | [cargo](https://doc.rust-lang.org/cargo/) | `Cargo.toml` | [crates.io](https://crates.io/) | [Rust](../../outils/rust/index.md) |

## Voir aussi

* [12 facteurs - II. Dépendances](../../devops/cloud/12-facteurs/index.md) qui invite à **déclarer explicitement et isoler les dépendances**.
* [Le stockage des livrables](../../devops/livrables/stockage-artefact/index.md) pour les dépôts publics et les gestionnaires d'artefact (dépôts privés).
