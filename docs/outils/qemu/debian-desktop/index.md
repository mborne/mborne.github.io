---
type: Guide pratique
description: Procédure pour installer une VM Debian Desktop avec QEMU/KVM à partir de l'ISO netinst et d'un disque qcow2.
tags:
    - Guide pratique
    - DevOps
    - Virtualisation
---

# QEMU - Création d'une VM Debian Desktop

## Téléchargement de l'ISO

```bash
mkdir -p ~/debian-desktop
cd ~/debian-desktop

# nom de l'ISO netinst de la version stable courante
URL=https://cdimage.debian.org/debian-cd/current/amd64/iso-cd
wget -O SHA256SUMS ${URL}/SHA256SUMS
ISO=$(grep -oE 'debian-[0-9.]+-amd64-netinst.iso' SHA256SUMS)
wget --no-clobber ${URL}/${ISO}

# vérification de l'intégrité de l'ISO
sha256sum --check --ignore-missing SHA256SUMS
```

## Création d'un disque virtuel

```bash
cd ~/debian-desktop
qemu-img create -f qcow2 disk.qcow2 20G
```

## Démarrage pour installation

```bash
sudo qemu-system-x86_64 \
  -enable-kvm \
  -cpu host \
  -m 4096 \
  -cdrom ${ISO} \
  -hda disk.qcow2 \
  -boot d
```

## Démarrages suivants

```bash
sudo qemu-system-x86_64 \
  -enable-kvm \
  -cpu host \
  -m 4096 \
  -hda disk.qcow2
```
