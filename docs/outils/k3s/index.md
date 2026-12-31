---
type: Outil
description: "Distribution Kubernetes légère pour le développement et les petites machines : installation, configuration, accès au cluster et points d'attention."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - DevOps
    - Kubernetes
search:
    boost: 2
---

# K3S

[K3S](https://k3s.io/) est une distribution [Kubernetes](../kubernetes/index.md) légère, livrée sous la forme d'un binaire unique.

## Cas d'utilisation

* Création d'un cluster de **développement** ou de **test** dans une VM ou une instance [WSL](../wsl/index.md)
* Déploiement de Kubernetes sur de **petites infrastructures** et de **petites machines** (Raspberry Pi, edge)
* Ajout de nœuds **workers** à un nœud serveur avec un simple jeton

## Points clés

!!!warning "Éviter le poste de travail"

    K3S crée de nombreuses interfaces réseau virtuelles (`ip link`) et règles de pare-feu sur la machine hôte. Préférer une VM ou une instance [WSL](../wsl/index.md) dédiée.

* K3S s'exécute en tant que service systemd : `k3s` sur le nœud **serveur** (plan de contrôle) et `k3s-agent` sur les nœuds **workers**.
* Le binaire embarque containerd, Flannel (réseau) et une base SQLite (etcd en option pour la haute disponibilité).
* Des composants sont déployés par défaut (voir [docs.k3s.io - Packaged Components](https://docs.k3s.io/installation/packaged-components)) :
    * CoreDNS et metrics-server
    * **Traefik** comme contrôleur Ingress
    * **ServiceLB** pour les services de type `LoadBalancer` (ports exposés sur les nœuds)
    * **local-path** comme `StorageClass` par défaut (volumes dans `/var/lib/rancher/k3s/storage`)
* Ces composants peuvent être désactivés (`--disable=traefik`, `--disable=servicelb`...) pour les remplacer.

## Installation

### Script officiel

Le [script officiel](https://docs.k3s.io/quick-start) installe K3S et son service :

```bash
# Sur le nœud serveur
curl -sfL https://get.k3s.io | sh -
# Sur un nœud worker (K3S_TOKEN dans /var/lib/rancher/k3s/server/node-token sur le serveur)
curl -sfL https://get.k3s.io | K3S_URL=https://myserver:6443 K3S_TOKEN=mynodetoken sh -
```

### Principaux fichiers

| Fichier                                       | Description                                          |
| --------------------------------------------- | ---------------------------------------------------- |
| `/usr/local/bin/k3s`                          | Exécutable k3s                                       |
| `/usr/local/bin/kubectl`, `crictl`, `ctr`     | Liens vers `k3s` (si ces commandes sont absentes)    |
| `/etc/systemd/system/k3s.service`             | Service (`k3s-agent.service` sur un worker)          |
| `/etc/systemd/system/k3s.service.env`         | Variables d'environnement du service                 |
| `/etc/rancher/k3s/k3s.yaml`                   | Accès au cluster (`KUBECONFIG`)                      |
| `/var/lib/rancher/k3s`                        | Données du cluster                                   |
| `/usr/local/bin/k3s-killall.sh`               | Arrêt de K3S et de tous les conteneurs               |
| `/usr/local/bin/k3s-uninstall.sh`             | Désinstallation (`k3s-agent-uninstall.sh` : worker)  |

## Configuration

### Options de la commande d'installation

* La version est fixée avec `INSTALL_K3S_VERSION` ou `INSTALL_K3S_CHANNEL` (`stable` par défaut, `latest`, `testing`).
* Des options peuvent être passées au service :

    ```bash
    # Sans Traefik
    curl -sfL https://get.k3s.io | sh -s - --disable=traefik
    # Avec Docker (cri-dockerd) au lieu de containerd (expérimental)
    curl -sfL https://get.k3s.io | sh -s - --docker
    ```

### Fichier de configuration

Les options du service peuvent être placées dans `/etc/rancher/k3s/config.yaml` plutôt que dans la commande d'installation (voir [docs.k3s.io - Configuration Options](https://docs.k3s.io/installation/configuration)) :

```yaml
write-kubeconfig-mode: "0644"
disable:
    - traefik
tls-san:
    - "k3s.example.org"
```

### Miroir pour DockerHub

Comme pour [Docker](../docker/configuration/index.md#utilisation-dun-miroir-pour-lacces-a-dockerhub), un miroir permet d'éviter la limite de téléchargement de DockerHub. Il est déclaré dans `/etc/rancher/k3s/registries.yaml` (voir [docs.k3s.io - Private Registry Configuration](https://docs.k3s.io/installation/private-registry)) :

```yaml
mirrors:
    docker.io:
        endpoint:
            - "https://mirror.gcr.io"
```

* Le fichier doit être présent **sur chaque nœud** (serveur et workers) et K3S doit être redémarré (`sudo systemctl restart k3s` ou `k3s-agent`).
* DockerHub reste utilisé en dernier recours si le miroir échoue (`--disable-default-registry-endpoint` pour l'interdire).
* Pour un miroir authentifié ou une autorité de certification interne, ajouter une section `configs` (`auth`, `tls`) pour l'hôte du miroir.
* K3S intègre aussi [Spegel](https://docs.k3s.io/installation/registry-mirror), un miroir pair à pair entre les nœuds du cluster (désactivé par défaut, `--embedded-registry`).

## Utilisation

### Accès au cluster

Voir [docs.k3s.io - Cluster Access](https://docs.k3s.io/cluster-access) pour configurer [kubectl](../kubectl/index.md) et [Helm](../helm/index.md) :

```bash
# Sur le serveur
sudo k3s kubectl get nodes
# Avec kubectl ou helm
export KUBECONFIG=/etc/rancher/k3s/k3s.yaml
kubectl get pods --all-namespaces
```

Depuis un autre poste, copier `/etc/rancher/k3s/k3s.yaml` dans `~/.kube/config` et remplacer `127.0.0.1` par l'adresse du serveur dans le champ `server`.

### Service

```bash
# État et logs du serveur (k3s-agent sur un worker)
sudo systemctl status k3s
sudo journalctl -u k3s -f
# Arrêter K3S et tous les conteneurs
sudo k3s-killall.sh
# Désinstaller (supprime les données du cluster)
sudo k3s-uninstall.sh
```

Guide complémentaire :

* [WSL - Création d'un cluster Kubernetes local avec K3S](../wsl/k3s/index.md)

## Points d'attention

* **Droits sur `k3s.yaml`** : le fichier est lisible par `root` uniquement par défaut (`write-kubeconfig-mode` pour l'ouvrir à d'autres utilisateurs).
* **Copie de `k3s.yaml`** : les certificats sont renouvelés au démarrage de K3S, une copie sur un autre poste doit être mise à jour.
* **Ports** : les nœuds doivent joindre le serveur sur `6443/tcp` et communiquer entre eux sur `8472/udp` (Flannel VXLAN, à ne pas exposer publiquement) et `10250/tcp` (kubelet, voir [docs.k3s.io - Requirements](https://docs.k3s.io/installation/requirements)).
* **Plusieurs interfaces réseau** : en multi-nœuds, Flannel utilise l'interface de la route par défaut, qui n'est pas forcément celle du réseau entre les nœuds (ex : VM Vagrant avec une interface NAT et une interface privée).
    * Préciser l'interface avec `--flannel-iface` et l'adresse avec `--node-ip` sur chaque nœud.
    * Voir [docs.k3s.io - Basic Network Options](https://docs.k3s.io/networking/basic-network-options).
* **Nom des nœuds** : chaque nœud doit avoir un nom d'hôte unique (sinon `K3S_NODE_NAME`).

## Ressources

* [k3s.io - Lightweight Kubernetes](https://k3s.io/)
* [docs.k3s.io - Quick-Start Guide](https://docs.k3s.io/quick-start)
* [docs.k3s.io - Environment Variables](https://docs.k3s.io/reference/env-variables)
* [www.grottedubarbu.fr - K3S on WSL2](https://www.grottedubarbu.fr/k3s-on-wsl2/)
* [github.com - mborne/k3s-deploy](https://github.com/mborne/k3s-deploy) automatise le déploiement avec [Ansible](../ansible/index.md) sur des VM créées avec [Vagrant](../vagrant/index.md) ([github.com - mborne/vagrantbox](https://github.com/mborne/vagrantbox)).
