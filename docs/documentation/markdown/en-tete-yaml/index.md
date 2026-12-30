---
type: Concept
description: "L'en-tête YAML (front matter) d'un fichier Markdown : rôle, outils qui l'exploitent et choix des champs pour un projet."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Concept
    - Documentation
    - Markdown
---

# En-tête YAML (front matter)

L'**en-tête YAML** (*front matter*) est un bloc placé au tout début d'un fichier [Markdown](../index.md), entre deux lignes `---`, qui porte les **métadonnées** de la page. Il ne fait pas partie de la syntaxe Markdown : ce sont les outils qui le lisent qui lui donnent un sens.

```markdown
---
type: Concept
description: "Exemple : une phrase qui résume la page."
tags:
    - Documentation
---

# Titre de la page
```

## Qui l'exploite ?

- **Les générateurs de site** (voir [Générateurs de site](../../sites-web/index.md)) :
    - Zensical ou MkDocs : `description` devient la balise `<meta name="description">` (aperçus de lien, moteurs de recherche), `tags` alimente les pages de tags, `search` règle la recherche ;
    - Jekyll : `layout`, `title` ;
    - Docusaurus : `sidebar_position`, `slug`.
- **Les forges** : GitHub affiche l'en-tête sous forme de tableau en haut du fichier.
- **Les agents IA** : le fichier `SKILL.md` d'une skill commence par `name` et `description`, que l'agent lit pour décider de charger la skill (voir [Markdown et IA](../ia/index.md)).
- **Les formats de connaissance** : [OKF](../okf/index.md) impose un champ `type` et standardise la provenance (`generated`, `verified`).
- **Les outils de qualité** : les linters Markdown ignorent l'en-tête, mais des scripts peuvent vérifier les champs obligatoires et le vocabulaire des tags.

## Choisir les champs d'un projet

- Définir les champs à **un seul endroit** (page de conventions, `CONTRIBUTING.md`) : champs obligatoires, format de la `description`, vocabulaire des tags.
- Préférer des champs **exploités** (navigation, recherche, listes de tags) à des champs purement déclaratifs, qui ne sont pas tenus à jour.
- Réutiliser les noms de champs d'un format existant (OKF, générateur de site) plutôt que d'en inventer.

Ce site applique ces principes : voir [Conventions](../../../conventions/index.md) et [Types de page](../../../types/index.md).

## Ressources

- [jekyllrb.com - Front Matter](https://jekyllrb.com/docs/front-matter/)
- [squidfunk.github.io - Material for MkDocs - Front matter](https://squidfunk.github.io/mkdocs-material/reference/#usage)
- [docusaurus.io - Docs - Markdown front matter](https://docusaurus.io/docs/api/plugins/@docusaurus/plugin-content-docs#markdown-front-matter)
