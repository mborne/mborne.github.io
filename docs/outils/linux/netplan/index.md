---
type: Outil
description: Outil de configuration réseau en YAML (Ubuntu, images cloud Debian), illustré par un exemple d'adresse IP statique avec serveurs DNS et route par défaut.
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - DevOps
    - Réseau
    - Linux
search:
    boost: 1
---

# Netplan

[Netplan](https://netplan.io/) est un outil de configuration réseau pour Linux. Il génère la configuration de `systemd-networkd` ou de NetworkManager à partir de fichiers YAML.

## Cas d'utilisation

* Configuration d'une **adresse IP statique**, des serveurs DNS et des routes d'une machine

## Installation

* **Ubuntu** : installé par défaut.
* **Debian** : présent dans les images cloud (depuis Debian 12). Ailleurs, le paquet `netplan.io` est disponible, mais la configuration passe souvent par `ifupdown` (`/etc/network/interfaces`) ou NetworkManager.

## Configuration

Les fichiers YAML sont placés dans `/etc/netplan/`. Par exemple, pour une adresse IP statique avec une route par défaut sur une passerelle :

```yaml
network:
  version: 2
  ethernets:
    enp0s2:
      dhcp4: false
      dhcp6: false
      nameservers:
        addresses: [1.1.1.1,8.8.8.8]
      addresses:
        - 192.168.70.11/24
      routes:
        - to: default
          via: 192.168.70.1
```

## Utilisation

```bash
# tester la configuration (retour arrière automatique sans confirmation)
sudo netplan try

# appliquer la configuration
sudo netplan apply
```

## Points d'attention

* **Accès à distance** : préférer `netplan try` à `netplan apply` pour ne pas perdre la connexion SSH en cas d'erreur.
* **Debian avec `ifupdown`** : retirer de `/etc/network/interfaces` les interfaces confiées à Netplan pour éviter les conflits.
* **Passerelle** : elle doit appartenir au même sous-réseau que l'adresse de la machine.

## Ressources

* [netplan.io - Documentation](https://netplan.io/)
* [www.debian.org - Debian Reference - Network setup](https://www.debian.org/doc/manuals/debian-reference/ch05.en.html)
