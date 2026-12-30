# AGENTS.md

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
- Mesurer la qualite des pages (skill `md-quality`, configuree par `.md-quality.yml`) : `uv run .claude/skills/md-quality/scripts/metrics.py --docs docs --scope docs/<theme>`
- Mettre a jour la skill `md-quality` (installee depuis [mborne/skills](https://github.com/mborne/skills), version figee dans `skills-lock.json`) : `npx skills add mborne/skills --skill md-quality -a claude-code`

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

## Conventions de redaction

Les conventions du site (organisation des fichiers, structure des pages, metadonnees, vocabulaire de tags, liens, exemples multi-langages) sont publiees dans [docs/conventions/index.md](docs/conventions/index.md).
La typologie est publiee dans [docs/types/index.md](docs/types/index.md). Ces pages sont les sources de reference, a respecter et a mettre a jour en cas d'evolution.

Precisions pour les agents :

- En-tete YAML : `type` en premiere cle, puis `description` (entre guillemets doubles si elle contient deux-points suivis d'une espace), `generated`, `tags` (liste indentee de 4 espaces) et `search`.
- `generated.by` : acteur OKF `<producteur>/<version>` de l'agent qui redige (ex : `claude-code/claude-opus-5-5`), coherent avec le `Co-Authored-By` du commit ; ne pas ajouter de mention IA dans le texte (badge genere par `overrides/partials/tags.html`).
- `Thème` : pages d'accueil des entrees de premier niveau de `nav` ; `Rubrique` : pages d'accueil de leurs sous-sections ; `Index` : `outils/index.md`, `tags/index.md`, `types/index.md` (tag `Index` masque via `shadow_tags`).
- `Document` : type de repli, uniquement si aucun autre type ne convient (plusieurs pages `Document` similaires = type manquant a ajouter).
- Les pages `index.md` portent aussi ces metadonnees (pas de conformite stricte OKF sur les `index.md`, qui restent des pages de contenu MkDocs).
- Ajout d'un type : le declarer dans `docs/types/index.md`, dans `include` de la liste `types` et dans `exclude` de la liste `outils` (`listings_map` de `mkdocs.yml`).
- Ajout d'un tag de domaine ou de sujet : l'ajouter au vocabulaire de `docs/conventions/index.md` et a `include` de la liste `tags` (`listings_map` de `mkdocs.yml`), sinon il n'apparait pas dans `docs/tags/index.md` et n'est pas cliquable.
- Le code des exemples doit etre teste (compilation / execution) avant integration.

## Regle creation fiche outil/service

- Les fiches sont au format `docs/outils/{nom}/index.md` avec les metadonnees decrites dans les conventions (`type: Outil`, `description`, `generated` si redigee par IA, `tags`).
- Pour apparaitre dans une section de `docs/outils/index.md`, la fiche porte le tag de sujet correspondant (titres de section = sujets de la liste `outils`, tries par ordre alphabetique) : ajouter le sujet a `include` de la liste `outils` dans `mkdocs.yml` s'il n'y figure pas.
- La fiche n'est **pas** ajoutee dans `nav` : elle apparait dans `docs/outils/index.md` via ses tags (liste `<!-- material/tags outils -->` definie dans `listings_map` du plugin `tags` de `mkdocs.yml`) et son fil d'Ariane "Accueil > Outils" est calcule par `overrides/partials/path.html`.
- Dans cette liste, `scope: true` limite aux pages de `docs/outils/` et `exclude` ecarte les types autres que `Outil` et `Langage de programmation` (guides, concepts...) : conserver ces options et completer `exclude` si un type est ajoute.

## Regle navigation (`nav` dans `mkdocs.yml`)

- Toutes les pages sont referencees dans `nav`, sauf les fiches outils (`docs/outils/`, voir ci-dessus), les pages du pied de page (`mentions-legales`, `cookies`) et `tp-geometry-check` (reprise de l'URL de l'ancienne page GitHub Pages du depot devenu prive). Zensical ne signale pas les pages absentes de `nav` : verifier a la main.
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
- Conventions de redaction : [docs/conventions/index.md](docs/conventions/index.md)
- Configuration site : [mkdocs.yml](mkdocs.yml)
- Workflow CI : [.github/workflows/ci.yml](.github/workflows/ci.yml)
- Regles Markdown : [.markdownlint.yml](.markdownlint.yml)
- Controle des liens : [markdown-link-check.config.json](markdown-link-check.config.json)
