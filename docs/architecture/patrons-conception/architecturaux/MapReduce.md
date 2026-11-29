---
type: Patron de conception
description: Patron de distribution des traitements sur de gros volumes de données consistant à découper en lots, traiter chaque lot puis fusionner les résultats.
tags:
    - Patron de conception
    - Architecture
---

# MapReduce

## Problème

Nous voulons **distribuer des traitements pour traiter des volumes de données importants**.

## Principe

Le principe proposé par MapReduce est le suivant :

* **Décomposer les données en lots (map)**
* **Traiter chaque lot**
* **Fusionner les résultats (reduce)**.

![MapReduce](uml/MapReduce.png)

source : [<https://fr.wikipedia.org/wiki/MapReduce>](https://fr.wikipedia.org/wiki/MapReduce)

## Exemples

Avec MongoDB :

* [www.mongodb.com - Map-Reduce Examples](https://www.mongodb.com/docs/manual/tutorial/map-reduce-examples/#map-reduce-examples)

Avec Hadoop :

* [dzone.com - Word Count Program With MapReduce and Java](https://dzone.com/articles/word-count-hello-word-program-in-mapreduce) : Comptage des occurrences des mots.
* [www.guru99.com - Hadoop & Mapreduce Examples: Create your First Program](https://www.guru99.com/create-your-first-hadoop-program.html) : Comptage des ventes par pays.
