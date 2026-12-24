---
type: Guide pratique
description: "Mise en place de contrôles de la documentation en CI : lint Markdown, vérification des liens et build strict."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Guide pratique
    - Documentation
    - Docs as code
    - Markdown
---

# Contrôler la documentation en CI

## Principe

Troisième étape de [docs as code](../index.md) : **vérifier automatiquement la documentation** à chaque *merge request* / *pull request*, comme on le fait pour le code avec des tests.

## Vérifier la syntaxe Markdown

- [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2#readme) contrôle la syntaxe et l'homogénéité des fichiers Markdown (configuration dans un fichier `.markdownlint.yml`).

```bash
npx markdownlint-cli2 "docs/**/*.md"
```

## Contrôler les liens externes

- [markdown-link-check](https://github.com/tcort/markdown-link-check#readme) vérifie que les liens répondent. Un fichier de configuration permet d'exclure les sites qui bloquent les robots (ex : `medium.com`).

```bash
npx -y markdown-link-check -c markdown-link-check.config.json ./docs
```

## Construire le site en mode strict

Avec Zensical, `zensical build --strict` échoue en cas d'avertissement. La section `validation` du fichier de configuration contrôle les liens internes et les ancres (voir les [limites de Markdown](../../markdown/index.md#limites)). Extrait du [mkdocs.yml](https://github.com/mborne/mborne.github.io/blob/main/mkdocs.yml) de ce site :

```yaml
validation:
  invalid_links: true
  invalid_link_anchors: true
```

!!!warning "Pages absentes de la navigation"

    Zensical ne signale pas les pages absentes de `nav` : ce point est à vérifier à la main. Avec MkDocs, `mkdocs build --strict` le contrôle via `validation.nav.omitted_files`.

## Exécuter les contrôles en CI

Exemple de workflow GitHub Actions exécuté sur chaque *pull request* :

```yaml
name: docs
on: pull_request
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npx markdownlint-cli2 "docs/**/*.md"
      - run: npx -y markdown-link-check -c markdown-link-check.config.json ./docs
      - run: pip install zensical
      - run: zensical build --clean --strict
```

## Ressources

- [zensical.org - Validation](https://zensical.org/docs/setup/validation/)
- [www.mkdocs.org - Configuration - validation](https://www.mkdocs.org/user-guide/configuration/#validation)
