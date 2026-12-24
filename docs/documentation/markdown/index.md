---
type: Concept
description: "Le format Markdown pour la documentation : intérêt, variantes et extensions (CommonMark, GFM, MkDocs, en-tête YAML), limites et ressources."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Concept
    - Documentation
    - Markdown
---

# Rédiger la documentation en Markdown

[Markdown](https://fr.wikipedia.org/wiki/Markdown) est un **format texte léger** : la mise en forme (titres, listes, liens, tableaux,...) est exprimée par quelques caractères.

## Intérêt

- Les fichiers sont **lisibles tels quels** et **faciles à versionner** (voir [Docs as code](../docs-as-code/index.md)).
- Le format est **rendu nativement par GitHub et GitLab**.
- Il sert de **format source à la plupart des générateurs de site**.
- Le format est globalement **portable** (malgré des [variantes](#variantes-et-extensions)) : contrairement aux syntaxes propres à certains wikis (ex : wikitext de MediaWiki, format de stockage de Confluence), le contenu ne dépend pas d'un outil et passe facilement d'un rendu à l'autre.
- C'est le **format d'échange privilégié avec les LLM** (voir [Markdown et IA](ia/index.md)).

## Variantes et extensions

- [CommonMark](https://commonmark.org/) spécifie le **socle commun** de la syntaxe.
- [GitHub Flavored Markdown (GFM)](https://github.github.com/gfm/) y ajoute notamment les tableaux, les listes de tâches et le texte barré.
- Les **générateurs de site** ajoutent leurs propres extensions (ex : [admonitions](https://zensical.org/docs/authoring/admonitions/), [onglets](https://zensical.org/docs/authoring/content-tabs/) et [grilles de cartes](https://zensical.org/docs/authoring/grids/) avec Zensical).
- Un **[en-tête YAML](en-tete-yaml/index.md)** (*front matter*) placé en début de fichier porte les métadonnées de la page (titre, description, tags...).

## Limites

- **Rendu variable** : un fichier utilisant des extensions peut s'afficher différemment selon l'outil (ex : un bloc `!!!info` n'est pas mis en forme par GitHub).
- **Ancres générées différemment** : `## Contrôles` devient `#contrôles` sur GitHub mais `#controles` avec MkDocs, ce qui casse les liens internes d'un rendu à l'autre.
- **Tableaux limités** : pas de fusion de cellules, contenu sur plusieurs lignes difficile à écrire, tableaux larges peu lisibles en texte brut (préférer un fichier CSV pour les données).
- **Mise en page sommaire** : pas de contrôle sur la taille des images, les colonnes ou les sauts de page. Le recours au HTML est possible mais nuit à la lisibilité.
- **Pas de réutilisation native** : pas d'inclusion de fichiers ni de variables, ces fonctionnalités dépendent du générateur de site.

## Ressources

- [www.markdownguide.org - Basic Syntax](https://www.markdownguide.org/basic-syntax/) pour les **éléments de base** (titres, emphase, listes, liens, images, code).
- [www.markdownguide.org - Extended Syntax](https://www.markdownguide.org/extended-syntax/) pour les **extensions courantes** (tableaux, blocs de code délimités, notes de bas de page, listes de tâches).
- [tablesgenerator.com - markdown_tables](https://www.tablesgenerator.com/markdown_tables) pour **produire des tableaux** sans les aligner à la main.
- [Contrôler la documentation en CI](../docs-as-code/controles/index.md) pour vérifier la syntaxe et les liens.
