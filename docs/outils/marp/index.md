---
type: Outil
description: "Génération de diaporamas HTML, PDF et PPTX à partir de Markdown : extension VS Code, export en ligne de commande avec Marp CLI et thèmes CSS."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - Documentation
    - Markdown
search:
    boost: 2
---

# Marp

[Marp](https://marp.app/) (Markdown Presentation Ecosystem) génère des [diaporamas](../../documentation/presentations/index.md) à partir de fichiers [Markdown](../../documentation/markdown/index.md).

## Cas d'utilisation

* Rédaction de **supports de cours et de présentations** versionnés avec Git.
* Export en **HTML**, **PDF**, **PPTX** ou images.

## Installation

* Extension [Marp for VS Code](https://marketplace.visualstudio.com/items?itemName=marp-team.marp-vscode) (aperçu et export depuis l'éditeur) :

```bash
code --install-extension marp-team.marp-vscode
```

* [Marp CLI](https://github.com/marp-team/marp-cli#readme) (export en ligne de commande), sans installation avec Node.js :

```bash
npx -y @marp-team/marp-cli --version
```

## Utilisation

### Rédiger un diaporama

L'en-tête YAML active Marp (`marp: true`) et `---` sépare les diapositives :

```markdown
---
marp: true
theme: default
paginate: true
footer: Mon cours
---

# Titre

---

## Première diapositive

- Un point
```

### Exporter avec Marp CLI

```bash
# HTML (slides.html)
npx -y @marp-team/marp-cli slides.md

# PDF et PPTX (nécessitent Chrome, Edge ou Firefox)
npx -y @marp-team/marp-cli slides.md --pdf
npx -y @marp-team/marp-cli slides.md --pptx

# Aperçu du dossier courant sur http://localhost:8080
npx -y @marp-team/marp-cli --server .
```

### Utiliser un thème personnalisé

Un thème est un fichier CSS qui déclare son nom (`/* @theme mon-theme */`), à reprendre dans l'en-tête du diaporama (`theme: mon-theme`) :

* Avec Marp CLI :

```bash
npx -y @marp-team/marp-cli --theme-set mon-theme.css -- slides.md
```

* Avec VS Code, dans `.vscode/settings.json` (chemin local ou URL) :

```json
{
  "markdown.marp.themes": ["./mon-theme.css"]
}
```

Voir [mborne/marp-themes](https://github.com/mborne/marp-themes) pour des exemples de thèmes (dépôt expérimental).

## Points d'attention

* **Navigateur introuvable** à l'export PDF / PPTX : indiquer son chemin avec la variable `CHROME_PATH`.
* **Images locales** absentes du PDF / PPTX : ajouter `--allow-local-files`, uniquement pour des fichiers Markdown de confiance.
* **Balises HTML** filtrées par défaut : ajouter `--html` avec Marp CLI ou `"markdown.marp.html": "all"` dans VS Code.

## Ressources

* [marp.app - Marp: Markdown Presentation Ecosystem](https://marp.app/)
* [github.com - marp-team/marp-cli](https://github.com/marp-team/marp-cli#readme)
* [github.com - marp-team/marp-vscode](https://github.com/marp-team/marp-vscode#readme)
* [marpit.marp.app - Directives](https://marpit.marp.app/directives)
* [marpit.marp.app - Theme CSS](https://marpit.marp.app/theme-css)
