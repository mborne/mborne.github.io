---
type: Panorama
description: "Ressources sur les données géographiques : standards OGC, utilitaires (ogr2ogr, mapshaper), GeoServer, Géoplateforme, OpenStreetMap et forums."
tags:
    - Panorama
    - Données géographiques
    - OGC
---

# Données géographiques

!!!info "En construction"

    Cette partie a vocation à accueillir dans l'immédiat les annexes des parties [Les spécificités liées aux données géographiques](https://mborne.github.io/cours-archi-si-geo/#les-sp%C3%A9cificit%C3%A9s-li%C3%A9es-aux-donn%C3%A9es-g%C3%A9ographiques) et [Les infrastructures de données géographiques](https://mborne.github.io/cours-archi-si-geo/#les-infrastructures-de-donn%C3%A9es-g%C3%A9ographiques) du cours [Introduction à l'architecture des SI](https://mborne.github.io/cours-archi-si-geo/#2).
    Des ajouts et une restructaration sont envisagés (voir [issue 18](https://github.com/mborne/mborne.github.io/issues/18)).

## Les standards

* [www.ogc.org - Standards](https://www.ogc.org/standards/) pour une vue d'ensemble des standards de OGC (WMTS / OGC API – Tiles, WFS / OGC API Feature,...)

## Les utilitaires

* [ogr2ogr](../outils/ogr2ogr/index.md) - Conversion, transformation et chargement de données vectorielles.
* [mapshaper](../outils/mapshaper/index.md) - Simplification, nettoyage topologique et conversion de données géographiques.
* [osm2pgsql](https://osm2pgsql.org/doc/) - Chargement des données OpenStreetMap dans PostgreSQL/PostGIS.

## Les services

* [geoserver](../outils/geoserver/index.md) - Publication de services cartographiques OGC (WMS, WMTS, WFS).

!!!info "En construction"

    Voir [issue 9](https://github.com/mborne/mborne.github.io/issues/9) - mapserver, geonetwork...

## La Géoplateforme

* [cartes.gouv.fr](https://cartes.gouv.fr/)
* [geoplateforme.github.io - Documentation Géoplateforme](https://geoplateforme.github.io/)
* [cartes.gouv.fr - actualité](https://cartes.gouv.fr/actualites)
* [geoservices.ign.fr - actualités](https://geoservices.ign.fr/actualites)
* [www.developpez.net - Forum SIG : Système d'information Géographique](https://www.developpez.net/forums/f1254/applications/sig-systeme-d-information-geographique/)

## OpenStreetMap

* [www.openstreetmap.org](https://www.openstreetmap.org/) : carte mondiale.
* [www.openstreetmap.fr](https://www.openstreetmap.fr/) : site de l'association française
    * [www.openstreetmap.fr - actualites](https://www.openstreetmap.fr/actualites/)
* [wiki.openstreetmap.org - Éléments](https://wiki.openstreetmap.org/wiki/FR:%C3%89l%C3%A9ments) : La modélisation des données à l'aide du modèle Noeud (*node*), Chemin (*way*), Relation (*relation*) et attributs (*tags*).

## Forums

* [georezo.net](https://georezo.net/forum/)
* [geotribu.fr](https://geotribu.fr/)
* [forum.geocommuns.fr](https://forum.geocommuns.fr/)

<!--

### Validation des données spatiales

Quelques travaux autour de [IGNF/validator](https://github.com/IGNF/validator) :

* [mborne/validator-experiments](https://github.com/mborne/validator-experiments) - validation des données ROUTE500 et cadastrales avec [IGNF/validator](https://github.com/IGNF/validator) (2020, test de robustesse à industrialiser?)
* [mborne/debug-gml-pcrs](https://github.com/mborne/debug-gml-pcrs) - Dépôt de reproduction d'un bug de [GDAL - GMLAS driver](https://gdal.org/drivers/vector/gmlas.html) (2022, **bug corrigé, archivé**)

### Cartographie web

* [mborne/jquery-geometry-editor](https://github.com/mborne/jquery-geometry-editor) - Un prototype d'extension JQuery visant à **rendre l'édition d'une géométrie dans un formulaire web aussi simple que l'édition d'une date** (2016, **archivé**, industrialisé en [IGNF/ol-geometry-editor](https://github.com/IGNF/ol-geometry-editor))
* [mborne/geoportail-leaflet](https://github.com/mborne/geoportail-leaflet) - Un exemple illustrant l'**utilisation des services WMTS de l'IGN** de la même manière qu'un TMS d'OSM **avec Leaflet** (2014, **archivé**)

### Simulation des règlements d'urbanisme

Relatif au travail autour de [Simplu3D](https://simplu3d.github.io/) en satellite du [GéoPortail de l'Urbanisme](https://www.geoportail-urbanisme.gouv.fr/) :

* [mborne/plu-formel](https://github.com/mborne/plu-formel) (2019, **fork archivé**, voir [CNIG - Structuration du réglement urbanisme (niveau 2)](https://cnig.gouv.fr/structuration-des-reglements-d-urbanisme-a25890.html))
* [mborne/simplu3D-experiments](https://github.com/mborne/simplu3D-experiments) (2018, **fork archivé**)

-->