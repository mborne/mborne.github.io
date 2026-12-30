---
type: Site
description: "La synthèse de pré-correction du TP tp-geometry-ts n'est plus publiée : le dépôt tp-geometry-check est privé car il contient la correction de chaque élève."
generated:
    by: claude-code/claude-opus-5-5
verified:
    - by: human:mborne
      at: 2026-12-08
---

# TP geometry - synthèse de pré-correction

## Une page qui n'est plus publique

Cette adresse affichait la synthèse de pré-correction du [TP - Patrons de conception avec des classes géométriques](../architecture/patrons-conception/tp-geometry-ts/index.md) : build, tests et couverture de chaque dépôt.

Le dépôt `mborne/tp-geometry-check` qui la produisait est désormais **privé**. Il contient en effet la **correction individuelle de chaque élève** (constats, points par question), qui n'a pas vocation à être publiée.

## Obtenir son retour

* La correction détaillée peut être communiquée **directement à chaque élève**, et non plus via une page publique.
* Avant le rendu, vérifiez vous-même la branche par défaut de votre fork : le code doit compiler et `npm run test` doit passer, avec un rapport de couverture (voir [la mise en garde du sujet](../architecture/patrons-conception/tp-geometry-ts/index.md#mise-en-garde)).
