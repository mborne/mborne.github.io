---
type: Outil
description: "Antivirus open source : installation, mise à jour des définitions avec freshclam, scan d'un dossier et ressources dont le fichier de test Eicar."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - Sécurité
    - Antivirus
search:
    boost: 2
---

# ClamAV

[ClamAV®](https://www.clamav.net/) est un antivirus opensource.

## Cas d'utilisation

* Recherche de virus dans un dossier (ex : `$HOME`, fichiers déposés par des utilisateurs).
* Mise à jour automatique des définitions de virus avec `freshclam`.

## Installation

* [clamav/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/clamav/install.sh) assure l'installation du package :

```bash
curl -sS https://mborne.github.io/outils/clamav/install.sh | bash
```

## Utilisation

```bash
# ensure that definitions are updated
sudo service clamav-freshclam status
# see config
cat /etc/clamav/freshclam.conf

# scan HOME directory
clamscan -r $HOME
```

## Ressources

* [www.clamav.net - ClamAV](https://www.clamav.net/)
* [docs.clamav.net - ClamAV Documentation](https://docs.clamav.net/)
* [doc.ubuntu-fr.org - ClamAV](https://doc.ubuntu-fr.org/clamav)
* [Fichier de test Eicar](https://fr.wikipedia.org/wiki/Fichier_de_test_Eicar)
* URL pour la base de définition :
    * <https://database.clamav.net/main.cvd>
    * <https://database.clamav.net/daily.cvd>
