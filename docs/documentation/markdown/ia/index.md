---
type: Panorama
description: "Formats et outils qui font de Markdown le format d'échange avec les LLM : consignes d'agents, skills, llms.txt, OKF, spécifications et conversion."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Panorama
    - Documentation
    - Markdown
    - LLM
---

# Markdown et IA

## Points clés

- Les LLM **lisent et produisent naturellement du Markdown** (voir [Techniques de rendu](../../../ia/llm/rendu/index.md)) : le format est sobre en *tokens* et ses titres facilitent le découpage pour le RAG (voir [Concepts avancés](../../../ia/llm/concepts/index.md)).
- Markdown sert à **fournir consignes et capacités aux agents** (voir [AGENTS.md et skills](#consignes-et-capacites-des-agents)).
- Il sert à **constituer des bases de connaissance** (voir [OKF et llms.txt](#bases-de-connaissance)).
- Il sert à **rédiger les spécifications** qui guident les agents (voir [spec-driven development](#specifications)).
- Les documents Office et PDF sont **convertis en Markdown** pour être exploités par les LLM, y compris chez Microsoft (voir [conversion](#conversion-vers-markdown)).
- Gérés comme du code ([docs as code](../../docs-as-code/index.md)), ces fichiers sont modifiés par les agents avec la même revue que pour un humain.

## Consignes et capacités des agents

- [AGENTS.md](https://agents.md/) : fichier Markdown placé à la racine d'un dépôt qui donne aux agents de code les consignes du projet (commandes, conventions, vérifications). Il est reconnu par la plupart des agents (Claude Code, Codex, GitHub Copilot, Cursor...).
- [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) : dossier contenant un fichier `SKILL.md` ([en-tête YAML](../en-tete-yaml/index.md) `name` et `description`, puis les instructions) et des ressources, chargé par l'agent lorsque la tâche le justifie.

## Bases de connaissance

- [OKF (Open Knowledge Format)](../okf/index.md) : représentation de la connaissance en fichiers Markdown avec en-tête YAML, lisible par les humains et les agents (ce site s'en inspire, voir [Conventions](../../../conventions/index.md)).
- [llms.txt](https://llmstxt.org/) : proposition d'un fichier `/llms.txt` en Markdown à la racine d'un site, qui résume son contenu et pointe vers les pages utiles aux LLM.

## Spécifications

Les approches *spec-driven development* rédigent les spécifications (besoin, conception, tâches) en Markdown, versionnées avec le code, pour guider les agents de développement :

- [OpenSpec](https://github.com/Fission-AI/OpenSpec)
- [spec-kit](https://github.com/github/spec-kit) (GitHub)

## Conversion vers Markdown

Pour exploiter des documents Word, PowerPoint, Excel ou PDF avec un LLM, les outils les convertissent en Markdown, qui conserve leur structure (titres, listes, tableaux) sans la mise en page. Microsoft le fait lui-même :

- [Azure Document Intelligence](https://learn.microsoft.com/fr-fr/azure/ai-services/document-intelligence/concept/retrieval-augmented-generation) convertit fichiers PDF, Office et HTML en Markdown : sa « sortie au format Markdown [...] est compatible avec les LLM ».
  Markdown y est présenté comme « couramment utilisé en entrée pour permettre la segmentation sémantique dans RAG ».
- Le [README de MarkItDown](https://github.com/microsoft/markitdown#why-markdown) justifie le choix de Markdown : les LLM courants le « parlent » nativement et ses conventions sont économes en *tokens*.

Outils de conversion :

- [MarkItDown](https://github.com/microsoft/markitdown) (Microsoft) : conversion de documents Office, PDF, HTML ou images en Markdown, pensée pour les LLM.
- [Docling](https://github.com/docling-project/docling) : conversion de documents (PDF, DOCX, PPTX...) avec analyse de la mise en page et des tableaux.
- [Pandoc](https://pandoc.org/) : convertisseur généraliste entre formats de documents, dont Markdown.
