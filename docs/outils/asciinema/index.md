---
type: Outil
description: "Utilitaire d'enregistrement de sessions de terminal : installation, enregistrement et lecture, conversion en SVG et intégration du lecteur dans une page HTML."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - Documentation
search:
    boost: 5
---

# asciinema

[asciinema](https://asciinema.org/) est un utilitaire permettant d'enregistrer les commandes et leurs résultats dans un terminal.

## Cas d'utilisation

* Enregistrement de **démonstrations** en ligne de commande (TP, documentation).
* Intégration des enregistrements dans une **page HTML** ou conversion en **SVG**.

## Installation

* [asciinema/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/asciinema/install.sh) assure l'installation du package "asciinema" :

```bash
curl -sS https://mborne.github.io/outils/asciinema/install.sh | bash
```

## Utilisation

### Enregistrement et lecture

Voir `asciinema --help` :

```bash
# Démarrer l'enregistrement
asciinema rec /tmp/demo.cast

# exécuter des commandes...

# CTRL+D pour arrêter l'enregistrement
cat /tmp/demo.cast

# Lire l'enregistrement
asciinema play /tmp/demo.cast
```

### Conversion en SVG

```bash
# installer l'exécutable svg-term
npm install -g svg-term-cli

# convertir comme suit
cat /tmp/demo.cast | svg-term --out docs/demo.svg
```

### Exemples

Voir [asciinema.org/~mborne](https://asciinema.org/~mborne) pour des enregistrements illustrant les TP Docker (ex : [mborne/docker-exemples - figlet-run](https://asciinema.org/a/563580)).

## Ressources

* [asciinema.org - Getting started](https://docs.asciinema.org/getting-started/)
* [github.com - asciinema/asciinema-player](https://github.com/asciinema/asciinema-player/tree/master#readme) pour l'intégration dans une page HTML :

```html
<div id="asciinema-player"></div>
<script>
AsciinemaPlayer.create(
    './demo.cast', 
    document.getElementById('asciinema-player'),
    {
        preload: true
    }
);
</script>
```

* [github.com - marionebl/svg-term-cli](https://github.com/marionebl/svg-term-cli) pour convertir en SVG.
