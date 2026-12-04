# Carnet de recherche — leçons accumulées

Mémoire **tactique** du skill `recherche-web-evolutive-v2` : bonnes sources,
formulations, pièges, méthodes de vérification. Lue au début de chaque recherche.
Enrichie de deux façons : à chaud par le skill (étape 6, une leçon au plus par
recherche) et par le lint mensuel du coffre (`AGENTS.md` §8, L9).

**Plafond actuel : 10 leçons par catégorie.** potiron rond le change en le demandant.

Discipline : chaque leçon doit être *généralisable* (utile au-delà de la recherche
qui l'a produite), *concise* (1-2 lignes) et *non redondante*. Quand une catégorie
atteint le plafond, on consolide plutôt que d'empiler.

---

## Sources & fiabilité
*(Où trouver du fiable selon le domaine.)*

- **Support web / Safari / PWA sur iOS** → sources primaires : **blog WebKit**
  (équipe Safari) et **doc développeur Apple**. Éviter les blogs de vendeurs de
  push (MagicBell, etc.) : intérêt commercial, pas une preuve. *(test 2026-06-17)*
- Un **billet qui promeut sa propre implémentation** (dépôt GitHub, newsletter),
  même gratuite et open source, est une source à intérêt (3), pas une secondaire
  indépendante (2). Juger la fiabilité à la lecture, jamais la reprendre d'une
  estimation antérieure. *(coffre, lint 2026-12-03)* Le dépôt d'un outil (README,
  SKILL.md, code) reste primaire (1) sur ce que fait l'outil, à intérêt (3) sur ce
  qu'il vaut : le dire dans « ce que la source ne dit pas ». *(coffre, lint 2026-12-04)*
- **Santé mondiale / épidémies / pandémie** → source primaire : **OMS**, avec ses
  relais officiels (ONU Info en français, OPS/PAHO au niveau régional). Recouper
  avec presse scientifique réputée (Nature, The Lancet). *(test 2026-06-17)*
- **Compatibilité d'un paquet Python avec une version de Python** → API JSON de
  PyPI *de la version précise* (`pypi.org/pypi/<paquet>/<version>/json`) :
  `requires_python` et noms des wheels (`cp314`, `abi3`) du paquet ET de ses
  dépendances compilées, puis les tickets du dépôt. Un `requires_python` sans
  plafond ne prouve rien. *(recherche 2026-12-03)*
- **Vitesse d'un LLM sur iGPU ou APU** → le tableau Vulkan de llama.cpp (GitHub,
  discussion #10879, protocole `llama-bench` fixe) compare les puces entre elles ;
  il ne donne ni la mémoire ni la date des lignes. *(recherche 2026-12-03)*
- **Fiabilité mesurée des agents IA** → **METR** (metr.org, horizon temporel à 50 %) ; vérifier la version de méthode en vigueur (Time Horizon 1.1 depuis 2026-01) avant de reprendre un chiffre. Les blogs d'éditeurs (Anthropic, OpenAI) sont primaires sur leurs pratiques, pas sur la fiabilité. *(recherche 2026-12-03)*
- **Obsidian** → sources primaires : `obsidian.md/help` (aide) et `obsidian.md/changelog` (une note datée par version). Les annuaires de serveurs MCP (mcpservers.org, glama, lobehub) sont des catalogues sans vérification : niveau 4, pour trouver un dépôt, jamais comme preuve. *(recherche 2026-12-04)*

## Stratégie de requête
*(Formulations, langues, opérateurs de recherche qui ont bien marché.)*

- Pour un fait technique daté (versions, EOL), **endoflife.date** donne dates de
  sortie et de fin de support de façon fiable et structurée. *(test 2026-06-17)*
- **Activité d'un dépôt GitHub** → `api.github.com/repos/<proprio>/<depot>/commits?per_page=1` (champ `commit.author.date`) : la page HTML lue par WebFetch ne montre pas la date du dernier commit, et les étoiles ne disent rien de la maintenance. *(coffre, lint 2026-12-04)*
- **Sujet international à restituer en français** : lancer en parallèle une requête
  en anglais (sources institutionnelles mondiales) et une en français (relais
  officiels francophones — ONU, gouvernements). La requête FR ramène souvent
  directement chiffres et formulations réutilisables. *(test 2026-06-17)*

## Triage & profondeur
*(Reconnaître le bon niveau d'effort pour un type de question.)*

- Un sujet *a priori* sensible (santé, droit, sécurité) mais portant sur des
  **faits historiques largement consensuels**, et demandé « brièvement », se traite
  en **Standard**, pas en Approfondi. Réserver la réfutation active aux **points
  réellement contestés** du sujet (ex. COVID : chronologie consensuelle, seul le
  *bilan chiffré* mérite la prudence). *(test 2026-06-17)*
- **`deep-research`** coûte environ 4 fois une recherche Approfondi du skill
  (520 k contre 128 k tokens au test du 2026-12-03) sans être plus fiable sur le
  point décisif. Le réserver à un long rapport explicitement voulu par potiron rond.
  *(test comparatif 2026-12-03)*

## Vérification
*(Comment recouper ou réfuter efficacement une affirmation.)*

- Une affirmation du type « PWA / Web Push **pas disponible dans l'UE** » est
  probablement **périmée** : Apple a annoncé le retrait (fév. 2024) puis fait
  marche arrière (mars 2024). Sur les politiques susceptibles de changer, toujours
  vérifier la **date** de l'info. *(test 2026-06-17)*
- Sur un **bilan chiffré** (décès, cas, victimes), distinguer le chiffre
  **déclaré/officiel** de l'**estimation** (ex. surmortalité) : ils ne mesurent pas
  la même chose. Donner les deux plutôt que de trancher. *(test 2026-06-17)*
- Avant de déclarer deux chiffres **contradictoires**, vérifier qu'ils mesurent le
  **même objet** (ex. seuils d'échelle : navigation par index, wiki append-only et
  fichier chargé d'un bloc ne se comparent pas). *(coffre, lint 2026-12-03)*
- Quand une source secondaire **caractérise une source primaire** (« X est
  append-only »), relire la primaire : la caractérisation peut être fausse et
  servir l'argument de l'auteur. *(coffre, lint 2026-12-03)*
- **Droit français** → lire l'article sur Légifrance (`loda/article_lc/LEGIARTI…`),
  qui affiche « En vigueur depuis le… » ; ajouter `/AAAA-MM-JJ` à l'URL montre la
  version alors en vigueur, pour démasquer une règle abrogée que des sites
  recopient encore. *(recherche 2026-12-03)*
- **Évaluer un skill ou un outil tiers** → lire son fichier réel (SKILL.md, code), pas seulement le README : sur obs-memory, le README donnait un chemin inexistant et un comportement contraire au SKILL.md. *(recherche 2026-12-04)*

## Pièges & impasses
*(Ce qui fait perdre du temps — à éviter la prochaine fois.)*

- Ne pas choisir une source juste parce qu'elle « regroupe plusieurs faits » : sur
  un sujet à enjeu, ce réflexe pousse vers des blogs de vendeurs. L'économie porte
  sur le **nombre de requêtes**, pas sur la **qualité des sources**.
  *(test 2026-06-17)*
- **Prix et stock** : ne jamais reprendre un prix d'extrait de moteur de recherche.
  Lire la page du vendeur et dater le relevé. Au test comparatif du 2026-12-03,
  deux recherches sur trois ont retenu un prix d'extrait (710 €, 703 $) que la
  page démentait (799 €, épuisé). *(recherche 2026-12-03)*
- **Port USB-C d'un portable** : ne jamais présumer qu'il sort la vidéo (DP Alt
  Mode). Vérifier dans le test **Notebookcheck** (section connectique, citée mot pour
  mot) ou la fiche du constructeur ; les pages support HP expirent souvent au fetch.
  *(recherche 2026-12-04)*

## Restitution
*(Ce qui rend un rapport vraiment utile selon le type de demande.)*

_(vide)_
