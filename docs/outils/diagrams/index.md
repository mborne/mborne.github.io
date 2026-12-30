---
type: Outil
description: "Bibliothèque Python de génération de schémas d'architecture as code s'appuyant sur Graphviz : installation, exemple et conversion d'un dossier avec make."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - Documentation
    - Schémas
    - Docs as code
search:
    boost: 2
---

# Diagrams

[Diagrams (diagrams.mingrammer.com)](https://diagrams.mingrammer.com/docs/getting-started/examples) s'appuie sur [Graphviz](https://graphviz.org/) pour générer des schémas d'architecture.

## Cas d'utilisation

* Rédaction de **schémas d'architecture as code** (Python) versionnés avec la documentation.
* Génération des images d'un dossier de schémas avec `make`.

## Installation

```bash
sudo apt install graphviz
pip install --user diagrams
```

## Utilisation

### Conversion d'un fichier

Il suffit d'appeler `python helloworld.py` pour générer le schéma :

```py
# helloworld.py
from diagrams import Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB

graph_attr = {
    "margin":"-1.8, -1.8"
}

with Diagram("Simple", filename="helloworld", graph_attr=graph_attr, show=False):
    ELB("lb") >> EC2("web") >> RDS("userdb")

```

=>

![helloworld.png](helloworld.png)

### Conversion des fichiers dans un dossier

Le bon vieux [Makefile](Makefile) suivant fait l'affaire :

```makefile
SRC=$(wildcard *.py)

.PHONY: build
build: $(SRC)
 python $^
```

## Ressources

* [diagrams.mingrammer.com - Examples](https://diagrams.mingrammer.com/docs/getting-started/examples)
* [graphviz.org - Graph Attributes](https://graphviz.org/docs/graph/) (c.f. `graph_attr` dans l'exemple contrôler la marge)
