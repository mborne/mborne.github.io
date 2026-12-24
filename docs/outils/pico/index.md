---
type: Outil
description: "Synthèse vocale en ligne de commande avec pico2wave et sox : installation et script pour lire un texte à haute voix en français ou en anglais."
generated:
    by: claude-code/claude-opus-5-5
tags:
    - Outil
    - IA
    - Synthèse vocale
search:
    boost: 2
---

# pico

pico2wave (SVOX Pico) est un moteur de synthèse vocale en ligne de commande, utilisé ici avec [sox](https://sourceforge.net/projects/sox/) pour faire facilement de la synthèse vocale.

## Cas d'utilisation

* Lecture à haute voix d'un texte en français ou en anglais depuis le terminal
* Alertes vocales dans des scripts (ex : échec d'une sauvegarde)

## Pré-requis

Pour [pico/say.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/pico/say.sh), aplay et audio doivent être configurés :

```bash
sudo apt-get update
sudo apt-get install -y alsa-utils pulseaudio
```

## Installation

[pico/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/pico/install.sh) assure l'installation de "pico2wave" et "sox" :

```bash
curl -sS https://mborne.github.io/outils/pico/install.sh | bash
```

## Utilisation

[pico/say.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/pico/say.sh) génère un WAV à partir d'un texte et lance sa lecture à haute voix :

```bash
# Télécharger le script
wget -O /tmp/pico-say.sh https://mborne.github.io/outils/pico/say.sh

# Parler en français
bash /tmp/pico-say.sh "La sauvegarde n'a pas fonctionné"

# Parler en anglais
TTS_LANG=en-US bash /tmp/pico-say.sh "Backup failed!"
```

## Ressources

* [www.framboise314.fr - Donnez la parole à votre Raspberry Pi](https://www.framboise314.fr/donnez-la-parole-a-votre-raspberry-pi/)
