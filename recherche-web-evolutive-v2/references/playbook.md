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
  estimation antérieure. *(coffre, lint 2026-12-03)*
- **Santé mondiale / épidémies / pandémie** → source primaire : **OMS**, avec ses
  relais officiels (ONU Info en français, OPS/PAHO au niveau régional). Recouper
  avec presse scientifique réputée (Nature, The Lancet). *(test 2026-06-17)*

## Stratégie de requête
*(Formulations, langues, opérateurs de recherche qui ont bien marché.)*

- Pour un fait technique daté (versions, EOL), **endoflife.date** donne dates de
  sortie et de fin de support de façon fiable et structurée. *(test 2026-06-17)*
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

## Pièges & impasses
*(Ce qui fait perdre du temps — à éviter la prochaine fois.)*

- Ne pas choisir une source juste parce qu'elle « regroupe plusieurs faits » : sur
  un sujet à enjeu, ce réflexe pousse vers des blogs de vendeurs. L'économie porte
  sur le **nombre de requêtes**, pas sur la **qualité des sources**.
  *(test 2026-06-17)*

## Restitution
*(Ce qui rend un rapport vraiment utile selon le type de demande.)*

_(vide)_
