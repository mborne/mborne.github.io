---
type: Outil
description: "Client en ligne de commande officiel de GitLab : installation, authentification, instance auto-hébergée, dépôts, issues, MR, GitLab CI, releases et API."
generated:
    by: claude-code/claude-opus-5-6
tags:
    - Outil
    - DevOps
    - Gestion de code
search:
    boost: 2
---

# GitLab CLI

[GitLab CLI](https://gitlab.com/gitlab-org/cli) (`glab`) est l'outil en ligne de commande officiel de GitLab. Il permet de manipuler les **dépôts**, les **issues**, les **merge requests**, les **releases** et les **pipelines GitLab CI** depuis le terminal, ainsi que d'appeler directement l'**API GitLab**.

Il fonctionne avec gitlab.com et avec les instances auto-hébergées (GitLab 16.0 ou plus récent).

C'est l'équivalent pour GitLab de [GitHub CLI (gh)](../gh/index.md) et de [Gitea CLI (tea)](../tea/index.md).

## Cas d'utilisation

* Gestion des **issues** et des **merge requests** depuis le terminal (ou par un agent IA)
* Validation du fichier `.gitlab-ci.yml`, suivi et déclenchement des **pipelines GitLab CI**
* Création de **releases** et téléchargement de leurs fichiers
* Appel de l'**API GitLab** en réutilisant l'authentification (scripts)
* Fourniture des identifiants à `git` pour les opérations en HTTPS

## Installation

Le paquet `glab` est disponible dans les dépôts Ubuntu, mais sa version est très en retard sur les releases (ex : 1.36.0 sur Ubuntu 24.04).

Les [releases](https://gitlab.com/gitlab-org/cli/-/releases) fournissent un paquet `.deb` et les empreintes SHA-256. [glab/install.sh](https://github.com/mborne/mborne.github.io/blob/main/docs/outils/glab/install.sh) télécharge le paquet, vérifie l'empreinte et procède à l'installation :

```bash
curl -sS https://mborne.github.io/outils/glab/install.sh | bash
```

## Configuration

### Authentification

Deux modes d'authentification sont possibles : **OAuth** (via le navigateur) ou **token** (personal access token). Dans les deux cas, pour vérifier le compte actif et l'emplacement de stockage du token :

```bash
glab auth status
```

Le token est enregistré dans le trousseau du système s'il est disponible. À défaut (ex : serveur, WSL sans trousseau), il est stocké **en clair** dans `~/.config/glab-cli/config.yml`.

#### OAuth

```bash
# via le navigateur
glab auth login --hostname gitlab.com --web
# sans navigateur local (code à saisir depuis un autre poste)
glab auth login --hostname gitlab.com --device
```

!!!warning "Droits étendus avec OAuth"

    Le token OAuth est accordé avec notamment les scopes `api` et `write_repository`. Il donne ainsi **accès en lecture et en écriture à l'ensemble des projets accessibles au compte**.

#### Token

Un [personal access token](https://docs.gitlab.com/user/profile/personal_access_tokens/) avec les scopes `api` et `write_repository` permet d'utiliser l'ensemble des commandes. Pour enregistrer un token lu sur l'entrée standard :

```bash
glab auth login --hostname gitlab.com --stdin < mon-token.txt
```

Pour une utilisation non interactive (scripts), le token peut aussi être fourni via la variable d'environnement `GITLAB_TOKEN` (prioritaire sur les identifiants enregistrés) :

```bash
export GITLAB_TOKEN=glpat-...
glab issue list -R mon-groupe/mon-projet
```

!!!tip "Limiter les droits"

    Un personal access token avec le scope `api` couvre tous les projets du compte. Pour un script ou un agent IA, privilégier un [project access token](https://docs.gitlab.com/user/project/settings/project_access_tokens/) limité à un projet (selon l'offre GitLab) avec une date d'expiration, ou le scope `read_api` si la lecture suffit.

!!!tip "GitLab CI"

    Dans un job GitLab CI, `GLAB_ENABLE_CI_AUTOLOGIN=true` permet d'utiliser le token éphémère `CI_JOB_TOKEN`, dont l'accès est limité à [certaines routes de l'API](https://docs.gitlab.com/ci/jobs/ci_job_token/). Ne pas le copier dans `GITLAB_TOKEN` : il serait refusé.

### Instance auto-hébergée

```bash
# s'authentifier sur l'instance
glab auth login --hostname gitlab.example.org
# l'utiliser par défaut en dehors d'un dépôt git
glab config set --global host gitlab.example.org
# ou pour une seule commande
GITLAB_HOST=gitlab.example.org glab repo clone mon-groupe/mon-projet
```

Dans un dépôt git, l'instance est déduite de l'URL du remote.

!!!note "OAuth sur une instance auto-hébergée"

    L'application OAuth de `glab` est intégrée à GitLab à partir de la version 19.7. Avec une version antérieure, un administrateur doit [déclarer une application](https://docs.gitlab.com/cli/authentication/) dont l'identifiant est à fournir à `glab`. À défaut, utiliser un token.

### Configuration de git

Comme `gh auth setup-git`, `glab` peut servir de *credential helper* pour que `git clone` / `git push` en HTTPS réutilisent son token. La configuration est proposée par `glab auth login` en mode interactif ou demandée par une option :

```bash
glab auth login --hostname gitlab.com --web --git-protocol https --setup-git-credential-helper
```

Cette commande ajoute la configuration suivante dans `~/.gitconfig` :

```ini
[credential "https://gitlab.com"]
    helper =
    helper = !/usr/bin/glab auth git-credential
```

Le protocole utilisé par `glab repo clone` est SSH par défaut. Il se configure avec `glab config set --global git_protocol https`.

## Utilisation

Les exemples ci-dessous correspondent à la version 1.141.0. Pour afficher l'aide :

```bash
glab --help
glab mr --help
```

### Dépôts

```bash
# cloner un dépôt
glab repo clone gitlab-org/cli
# cloner tous les dépôts d'un groupe
glab repo clone --group mon-groupe --paginate
# afficher la description d'un dépôt
glab repo view gitlab-org/cli
# ouvrir le dépôt courant dans le navigateur
glab repo view --web
# créer un dépôt privé dans un groupe
glab repo create mon-groupe/mon-projet --private
```

### Issues

```bash
# lister les issues ouvertes
glab issue list
# rechercher dans toutes les issues
glab issue list --all --search "glab"
# créer une issue
glab issue create --title "Mon titre" --label enhancement --description-file issue.md
# afficher une issue
glab issue view 12
```

### Merge requests

```bash
# créer une MR à partir de la branche courante (pousse la branche)
glab mr create --fill --yes
# lister les MR ouvertes
glab mr list
# récupérer localement la branche d'une MR pour revue
glab mr checkout 7
# fusionner une MR et supprimer la branche source
glab mr merge 7 --remove-source-branch
```

!!!warning "Fusion automatique"

    `glab mr merge` active par défaut la fusion automatique (`--auto-merge`) : si un pipeline est en cours, la MR est fusionnée plus tard, lorsqu'il réussit. Utiliser `--auto-merge=false` pour désactiver ce comportement.

### GitLab CI

```bash
# valider le fichier .gitlab-ci.yml
glab ci lint
# afficher l'état du pipeline de la branche courante
glab ci status
# attendre la fin du pipeline (scripts)
glab ci status --wait
# parcourir les jobs du pipeline (interface interactive)
glab ci view
# suivre les logs d'un job
glab ci trace mon-job
# déclencher un pipeline
glab ci run --branch main --variables "DEPLOY_ENV:recette"
```

### Releases

```bash
# créer une release avec des fichiers (le tag est créé s'il n'existe pas)
glab release create v1.0.0 --notes-file CHANGELOG.md ./dist/*.tar.gz
# télécharger les fichiers d'une release
glab release download v1.141.0 -R gitlab-org/cli --asset-name '*amd64.deb'
```

### API

`glab api` appelle l'API REST (ou GraphQL) de GitLab en réutilisant l'authentification, avec un filtrage du résultat via `--jq`. Le chemin d'un projet est encodé (`/` devient `%2F`) et `:fullpath` est remplacé par celui du dépôt courant :

```bash
# dernière version d'un outil
glab api "projects/gitlab-org%2Fcli/releases?per_page=1" --jq '.[0].tag_name'
# branches du dépôt courant
glab api projects/:fullpath/repository/branches --jq '.[].name'
```

## Points d'attention

* **Proxy sortant** : `glab` utilise les variables d'environnement usuelles (`HTTPS_PROXY`, `NO_PROXY`, voir [Proxy sortant](../../devops/reseau/flux/proxy-sortant/proxy-env-vars.md)). Un proxy peut aussi être défini pour une instance :

    ```bash
    glab config set proxy http://proxy.example.org:3128 --host gitlab.example.org
    ```

* **Certificat d'une instance interne** : ajouter l'autorité au magasin du système (`/usr/local/share/ca-certificates` puis `sudo update-ca-certificates`) ou la déclarer pour `glab`, plutôt que de désactiver la vérification TLS (`skip_tls_verify`) :

    ```bash
    glab config set ca_cert /chemin/vers/ca.pem --host gitlab.example.org
    ```

* **Télémétrie** : `glab` envoie par défaut des données d'usage à l'instance GitLab. Pour la désactiver : `glab config set --global telemetry false`.

## Ressources

* [gitlab.com - gitlab-org/cli - GitLab CLI](https://gitlab.com/gitlab-org/cli)
* [docs.gitlab.com - GitLab CLI (glab)](https://docs.gitlab.com/cli/)
* [docs.gitlab.com - Authenticate with GitLab](https://docs.gitlab.com/cli/authentication/)
* [docs.gitlab.com - Configure the CLI](https://docs.gitlab.com/cli/configuration/)
