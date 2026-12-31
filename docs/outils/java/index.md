---
type: Langage de programmation
description: "Notes sur l'écosystème Java : gestion des dépendances avec Maven, bibliothèques généralistes et spatiales (GeoTools, JTS) et applications SIG."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Langage de programmation
    - Programmation
    - Java
search:
    boost: 5
---

# Java

[Java](https://dev.java/) est un langage à typage statique, compilé en un code intermédiaire (*bytecode*) exécuté par une machine virtuelle (JVM).

## Gestion des dépendances

* [maven](https://maven.apache.org/)
* [maven central repository](https://search.maven.org/)

## Bibliothèques

### Généralistes

* [spring](https://spring.io)
    * [spring-boot](https://projects.spring.io/spring-boot/)
* [Hibernate](http://docs.jboss.org/hibernate/orm/5.2/userguide/html_single/Hibernate_User_Guide.html) pour l'accès aux bases SQL (ORM).
* [jgrapht](http://jgrapht.org/) pour manipuler des graphes.
* [CQEngine](https://github.com/npgall/cqengine#complete-example) pour l'indexation suivant plusieurs propriétés.
* [JUnit](https://junit.org/) pour les **tests unitaires**.
    * [mockito](https://site.mockito.org/) pour bouchonner les classes.

### Données spatiales

* [GeoTools](http://www.geotools.org) pour manipuler des **données spatiales**.
* [JTS](https://github.com/locationtech/jts#jts-topology-suite) pour les **calculs géométriques**.
* [bedatadriven/jackson-datatype-jts](https://github.com/bedatadriven/jackson-datatype-jts) pour la **sérialisation GeoJSON** (plus maintenu), forké en :
    * [com.graphhopper.external - jackson-datatype-jts](https://central.sonatype.com/artifact/com.graphhopper.external/jackson-datatype-jts)
    * [org.n52.jackson - jackson-datatype-jts](https://central.sonatype.com/artifact/org.n52.jackson/jackson-datatype-jts)

### Applications pour les données spatiales

* [GeoServer](http://geoserver.org/) pour la diffusion de données raster et vecteur (WFS, WMS, WMTS).
* [GeoNetwork](https://geonetwork-opensource.org/) pour les métadonnées (CSW et CSW-T).
* [OpenJUMP](https://github.com/openjump-gis/openjump) (SIG).
* [JOSM](https://josm.openstreetmap.de/) pour l'édition des données OpenStreetMap.

## Exemples

* [examples/minesweeper](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/java/examples/minesweeper/README.md) : un jeu de démineur avec Swing

## Ressources

* [Maven Central - Search](https://central.sonatype.com/search) présente les bibliothèques Java publiées sur Maven Central.
