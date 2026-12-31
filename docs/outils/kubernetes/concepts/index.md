---
type: Concept
description: "Principaux concepts de Kubernetes en complément du cours DevOps : Pods, charges de travail, services, configuration, authentification et RBAC."
tags:
    - Concept
    - DevOps
    - Kubernetes
    - Conteneurs
---

# Kubernetes - Les principaux concepts

Ces notes sont complémentaires aux slides du cours [DevOps avec Kubernetes](https://mborne.github.io/cours-devops/kubernetes.html).

## Pods

Le concept de [Pods](https://kubernetes.io/docs/concepts/workloads/pods/) est introduit dans les slides du cours [DevOps avec Kubernetes](https://mborne.github.io/cours-devops/kubernetes.html) et à l'aide d'exemples ([mborne/k8s-exemples - Pod](https://github.com/mborne/k8s-exemples#pod)).

Il est intéressant dans un second temps de s'intéresser aux concepts suivants :

* Les [init containers](https://kubernetes.io/docs/concepts/workloads/pods/init-containers/) pouvant être exploités pour :

    * Préparer des données en disposant d'outils supplémentaires (ex : télécharger un fichier avec curl)
    * Retarder le démarrage d'un conteneur (ex : attente du démarrage d'un service, de la fin de l'exécution d'un traitement,...)
    * Traiter des aspects de sécurité (ex : consommation de secret, isolation du conteneur principal,...)

* Les [liveness, readiness et startup probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) utilisées pour surveiller le bon fonctionnement des conteneurs.

## Charges de travail

Les concepts suivants relatifs à la gestion des [Pods](https://kubernetes.io/docs/concepts/workloads/pods/) sont présentés dans les slides :

* [Deployment](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) pour un **service sans état**.
* [StatefulSet](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/) pour un **service avec état**.
* [DaemonSet](https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/) pour exécuter **un Pod par noeud**.
* [Job](https://kubernetes.io/docs/concepts/workloads/controllers/job/) pour une **tâche ponctuelle**.
* [CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/) pour une **tâche périodique**.

Remarque :

* Les concepts de [ReplicaSet](https://kubernetes.io/fr/docs/concepts/workloads/controllers/replicaset/) et de [Rolling Update](https://kubernetes.io/docs/tutorials/kubernetes-basics/update/update-intro/) sont passés sous silence.

## Exposition de services

Les concepts suivants sont présentés dans les slides :

* [Service](https://kubernetes.io/fr/docs/concepts/services-networking/service/)
* [Ingress](https://kubernetes.io/fr/docs/concepts/services-networking/ingress/)

## Gestion de la configuration

Pour la [gestion de la configuration](https://kubernetes.io/docs/concepts/configuration/), nous trouvons principalement les concepts suivants permettant d'injecter des **variables d'environnement** et des **fichiers de configuration** dans les conteneurs :

* Les [***ConfigMap***](https://kubernetes.io/docs/concepts/configuration/configmap/)
* Les [***Secret***](https://kubernetes.io/docs/concepts/configuration/secret/)

Remarques :

* La présence d'un type distinct entre ConfigMap et Secret permet principalement de limiter les accès à ces derniers (RBAC).
* Les **secrets ne sont pas chiffrés** (simple encodage en base64)

## Volumes et stockage

c.f. [Kubernetes - Les volumes et le stockage](../stockage/index.md) qui présente les concepts correspondants (***PersistentVolume***, ***PersistentVolumeClaim***, ***StorageClass***,...)

## Authentification

c.f. [kubernetes.io - Authenticating](https://kubernetes.io/docs/reference/access-authn-authz/authentication/) qui présente le modèle utilisateur (`username: string`, `groups: string[]`,...) et le concept de ***ServiceAccount***.

## Gestion des droits

c.f. [kubernetes.io - Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/) qui présente les concepts :

* ***Role*** et ***ClusterRole*** permettant de définir les **actions autorisées** ("get", "watch", "list",...) sur les différentes ressources ("pods", "services",...)
* ***RoleBinding*** et ***ClusterRoleBinding*** permettant d'associer les *Role* et *ClusterRole* aux utilisateurs.

## Ressources

* [kubernetes.io - Concepts](https://kubernetes.io/docs/concepts/)
* [kubernetes.io - Working with Kubernetes Objects](https://kubernetes.io/docs/concepts/overview/working-with-objects/)
