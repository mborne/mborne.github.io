---
type: Outil
description: "Client en ligne de commande officiel de Gitea : installation, authentification par token, multi-instances, dépôts, issues, PR, releases, Actions et API."
generated:
    by: Claude (Opus 5.5)
tags:
    - Outil
    - DevOps
    - Gestion de code
search:
    boost: 2
---

# Gitea CLI

[Gitea CLI](https://gitea.com/gitea/tea) (`tea`) est l'outil en ligne de commande officiel de [Gitea](https://about.gitea.com/). Il permet de manipuler les **dépôts**, les **issues**, les **pull requests**, les **releases** et les **workflows Gitea Actions** d'une ou plusieurs instances depuis le terminal, ainsi que d'appeler directement l'**API Gitea**.

Il est aussi compatible avec [Forgejo](https://forgejo.org/).

C'est l'équivalent pour Gitea de [GitHub CLI (gh)](../gh/index.md).

## Installation

* `tea` n'est pas packagé dans les dépôts Ubuntu.
* Les [releases](https://gitea.com/gitea/tea/releases/latest) fournissent un binaire compressé (`.xz`) accompagné de son empreinte SHA-256.
* [tea/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/tea/install.sh) télécharge le binaire, vérifie l'empreinte et l'installe dans `/usr/local/bin` :

    ```bash
    curl -sS https://mborne.github.io/outils/tea/install.sh | bash
    ```

## Authentification

`tea` enregistre des **logins** (URL de l'instance + token) dans `~/.config/tea/config.yml`. Deux modes d'authentification sont possibles : **OAuth** (via le navigateur) ou **token** (token d'accès). Dans les deux cas, pour vérifier les logins enregistrés et le compte actif :

```bash
tea login status
tea whoami
```

Chaque instance correspond à un login nommé : `tea login default forge` définit celui utilisé par défaut et l'option `--login` permet d'en utiliser ponctuellement un autre (ex : `tea repos list --login gitea.com`).

Dans un dépôt cloné, `tea` déduit l'instance et le dépôt à partir du remote git (`--remote upstream` pour en choisir un autre, `--repo owner/depot` pour cibler un autre dépôt).

### OAuth

Si l'instance le permet, `tea login add --oauth` propose une authentification OAuth via le navigateur :

```bash
tea login add --oauth --name forge --url https://gitea.example.org
```

Cette méthode n'est pas disponible sur toutes les instances et devient plus complexe lorsque `tea` s'exécute sur une machine distante (ex : via SSH).

### Token

Le mode le plus portable consiste à générer un **token d'accès** depuis l'interface web (*Paramètres > Applications*) en choisissant les scopes nécessaires (ex : `read:user`, `write:repository`, `write:issue`), puis à l'enregistrer :

```bash
tea login add --name forge --url https://gitea.example.org --token "$TOKEN"
```

Sans option, `tea login add` pose les questions de manière interactive.

!!!warning "Portée du token"

    Les scopes d'un token Gitea s'appliquent à **tous les dépôts accessibles au compte** (sans restriction à quelques dépôts) et le token est stocké en clair dans `config.yml`. Limiter les scopes au strict nécessaire et révoquer le token dès qu'il n'est plus utilisé.

## Configuration de git

Comme `gh auth setup-git`, `tea` peut servir de *credential helper* pour que `git clone` / `git push` en HTTPS réutilisent le token du login :

```bash
# pour tous les logins enregistrés
tea login helper setup
# ou à l'ajout d'un login
tea login add --git-credentials ...
```

## Utilisation

Les exemples ci-dessous correspondent à la version 0.16.0. Pour afficher l'aide :

```bash
tea --help
tea pulls --help
```

### Dépôts

```bash
# lister les dépôts accessibles
tea repos list
# créer un dépôt privé initialisé avec un README
tea repos create --name mon-projet --private --init
# cloner un dépôt
tea clone gitea/tea
# ouvrir le dépôt courant dans le navigateur
tea open
```

### Issues

```bash
# lister les issues ouvertes
tea issues list
# rechercher dans toutes les issues
tea issues list --state all --keyword "tea"
# créer une issue
tea issues create --title "Mon titre" --labels enhancement --description-file issue.md
# afficher une issue
tea issues 12
```

### Pull requests

```bash
# créer une PR à partir de la branche courante
tea pulls create --title "Mon titre" --description-file pr.md
# lister les PR ouvertes
tea pulls list
# récupérer localement la branche d'une PR pour revue
tea pulls checkout 7
# fusionner une PR
tea pulls merge 7 --style merge
# supprimer les branches locale et distante d'une PR fermée
tea pulls clean 7
```

### Gitea Actions

```bash
# lister les dernières exécutions
tea actions runs list
# afficher les jobs puis les logs d'une exécution
tea actions runs view 42 --jobs
tea actions runs logs 42
# déclencher un workflow (on: workflow_dispatch)
tea actions workflows dispatch ci.yml --ref main
# gérer les secrets et variables
tea actions secrets list
tea actions variables set API_URL https://api.example.org
```

### Releases

```bash
# lister les releases
tea releases list
# créer une release (le tag est créé s'il n'existe pas)
tea releases create --tag v1.0.0 --title v1.0.0 --note-file CHANGELOG.md --asset dist/mon-outil.tar.gz
```

### API

`tea api` appelle l'API REST de Gitea en réutilisant l'authentification. Le préfixe `/api/v1/` est ajouté automatiquement et les variables `{owner}` et `{repo}` sont remplacées à partir du dépôt courant :

```bash
# dernière version d'un outil
tea api --login gitea.com repos/gitea/tea/releases/latest | jq -r .tag_name
# issues ouvertes du dépôt courant
tea api "repos/{owner}/{repo}/issues?state=open" | jq -r '.[].title'
```

## Points d'attention

* **Version** : les commandes `actions runs`, `actions workflows` et `api` sont récentes (ex : absentes de la version `0.10`). Vérifier la version installée avec `tea --version`.
* **Forgejo** : son API est dérivée de celle de Gitea et reste compatible pour l'essentiel, mais des écarts sont possibles sur les fonctionnalités récentes. Forgejo propose aussi son propre client [forgejo-cli](https://codeberg.org/forgejo-contrib/forgejo-cli).
* **Instance interne** : avec un certificat signé par une autorité interne, ajouter l'autorité au magasin du système (`/usr/local/share/ca-certificates` puis `sudo update-ca-certificates`) plutôt que d'utiliser `tea login add --insecure` qui désactive la vérification TLS.
* **Modèle de travail** : `tea` suppose que l'état local est poussé sur le remote (ex : `git push` avant `tea pulls create`).

## Ressources

* [gitea.com - gitea/tea - Gitea CLI](https://gitea.com/gitea/tea)
* [gitea.com - gitea/tea - Référence des commandes (CLI.md)](https://gitea.com/gitea/tea/src/branch/main/docs/CLI.md)
* [docs.gitea.com - Gitea](https://docs.gitea.com/)
* [docs.gitea.com - API](https://docs.gitea.com/development/api-usage)
