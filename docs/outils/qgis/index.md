---
type: Outil
description: "SIG libre de bureau : installation sous Ubuntu, échelles alignées sur les pyramides de tuiles et carte d'exemple utilisant les flux de la Géoplateforme."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - Données géographiques
    - Base de données
    - OGC
search:
    boost: 2
---

# QGIS

[QGIS](https://qgis.org/) est un SIG libre avec un riche ensemble de fonctionnalités.

## Cas d'utilisation

* Visualisation et édition de **données géographiques** (fichiers, bases de données)
* Consommation de **flux OGC** (WMTS, WMS, WFS), par exemple ceux de la Géoplateforme

## Installation

* [qgis.org - Download QGIS for your platform](https://qgis.org/download/)
* [qgis/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/qgis/install.sh) procède à l'installation pour Ubuntu en s'appuyant sur [QGIS - Installation Guide](https://qgis.org/resources/installation-guide/) :

```bash
curl -sS https://mborne.github.io/outils/qgis/install.sh | bash
```

## Utilisation

* [qgis/qgis-scale-tiles.xml](qgis-scale-tiles.xml) permet d'éviter des problèmes de ré-échantillonage en alignant les niveaux de zoom avec ceux des pyramides webmercator (WMTS, TMS,...).
* [qgis/helloworld-gpf.qgz](./helloworld-gpf.qgz) est une carte d'exemple affichant des flux WMTS et WFS de la Géoplateforme :

![Screenshot de la carte helloworld-gpf](./img/screenshot-helloworld-gpf.png)

## Ressources

* [qgis.org - QGIS](https://qgis.org/)
