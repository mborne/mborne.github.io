---
type: Outil
description: "Orchestrateur de conteneurs : cas d'utilisation, distributions pour découvrir en local, clients, concepts, stockage et points d'attention."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - DevOps
    - Kubernetes
    - Conteneurs
search:
    boost: 5
---

# Kubernetes

[Kubernetes](https://kubernetes.io/) (K8S) est un orchestrateur de conteneurs : il déploie et exécute des applications conteneurisées sur un ensemble de machines (cluster) à partir d'une description de l'état attendu.

Cette fiche est complémentaire au cours [DevOps avec Kubernetes](https://mborne.github.io/cours-devops/kubernetes.html).

## Cas d'utilisation

* **Déploiement d'applications** conteneurisées sur plusieurs machines, avec redémarrage automatique et mise à jour progressive
* **Mise à l'échelle** d'un service en fonction de la charge
* Exécution de **traitements** ponctuels ou périodiques
* Description de l'infrastructure applicative **as code** (YAML, [Helm](../helm/index.md)), portable d'un hébergeur à l'autre

## Installation

Pour découvrir en local :

* [K3S](../k3s/index.md)
* [Kind](../kind/index.md)

!!!info "Voir aussi"
    [blog.stephane-robert.info - Kubernetes - Déploiement de clusters Kubernetes](https://blog.stephane-robert.info/docs/conteneurs/orchestrateurs/kubernetes/installation/).

## Utilisation

### Clients

* [kubectl](../kubectl/index.md) : client en ligne de commande officiel
* [Helm](../helm/index.md) : gestionnaire de paquets
* [Headlamp](https://github.com/kubernetes-sigs/headlamp#readme) : interface web, recommandée en remplacement de [Kubernetes Dashboard](https://github.com/kubernetes/dashboard#readme) (archivé)

### Concepts

* [Les principaux concepts](concepts/index.md) : Pods, charges de travail, services, configuration, authentification et droits
* [Les volumes et le stockage](stockage/index.md)

## Points d'attention

* **Secrets** : ils ne sont pas chiffrés par défaut, mais simplement encodés en base64 (voir [Gestion de la configuration](concepts/index.md#gestion-de-la-configuration)).
* **Données persistantes** : leur hébergement dans Kubernetes complique nettement l'exploitation, et la suppression d'un `PersistentVolumeClaim` supprime généralement les données (voir [Mise en garde](stockage/index.md#mise-en-garde)).
* **Pare-feu et réseau local** : une distribution installée directement sur un poste y crée de nombreuses interfaces réseau et règles de pare-feu. Préférer une VM dédiée (voir [K3S - Points clés](../k3s/index.md#points-cles)).

## Ressources

Documentation officielle :

* [kubernetes.io - Working with Kubernetes Objects](https://kubernetes.io/docs/concepts/overview/working-with-objects/)
* [kubernetes.io - Concepts](https://kubernetes.io/docs/concepts/)
* [kubernetes.io - API reference](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.24/#-strong-api-overview-strong-)
* [kubernetes.io - Recommended Labels](https://kubernetes.io/docs/concepts/overview/working-with-objects/common-labels/#labels)

Formations :

* [container.training](https://container.training/)
* [blog.stephane-robert.info - Formation Kubernetes](https://blog.stephane-robert.info/docs/conteneurs/orchestrateurs/kubernetes/)

Articles et vidéos :

* [medium.com - K8s: Deployments vs StatefulSets vs DaemonSets](https://medium.com/stakater/k8s-deployments-vs-statefulsets-vs-daemonsets-60582f0c62d4)
* [bryanbende.com - K3s on Raspberry Pi - Volumes and Storage](https://bryanbende.com/development/2021/05/15/k3s-raspberry-pi-volumes-storage#longhorn)
* [www.youtube.com - Understanding Kubernetes Networking. Part 2: POD Network, CNI, and Flannel CNI Plug-in](https://www.youtube.com/watch?v=U35C0EPSwoY)

Outils :

* [landscape.cncf.io - CNCF Cloud Native Interactive Landscape](https://landscape.cncf.io/) qui donne un panorama des outils "cloud native"
* [collabnix.github.io - Kubetools - A Curated List of Kubernetes Tools](https://collabnix.github.io/kubetools/)
* [learnk8s.io - Can you expose your microservices with an API gateway in Kubernetes?](https://learnk8s.io/kubernetes-ingress-api-gateway)
* [enix/x509-certificate-exporter](https://github.com/enix/x509-certificate-exporter#readme) : exporter Prometheus pour surveiller l'expiration des certificats TLS (secrets Kubernetes et fichiers sur les noeuds) avec le [dashboard Grafana 13922](https://grafana.com/grafana/dashboards/13922-certificates-expiration-x509-certificate-exporter/)
