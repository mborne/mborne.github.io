---
type: Rubrique
description: Points clés sur les LLM (texte en entrée et en sortie, absence d'état et d'accès aux données) et accès aux pages détaillées de la rubrique.
tags:
    - Rubrique
    - IA
    - LLM
search:
    boost: 3
---

# Les LLM

## Points clés

- Un LLM produit un **texte en sortie à partir d'un texte en entrée** :

```mermaid
graph LR
  IN["<b>Input text</b><br />(question)"]
  LLM["LLM<br />(Transformer)"]
  OUT["<b>Output text</b><br />(response)"]

  IN --> LLM
  LLM --> OUT
```

- Un LLM est sans état (pour les conversations, le texte en entrée est l'historique de la discussion + le nouveau message de l'utilisateur).
- Un LLM n'a pas d'accès aux données (plusieurs techniques permettent de récupérer les données utiles en amont de la production de la réponse : [RAG](concepts/index.md#le-rag-retrieved-augmented-generation), [tool calling](concepts/index.md#le-tool-calling),...)

## Pour aller plus loin

- [Principe de fonctionnement](principe/index.md) : réseau de neurones de type Transformeur, *tokens*, taille des modèles...
- [Concepts avancés](concepts/index.md) : prompt système, RAG, *tool calling*...
- [Techniques de rendu](rendu/index.md) : formatage markdown, cartographie, SIG...
- [Modèles locaux](modeles-locaux/index.md) : faire tourner des modèles en local (Ollama, Hugging Face)
- [Développement](developpement/index.md) : développer des applications (JavaScript, Python)
- [Markdown et IA](../../documentation/markdown/ia/index.md) : AGENTS.md, skills, llms.txt, spécifications et conversion de documents en Markdown
- [OKF (Open Knowledge Format)](../../documentation/markdown/okf/index.md) : format ouvert de représentation de la connaissance pour les humains et les agents
- [MCP (Model Context Protocol)](mcp/index.md) : standardisation de la mise à disposition d'outils
- [Retours d'expérimentations](experimentations/index.md) : géocodage, données de référence, services cartographiques, historique de l'intégration d'API et génération de cartes web
