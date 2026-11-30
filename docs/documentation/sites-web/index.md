---
type: Panorama
description: Générateurs de site statique transformant des fichiers Markdown en site web (Jekyll, MkDocs, Zensical, Docsify) avec des exemples de mise en oeuvre.
tags:
    - Panorama
    - Documentation
    - Docs as code
---

# Générateurs de site

Un **générateur de site statique** transforme un **dépôt de fichiers Markdown** (et un fichier de configuration) en **site web** : pages HTML, menu de navigation, recherche, thème graphique.

Le résultat est un ensemble de fichiers statiques qui peut être publié sur n'importe quel hébergement web, en particulier avec GitHub Pages ou GitLab Pages (voir [Publier un site statique](../docs-as-code/site-statique/index.md)).

## Outils

- [Zensical](https://zensical.org/) : successeur de Material for MkDocs, compatible avec `mkdocs.yml`. C'est le générateur de ce site et des guides [docs as code](../docs-as-code/index.md).
- [MkDocs](https://www.mkdocs.org/) et [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) : très répandus, mais Material for MkDocs est en fin de vie (05/05/2027).
- [Jekyll](https://jekyllrb.com/) : rendu par défaut de GitHub Pages, aucune CI à écrire (un fichier `_config.yml` suffit).
- [Docsify](https://docsify.js.org/#/) : rendu dans le navigateur, sans étape de construction du site.

## Exemples

- [mborne.github.io](https://mborne.github.io/) ([sources](https://github.com/mborne/mborne.github.io)) : ce site, généré avec Zensical et publié par GitHub Actions.
- [docker-devbox](https://mborne.github.io/docker-devbox/) ([sources](https://github.com/mborne/docker-devbox)) : rendu par Jekyll avec un simple fichier `_config.yml` (thème `jekyll-theme-slate`), sans CI à écrire.
- [cours-patron-conception](https://mborne.github.io/cours-patron-conception/) ([sources](https://github.com/mborne/cours-patron-conception)) : généré avec [mborne/markdown-to-html](https://github.com/mborne/markdown-to-html), un générateur expérimental.

## Ressources

- [github.com - Static Site Generators](https://github.com/collections/static-site-generators)
- [jamstack.org - Site Generators](https://jamstack.org/generators/)
- [github.com - mborne.github.io - issue #23](https://github.com/mborne/mborne.github.io/issues/23) : migration de ce site vers Zensical
