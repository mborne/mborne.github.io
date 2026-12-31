---
type: Outil
description: "Orchestrateur de traitements de données : installation avec pip, démarrage d'un serveur auto-hébergé et liens vers la documentation et les exemples."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - DevOps
---

# Prefect

[Prefect](https://docs.prefect.io/v3/get-started/index) est un orchestrateur de traitement de données.

## Cas d'utilisation

* **Orchestration** de traitements de données écrits en Python (enchaînement de tâches, reprise sur erreur)
* **Planification** de traitements périodiques
* **Suivi** des exécutions et de leurs journaux dans une interface web

## Installation

* [docs.prefect.io - Installation](https://docs.prefect.io/v3/get-started/install)

```bash
pip install -U prefect
```

## Configuration

Pour utiliser un serveur auto-hébergé plutôt qu'un serveur temporaire :

```bash
# démarrer le serveur sur http://localhost:4200
prefect server start
# dans un autre terminal, déclarer ce serveur
prefect config set PREFECT_API_URL="http://127.0.0.1:4200/api"
```

## Utilisation

* [docs.prefect.io - Quickstart](https://docs.prefect.io/v3/get-started/quickstart)
* [docs.prefect.io - Examples](https://docs.prefect.io/v3/examples/index)
* [examples/quickstart](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/prefect/examples/quickstart/README.md) : un *flow* et deux tâches pour débuter

## Ressources

* [docs.prefect.io - Prefect server overview](https://docs.prefect.io/v3/manage/server/index)
    * [docs.prefect.io - self hosted - CLI](https://docs.prefect.io/v3/manage/server/examples/cli)
    * [docs.prefect.io - self hosted - Docker](https://docs.prefect.io/v3/manage/server/examples/docker)
    * [docs.prefect.io - self hosted - Helm](https://docs.prefect.io/v3/manage/server/examples/helm) - prefect-worker / prefect-server
