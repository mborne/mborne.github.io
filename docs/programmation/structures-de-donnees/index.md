---
type: Concept
description: "Panorama des structures de données : collections classiques, structures arborescentes, indexation spatiale, graphes et recherche multi-critères."
tags:
    - Concept
    - Programmation
    - Structures de données
---

# Les structures de données

!!! warning "En construction"

    Notes personnelles à relire et compléter pour servir de support pour les cours.

## Les collections classiques

Les structures suivantes sont fréquemment utilisées pour stocker des collections d'objets :

* **Array** (tableau de taille fixe)
* **Vector** (tableau de taille variable)
* **List** (liste chaînée/liste doublement chaînée)
* **Stack** (pile)
* **Queue** (file)
* **Set** (ensemble de valeurs)
* **Map** (dictionnaire associant des clés à des valeurs)

Attention toutefois aux points suivants :

* Le nommage des types variera en fonction des langages.
* La liste des types disponibles variera en fonction du langage et de sa [bibliothèque standard](../systeme/bibliotheque.md#les-bibliotheques-standards).

Voir aussi [Les collections](collections.md) pour l'abstraction permettant de parcourir ces structures.

## Quelques structures arborescentes

* **Tree** (arbre)
* **Binary Search Tree** (arbre binaire de recherche)
* **B-tree** (*self-balancing search tree*)

## Quelques structures pour l'indexation spatiale

Il existe de [nombreuses structures pour l'indexation spatiale](https://en.wikipedia.org/wiki/Spatial_database#Spatial_index) :

* **Grid**
* **[QuadTree](https://fr.wikipedia.org/wiki/Quadtree)**
* **[Octree](https://fr.wikipedia.org/wiki/Octree)**
* **[RTree](https://www.boost.org/doc/libs/1_61_0/libs/geometry/doc/html/geometry/spatial_indexes/introduction.html#geometry.spatial_indexes.introduction.r_tree)**

## Quelques structures pour les graphes

* [Adjacency Matrix](https://en.wikipedia.org/wiki/Adjacency_matrix) (matrice d'adjacence)
* [Adjacency List](https://en.wikipedia.org/wiki/Adjacency_list) (liste d'adjacence)
* [Edge List](https://en.wikipedia.org/wiki/Edge_list) (liste d'arcs)

## Quelques structures pour la recherche multi-critères

* [IndexedCollection de CQEngine (Java)](https://github.com/npgall/cqengine#cqengine---collection-query-engine)
* [Multi-index de Boost (C++)](https://www.boost.org/doc/libs/1_68_0/libs/multi_index/doc/index.html) qui permettent d'optimiser les recherches multi-critères

## Ressources

* [towardsdatascience.com - 8 Common Data Structures every Programmer must know](https://towardsdatascience.com/8-common-data-structures-every-programmer-must-know-171acf6a1a42)
* [www.geeksforgeeks.org - Data Structures](https://www.geeksforgeeks.org/data-structures/)
* [en.wikipedia.org - List of data structures](https://en.wikipedia.org/wiki/List_of_data_structures)
