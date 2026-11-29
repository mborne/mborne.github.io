---
type: Document
description: Risque d'exposer un service sur internet, vite référencé par des moteurs comme Shodan, et intérêt des LoadBalancer et réseaux privés.
tags:
    - Document
    - Sécurité
    - Durcissement
    - Réseau
---

# Les services exposés sur internet

!!!info "Objectif"

    Prendre conscience du risque et comprendre l'intérêt d'**utiliser systématiquement un LoadBalancer pour exposer des services sur internet** et d'**utiliser des pare-feux / réseaux privés** (machine sans IP sur internet) pour éviter une exposition non souhaitée.

Voir <https://www.shodan.io/> et comprendre qu'**un service exposé sur internet finira rapidement par être référencé par un moteur de recherche**. Devinez la suite en l'absence d'authentification ou avec un mot de passe faible...
