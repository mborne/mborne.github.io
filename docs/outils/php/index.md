---
type: Langage de programmation
description: "Langage de programmation web : scripts d'installation (PHP, Composer, Symfony CLI), gestion des dépendances, maintenance des versions et bonnes pratiques."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Langage de programmation
    - Programmation
    - PHP
    - Gestion des dépendances
search:
    boost: 5
---

# PHP

[PHP](https://www.php.net/) est un langage interprété principalement utilisé pour le développement d'applications web côté serveur.

## Installation

* [php/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/php/install.sh) assure l'installation de l'exécutable PHP (NB : le serveur **apache2 n'est pas installé**, préférence pour `symfony server:start`) :

```bash
curl -sS https://mborne.github.io/outils/php/install.sh | bash
```

* [php/install-composer.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/php/install-composer.sh) assure l'installation de l'exécutable [PHP Composer](https://getcomposer.org/) en `/usr/local/bin/composer` :

```bash
curl -sS https://mborne.github.io/outils/php/install-composer.sh | bash
```

* [php/install-symfony.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/php/install-symfony.sh) assure l'installation de [Symfony CLI](https://symfony.com/doc/current/setup.html#creating-symfony-applications) en `/usr/local/bin/symfony` :

```bash
curl -sS https://mborne.github.io/outils/php/install-symfony.sh | bash
```

## Gestion des dépendances

* [PHP Composer](https://getcomposer.org/) permet le téléchargement des dépendances PHP décrites dans le fichier "composer.json" (équivalent à npm, maven, pip...)
* [packagist.org](https://packagist.org/explore/popular) est le dépôt public pour les packages PHP.

```bash
# affiche les mises à jour possibles
composer outdated
```

## Bibliothèques

### Frameworks

* [www.hostinger.com - 11 Best PHP Frameworks For Beginner to Pro Developers](https://www.hostinger.com/tutorials/best-php-framework) présente un comparatif des principaux frameworks (Laravel, CodeIgniter, Symfony,...)

### Recherche de bibliothèques

* [packagist.org - Popular Packages](https://packagist.org/explore/popular) permet de découvrir les bibliothèques les plus utilisées et de rechercher celles dont on a besoin (par exemple, pour [manipuler des fichiers Excel](https://packagist.org/explore/popular?query=excel)).

## Bonnes pratiques

* [PHP - Les bonnes pratiques](bonnes-pratiques/index.md)
* [Mise en forme automatique du code avec PHP-CS-Fixer](php-cs-fixer/index.md)
* [PHP - La bonne manière](https://eilgin.github.io/php-the-right-way/) ira beaucoup plus loin en détaillant les différents points

## Points d'attention

Versions maintenues du langage et compatibilité des outils :

* [PHP Supported Versions](https://www.php.net/supported-versions) permet de connaître les versions PHP maintenues
* [PHPUnit - Supported Versions](https://phpunit.de/supported-versions.html) permet de connaître les versions PHP supportées en fonction des versions PHPUnit
* [PHP-CS-Fixer - Supported PHP Versions](https://github.com/PHP-CS-Fixer/PHP-CS-Fixer?tab=readme-ov-file#supported-php-versions) présente les versions de PHP supportées par php-cs-fixer

## Ressources

* [roadmap.sh - PHP Roadmap](https://roadmap.sh/php) propose un ordre d'apprentissage
* [medium.com - @dimdev - 9 PHP runtimes: performance benchmark](https://medium.com/@dimdev/9-php-runtimes-performance-benchmark-cbc0527b9df9) : comparaison des différents runtimes (apache+mod_php, nginx+php-fpm, [FrankenPHP](https://frankenphp.dev/),...)
