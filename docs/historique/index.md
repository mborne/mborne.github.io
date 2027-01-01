---
type: Journal
description: Historique des principales évolutions du site, de l'inventaire initial des dépôts en 2024 aux métadonnées des pages inspirées d'OKF.
---

# Historique

## Structure commune des fiches outils

> Janvier 2027

* Même structure pour les fiches d'[outils](../outils/index.md) et de langages, décrite dans les [conventions](../conventions/index.md) ([issue #107](https://github.com/mborne/mborne.github.io/issues/107))
* Pages complémentaires et exemples rangés dans des sous-dossiers, avec des redirections depuis les anciennes URL
* Ajout des fiches [Google Cloud CLI](../outils/gcloud/index.md), [Visual Studio Code](../outils/vscode/index.md) et [virtualenv](../outils/virtualenv/index.md)

## Clients en ligne de commande des forges

> Décembre 2026

* Ajout de la fiche [GitLab CLI](../outils/glab/index.md) en complément de [GitHub CLI](../outils/gh/index.md) et [Gitea CLI](../outils/tea/index.md) ([issue #102](https://github.com/mborne/mborne.github.io/issues/102))

## Métadonnées des pages inspirées d'OKF

> Novembre 2026

* Expérimentation de l'[Open Knowledge Format (OKF)](../documentation/markdown/okf/index.md) : chaque page porte un en-tête YAML avec un `type` et une `description` ([issue #38](https://github.com/mborne/mborne.github.io/issues/38))
* Typologie des pages ([Types de page](../types/index.md)) et vocabulaire de tags contrôlé (type, domaine, sujets) avec un index des [Tags](../tags/index.md) cliquables affichés en haut des pages
* [Conventions](../conventions/index.md) de rédaction publiées (organisation des fichiers, structure des pages, métadonnées, liens), `AGENTS.md` y renvoie
* Badge « Rédaction assistée par IA » généré à partir du champ OKF `generated` (modèle utilisé) à la place d'une mention dans le texte
* Page [Markdown et IA](../documentation/markdown/ia/index.md) (AGENTS.md, skills, llms.txt, spécifications, conversion de documents) et déplacement d'OKF sous Documentation > Markdown

## Migration vers Zensical

> Novembre 2026

* Génération du site avec [Zensical](https://zensical.org/) à la place de Material for MkDocs et publication via GitHub Pages (GitHub Actions) ([issue #23](https://github.com/mborne/mborne.github.io/issues/23))
* Confidentialité : toutes les ressources externes (polices, scripts,...) sont désormais copiées dans le site, à l'exception des statistiques ([Cookies et statistiques](../cookies/index.md))
* Limite connue : la pondération des pages dans la recherche (`search.boost`) n'est pas encore supportée par Zensical

## Virtualisation du poste de travail et sandboxing d'agent IA

> Novembre 2026

* [Virtualisation](../devops/virtualisation/index.md) : focus poste de travail, distinction hyperviseurs / gestionnaires de VM ([issue #74](https://github.com/mborne/mborne.github.io/issues/74))
* Ajout de la fiche [Multipass](../outils/multipass/index.md) avec ses limites (pas de GPU, KVM imbriqué)
* [WSL](../outils/wsl/index.md) : principales commandes, limites d'isolation et cas d'utilisation (Docker, K3S)
* Sandboxing d'agent IA : création d'une VM / instance de DEV pour VSCode avec [Multipass](../outils/multipass/devbox-vscode/index.md), [Lima](../outils/lima/devbox-vscode/index.md) ([issue #87](https://github.com/mborne/mborne.github.io/issues/87)) et [WSL](../outils/wsl/devbox-vscode/index.md)
* [Lima - Utilisation sous Windows avec WSL2](../outils/lima/wsl2-qemu-kvm/index.md) (QEMU/KVM avec virtualisation imbriquée) ([issue #85](https://github.com/mborne/mborne.github.io/issues/85))
* Fiche [QEMU](../outils/qemu/index.md) complète et distincte de [KVM](../outils/kvm/index.md) (émulation / accélération, `qemu-system-x86_64`, gestion des disques), création de VM déplacée dans [libvirt](../outils/libvirt/index.md) ([issue #90](https://github.com/mborne/mborne.github.io/issues/90))
* Initialisation d'une fiche sur [microsandbox](../outils/microsandbox/index.md) (utilisé par [etalab-ia/codebox](https://github.com/etalab-ia/codebox)) ([PR #94](https://github.com/mborne/mborne.github.io/pull/94))

## Outils

> Novembre 2026

* Ajout des fiches [syft](../outils/syft/index.md), [grype](../outils/grype/index.md) et [cosign](../outils/cosign/index.md) en complément de [trivy](../outils/trivy/index.md)
* Ajout de la fiche [GitHub CLI](../outils/gh/index.md)
* Normalisation des fiches outils en `index.md` et des fins de ligne en LF

## Programmation

> Novembre 2026

* [Programmation](../programmation/index.md) : nouvelle rubrique (concepts de base, POO, programmation générique, gestion des erreurs, bonnes pratiques,...) en cours de relecture ([issue #64](https://github.com/mborne/mborne.github.io/issues/64))

## Architecture et patrons de conception

> Octobre - Novembre 2026

* Migration des annexes de [cours-patron-conception](https://github.com/mborne/cours-patron-conception) (patrons de conception, [refactoring](../architecture/refactoring/index.md), [gestion des dépendances](../architecture/dependances/index.md)) avec relecture des fiches ([PR #54](https://github.com/mborne/mborne.github.io/pull/54), [PR #55](https://github.com/mborne/mborne.github.io/pull/55))
* Ajout des fiches [Template Method](../architecture/patrons-conception/comportement/TemplateMethod.md), [Injection de dépendances](../architecture/patrons-conception/architecturaux/InjectionDependances.md), [Architecture pilotée par les événements](../architecture/patrons-conception/architecturaux/EDA.md) et [Architecture microservices](../architecture/patrons-conception/architecturaux/Microservices.md)

## IA

> Octobre 2026

* Retours d'expérimentations LLM ([PR #53](https://github.com/mborne/mborne.github.io/pull/53))

## Navigation et restructuration des thématiques

> Septembre - Octobre 2026

* Référencement des pages dans la navigation (hors fiches outils) et affichage d'un fil d'Ariane
* DevOps : fiches à plat (origines, principes, IaC, livrables, virtualisation, conteneurs, réseaux, cloud) avec des titres autonomes
* Réseaux : découpage en protocoles, virtualisation des réseaux et flux entrants / sortants
* Cloud : synthèse des points clés du cours et ajout d'une fiche sur les conteneurs
* DevSecOps : rubrique dédiée (sensibilisation, *abuser story*, automatisation)
* Architecture : découpage en thèmes (API, patrons de conception)
* IA : rubriques Optimisation et LLM (principe de fonctionnement, concepts avancés, techniques de rendu, modèles locaux, développement, MCP)
* Redirection des anciennes URL
* Liens vers les mentions légales et la page [Cookies et statistiques](../cookies/index.md) en pied de page avec documentation des cookies Matomo
* Documentation : découpage en catégories (Markdown, Docs as code, Schémas, Générateurs de site, Diaporamas, Enregistrement du terminal) et ajout d'une fiche [Docs as code](../documentation/docs-as-code/index.md) ([issue #49](https://github.com/mborne/mborne.github.io/issues/49))

## Réorganisation

> Mars 2026

* Réorganisation pour avoir un point d'entrée par thématique ([issue #19](https://github.com/mborne/mborne.github.io/issues/19))
* Ajout d'une section documentation ([issue #13](https://github.com/mborne/mborne.github.io/issues/13))

## Amélioration de la présentation

> Novembre 2025

* Mise en évidence des liens vers des ressources externes ([icône ↗️](https://github.com/mborne/mborne.github.io/blob/main/docs/assets/css/style.css))
* Uniformisation des scripts d'installation (stanalone + lien vers la source dans le README)
* Reprise de la page d'accueil et appeler à manifestation d'intérêt pour savoir s'il est utile de poursuivre l'effort
* Mise à jour de la fiche KVM (Motivation : montée en puissance de proxmox à prévoir suite aux changements de tarif de VMWare)
* Suppression de la fiche sur [Dagster](https://dagster.io/)

## Intégration des fiches sur les outils et annexes DevOps

> Avril 2025

* Bascule sur un rendu MkDocs avec [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).
* Ajout de mentions légales.
* Déplacement de l'inventaire des dépôts.
* Adaptation GitHub actions
* Intégration du dépôt "mborne/toolbox" dans "Outils"

> Novembre 2025

* Intégration des annexes du [cours-devops](https://mborne.github.io/cours-devops)

## Version initiale

> Juin 2024

La version initiale de [mborne.github.io](https://mborne.github.io) correspondait à un travail d'inventaire des dépôts et des tests d'indexation avec [Google Search Console](https://search.google.com/search-console/about).
