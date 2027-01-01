---
type: Langage de programmation
description: "Langage compilé de même niveau que C++ garantissant la sûreté mémoire et l'absence de race conditions : installation, rustc, cargo et exemples."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Langage de programmation
    - Programmation
    - Rust
    - Gestion des dépendances
search:
    boost: 5
---

# Rust

[Rust](https://www.rust-lang.org/fr) est un langage de même niveau que C++ qui produit un binaire natif qui s’exécute directement sur l’OS, sans interpréteur ni machine virtuelle.

## Points clés

[Rust](https://www.rust-lang.org/fr) impose des **règles à la compilation** pour garantir :

* Une **gestion stricte de la mémoire**, grâce à un modèle de propriété des variables qui encadre la possession,
  l'emprunt et la durée de vie des données (ce qui revient à rendre obligatoire l'utilisation de pointeurs intelligents en C++).
* Une prévention des *[race conditions](https://fr.wikipedia.org/wiki/Situation_de_comp%C3%A9tition)* : le **compilateur empêche que deux threads accèdent simultanément à une même variable mutable**, ce qui permet d’éviter les verrous explicites tout en offrant plus de souplesse que l’usage exclusif de variables immuables.

## Installation

Voir [www.rust-lang.org - Install](https://www.rust-lang.org/tools/install) :

```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

## Gestion des dépendances

* [rustc](https://doc.rust-lang.org/rustc/) est le compilateur Rust.
* [cargo](https://doc.rust-lang.org/cargo/) assure la gestion des dépendances et la construction des applications.
* [crates.io](https://crates.io/) est le principal dépôt de dépendances publiques.

## Exemples

* [basic-examples - Des exemples rédigés pour découvrir le langage](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/rust/examples/basic-examples/README.md).
* [wkt-generator - Un exemple rédigé pour prise en main de Cargo](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/rust/examples/wkt-generator/README.md).

## Ressources

* [doc.rust-lang.org - The Rust Programming Language](https://doc.rust-lang.org/book/) permet une découverte progressive du langage et de ses concepts.
* [doc.rust-lang.org - Cargo Guide](https://doc.rust-lang.org/cargo/guide/index.html)
