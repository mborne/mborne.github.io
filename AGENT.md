# AGENT.md

Ce depot contient la source du site https://mborne.github.io, genere avec [Zensical](https://zensical.org/) (configuration compatible MkDocs dans `mkdocs.yml`).

## Objectif pour un agent

- Privilegier des modifications ciblees dans `docs/`, `mkdocs.yml`, `overrides/` et les fichiers de configuration associes.
- Eviter de modifier `site/` (contenu genere).
- Garder des changements petits, lisibles et coherents avec le style Markdown existant.

## Arborescence utile

- `docs/` : sources Markdown du site.
- `mkdocs.yml` : navigation (`nav`), theme, plugins, extensions Markdown.
- `overrides/` : surcharges des templates du theme zensical (moteur minijinja : pas de methodes Python comme `str.startswith()`, attributs de page parfois absents).
- `.github/workflows/ci.yml` : pipeline CI/deploiement GitHub Pages.
- `pyproject.toml` et `uv.lock` : dependances Python (via `uv`).

## Commandes essentielles

- Lancer le serveur local : `uv run zensical serve`
- Construire le site en mode strict : `uv run zensical build --clean --strict` (arreter `zensical serve` avant : les deux ecrivent dans `site/`)
- Mettre a jour les dependances : `uv sync --upgrade`
- Synchroniser les dependances lockees : `uv sync --locked`
- Linter/fixer le Markdown : `npx markdownlint-cli2 "docs/**/*.md" --fix`
- Verifier les liens : `npx -y markdown-link-check -c markdown-link-check.config.json ./docs`

## Verification avant livraison

1. Si vous avez modifie des pages Markdown, executer au minimum le lint Markdown et la verification des liens.
2. Si vous avez modifie la structure/navigation/plugins, verifier le build local en mode strict (`uv run zensical build --clean --strict`).
3. Confirmer qu'aucun fichier genere de `site/` n'a ete modifie.

## Conventions et points d'attention

- Le contenu est majoritairement en francais. Conserver la langue de la page modifiee.
- Respecter `.markdownlint.yml` (notamment indentation 4 espaces).
- Certains liens externes sont exclus du controle dans `markdown-link-check.config.json`.
- Plusieurs dossiers d'exemples sont exclus du build via le plugin `exclude` dans `mkdocs.yml`.
- `mkdocs.yml` utilise des tags YAML specifiques (voir `.vscode/settings.json`) ; eviter les reformattages agressifs de ce fichier.

## Regle creation fiche outil/service

- Les fiches sont au format `docs/outils/{nom}/index.md` (ne pas utiliser `README.md`, réservé aux dossiers d'exemples de code).
- Les metadonnees YAML doivent etre renseignees (`type: Outil`, `description`, tags).
- Les tags existants peuvent etre recuperes depuis `docs/outils/index.md`.
- La mention "> 🤖 Rédaction assistée par IA." doit etre presente dans les fiches generees par IA.
- La fiche n'est **pas** ajoutee dans `nav` : elle apparait dans `docs/outils/index.md` via ses tags (listes `<!-- material/tags { include: [...] } -->`) et son fil d'Ariane "Accueil > Outils" est calcule par `overrides/partials/path.html`.

## Regle metadonnees OKF (`type` et `description`)

Chaque page porte un en-tete YAML inspire de l'[Open Knowledge Format (OKF)](docs/ia/llm/okf/index.md) (voir [issue #38](https://github.com/mborne/mborne.github.io/issues/38)) :

- `type` (obligatoire, premiere cle) : une valeur de la liste ci-dessous.
- `description` (obligatoire, juste apres `type`) : une phrase en francais (80 a 160 caracteres, point final, sans Markdown) resumant ce que la page apporte. Entourer de guillemets doubles si elle contient `: `.
- Les pages `index.md` portent aussi ces metadonnees (pas de conformite stricte OKF sur les `index.md`, qui restent des pages de contenu MkDocs).

| `type` | Usage |
| ------ | ----- |
| `Rubrique` | Page d'accueil d'une rubrique (renvoie principalement vers d'autres pages) |
| `Concept` | Explication d'une notion (programmation, reseau, DevOps, IA...) |
| `Point de vue` | Reflexion argumentee, prise de recul ou position defendue sur un sujet |
| `Patron de conception` | Fiche d'un patron (`architecture/patrons-conception/`) |
| `Outil` | Fiche outil ou service (`outils/{nom}/index.md`) |
| `Langage de programmation` | Fiche d'un langage (`outils/{langage}/index.md`) |
| `Guide pratique` | Procedure pas a pas pour realiser une tache |
| `Bonnes pratiques` | Recommandations sur un sujet |
| `Tutoriel` | TP guide |
| `Panorama` | Selection commentee d'outils ou de ressources sur un theme |
| `Retour d'expérience` | Enseignements tires d'experimentations |
| `Exemple de code` | `README.md` d'un dossier d'exemple de code |
| `Information légale` | Page presente par obligation legale (mentions legales, cookies) |
| `Journal` | Historique des evolutions groupe par date (equivalent du `log.md` OKF) |
| `Document` | Type de repli, uniquement si aucun autre type ne convient (plusieurs pages `Document` similaires = type manquant a ajouter) |

## Regle exemples d'implementation multi-langages

- Les implementations d'un meme exemple dans plusieurs langages sont presentees en onglets (`pymdownx.tabbed` : `=== "TypeScript"`).
- Les onglets suivent systematiquement l'ordre : **TypeScript, Java, Python, C++, PHP** (un langage non pertinent peut etre omis sans changer l'ordre des autres).
- Le code des exemples doit etre teste (compilation / execution) avant integration.

## Regle navigation (`nav` dans `mkdocs.yml`)

- Toutes les pages sont referencees dans `nav`, sauf les fiches outils (`docs/outils/`, voir ci-dessus) et les pages du pied de page (`mentions-legales`, `cookies`). Zensical ne signale pas les pages absentes de `nav` : verifier a la main.
- Ne pas utiliser `not_in_nav` : zensical exclut ces pages du build.
- Chaque page commence par un titre de niveau 1 (`# ...`) : zensical en deduit le titre de la page (necessite `toc_depth: 1-4`, sinon le titre devient le nom du fichier, ex. "Index").
- Une rubrique commence par sa page d'accueil (`index.md` ou `README.md`) pour que `navigation.indexes` la rende cliquable.
- Les libelles de `nav` sont volontairement plus courts que les titres des pages (le contexte est donne par le fil d'Ariane).

## Regle confidentialite (plugin `privacy` dans `mkdocs.yml`)

- Le plugin `privacy` doit copier **toutes** les ressources externes (polices, scripts, CSS, images) dans le site pour qu'aucune ne soit chargee depuis un domaine tiers.
- Seule exception : `stats.quadtreeworld.net` (Matomo, ressource de confiance), exclue via `assets_exclude`.
- Ne pas utiliser `assets_include` : il restreint la copie aux seules ressources listees (toutes les autres restent chargees depuis l'exterieur).
- Ne pas ajouter d'autre exclusion sans accord explicite.

## References

- Guide projet : [README.md](README.md)
- Configuration site : [mkdocs.yml](mkdocs.yml)
- Workflow CI : [.github/workflows/ci.yml](.github/workflows/ci.yml)
- Regles Markdown : [.markdownlint.yml](.markdownlint.yml)
- Controle des liens : [markdown-link-check.config.json](markdown-link-check.config.json)
