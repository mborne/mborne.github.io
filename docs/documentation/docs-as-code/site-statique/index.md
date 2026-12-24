---
type: Guide pratique
description: Publication d'une documentation Markdown sous forme de site statique avec Zensical sur GitHub Pages ou GitLab Pages.
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Guide pratique
    - Documentation
    - Docs as code
---

# Publier un site statique

## Principe

Deuxième étape de [docs as code](../index.md) : **générer un site statique** à partir des fichiers Markdown et le **publier avec la fonctionnalité "pages"** de l'usine logicielle (GitHub Pages, GitLab Pages). Le site apporte un menu de navigation, une recherche et une mise en forme homogène.

L'exemple ci-dessous s'appuie sur [Zensical](https://zensical.org/), successeur de Material for MkDocs (voir [Générateurs de site](../../sites-web/index.md) pour les alternatives).

## Créer le projet

```bash
pip install zensical
zensical new .
```

La commande `zensical new` crée :

- `zensical.toml` : configuration du site (nom, navigation, thème) ;
- `docs/index.md` : page d'accueil ;
- `.github/workflows/docs.yml` : workflow de publication sur GitHub Pages.

Un fichier `mkdocs.yml` existant est également pris en charge (c'est le cas de ce site).

## Prévisualiser en local

```bash
zensical serve
# ouvrir http://localhost:8000
```

## Publier avec GitHub Pages

- Dans les paramètres du dépôt (*Settings > Pages*), choisir la source **GitHub Actions**.
- Le workflow généré construit le site avec `zensical build --clean` et le publie à chaque modification de la branche `main`.

Ce site utilise une variante avec [uv](https://docs.astral.sh/uv/) : voir [.github/workflows/ci.yml](https://github.com/mborne/mborne.github.io/blob/main/.github/workflows/ci.yml).

## Publier avec GitLab Pages

Avec GitLab, un job `pages` dans le fichier `.gitlab-ci.yml` suffit (GitLab publie par défaut le dossier `public`, d'où l'option `publish: site`) :

```yaml
pages:
  image: python:3
  script:
    - pip install zensical
    - zensical build --clean
  pages:
    publish: site
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
```

## Vérifier

Après l'exécution de la CI, le site est accessible à l'adresse `https://<utilisateur>.github.io/<dépôt>/` (GitLab : `https://<utilisateur>.gitlab.io/<dépôt>/`).

## Exemple

Ce site est un exemple complet : [mborne/mborne.github.io](https://github.com/mborne/mborne.github.io) (voir [mkdocs.yml](https://github.com/mborne/mborne.github.io/blob/main/mkdocs.yml) pour la navigation, les plugins et les extensions Markdown).

Pour aller plus loin : [Contrôler la documentation en CI](../controles/index.md).

## Ressources

- [zensical.org - Publish your site](https://zensical.org/docs/publish-your-site/)
