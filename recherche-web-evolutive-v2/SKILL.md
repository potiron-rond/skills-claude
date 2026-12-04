---
name: recherche-web-evolutive-v2
description: >-
  Recherche internet proportionnée, adossée au second cerveau de potiron rond.
  DÉCLENCHE-toi dès que répondre exige une info EXTERNE ou À JOUR que tu n'as
  pas sûrement : prix, versions, compatibilités, dates, lois et règles, actu,
  réputation, comparatifs, choix d'achat ou de matériel. Sois proactif sur
  l'implicite ('depuis quand', 'c'est vrai que', 'combien maintenant', 'est-ce
  que ça marche avec') comme sur l'explicite : se renseigner, vérifier un fait,
  comparer des options, faire le point, enquêter sur un sujet contesté. NE
  déclenche PAS si le matériel est fourni ou local : résumer, traduire ou
  analyser un texte ou des fichiers donnés, vérifier un calcul, coder selon des
  specs fournies, conseil général. Piliers : coffre d'abord, triage de l'effort,
  échelle de fiabilité 1 à 4, auto-contrôle avant de répondre, leçon à chaud.
---

# Recherche web évolutive (V2, révision du 2026-12-03)

Ce skill est le volet web du second cerveau : il sert le protocole QUERY du coffre
(`AGENTS.md` §7, étape 5) et déclenche son INGEST (§6). Si le coffre est accessible,
ses règles priment sur celles-ci.

Le coffre est le dossier `second-cerveau` de l'espace IA de potiron rond, aujourd'hui
`T:\IA\second-cerveau` (la lettre du disque peut changer d'un PC à l'autre). Il est
« accessible » si son `AGENTS.md` se lit. Sinon (claude.ai, autre machine), on saute
tout ce qui le concerne.

## Étape 0 — Calibrage

Lis `references/playbook.md` : les bonnes sources par domaine, les pièges déjà
rencontrés, les requêtes qui ont marché. Applique ce qui concerne la question.

## Étape 1 — Triage

- **Éclair** : un fait précis, peu sujet à débat (version, date, définition, prix
  affiché). Une source fiable suffit.
- **Standard** : il faut recouper ou comparer (« quel est le meilleur X pour Y »,
  « que sait-on de Z »). 2 à 4 sources indépendantes.
- **Approfondi** : sujet contesté, à enjeu, ou sources contradictoires (droit,
  sécurité, controverses, choix coûteux). Sources multiples et réfutation active.

En cas de doute, commence au niveau en dessous et escalade si les sources divergent.
**L'économie porte sur le NOMBRE de requêtes, jamais sur la QUALITÉ des sources.**

## Étape 2 — Coffre d'abord

- **Standard et Approfondi** : lis `AGENTS.md` en entier (son contrat l'exige), puis
  applique QUERY §7, étapes 1 à 4. Le coffre couvre et c'est à jour → réponds depuis
  le coffre, sans web. Couverture partielle, `revoir_le` dépassé ou `conteste` →
  cherche sur le web UNIQUEMENT ce qui manque.
- **Éclair** : consulte le coffre seulement si `AGENTS.md` a déjà été lu dans la
  session (une recherche mécanique ne coûte alors presque rien). Sinon, va au web :
  une réponse Éclair est jetable et ne justifie pas de lire la constitution.

## Étape 2 bis — Kiwix pour le savoir stable

Avant le web, aiguille selon la nature de la question :
- **Savoir mouvant** (prix, actualité, versions, disponibilités, lois et règles
  récentes, réputation actuelle) → directement à l'étape 3, sans Kiwix.
- **Savoir stable** (notion, définition, histoire, sciences, technique établie,
  biographie, géographie, œuvre) → appelle le skill `recherche-kiwix` (sources hors
  ligne). Son verdict décide de la suite : **suffisant** → réponds sans web ;
  **partiel** → cherche sur le web UNIQUEMENT le point manquant ; **insuffisant** ou
  Kiwix indisponible → étape 3 normalement.

Ce que Kiwix apporte passe par la même échelle de fiabilité (Wikipédia = niveau 2)
et la même ingestion que le web, avec la date de l'instantané comme `date_info`.

## Étape 3 — Chercher

**Outils**, dans cet ordre :
- `WebSearch` en mode standard par défaut.
- `WebSearch` en mode étendu si le résultat standard est maigre, hors sujet ou
  peut-être périmé ; d'emblée pour un fait très récent, un prix, une disponibilité
  ou un fait pointu.
- Lire la page elle-même (`WebFetch`, ou l'agent `web-fetch` à défaut) pour toute
  affirmation clé : un extrait de moteur n'est pas une source.
- Un navigateur seulement pour une page qui exige un rendu, une interaction ou la
  connexion de potiron rond (Claude in Chrome uniquement s'il le demande).
- Approfondi : si la question mérite un long rapport, PROPOSE en une ligne le skill
  `deep-research` (plusieurs sous-agents, coûteux) ; ne le lance pas sans accord. Son
  rapport passe ensuite par l'échelle et l'auto-contrôle comme toute autre source.

**Langue** : cherche dans celle qui offre les meilleures sources (souvent l'anglais
pour la tech, la langue du pays pour un sujet local). Restitue en français.

**Échelle de fiabilité**, partagée avec le coffre (champ `fiabilite`) :

1. **Primaire / officielle** : l'auteur ou l'éditeur d'origine (doc officielle,
   spécification, texte de loi, données brutes, blog de l'équipe concernée).
2. **Secondaire indépendante et réputée** : presse spécialisée, organismes,
   plusieurs entre elles qui se recoupent.
3. **Source à intérêt** : vendeur du produit, blog d'entreprise qui vend la
   solution, billet qui promeut sa propre réalisation. Utile pour s'orienter,
   jamais comme preuve sur un point à enjeu.
4. **Source faible** : contenu SEO, généré, forum non vérifié, page sans date ni
   auteur. À éviter.

Règle : une affirmation clé en Standard ou Approfondi repose sur le niveau 1, ou sur
deux sources de niveau 2 qui se recoupent sans se recopier.

Selon le niveau :
- **Éclair** : une requête ciblée, une source de référence.
- **Standard** : 2 à 4 sources indépendantes. Convergence → conclus ; divergence →
  signale-la, ne tranche pas au hasard.
- **Approfondi** : plusieurs angles, au besoin plusieurs langues. Pour chaque
  affirmation clé, **cherche activement à la réfuter** : trois pages qui se
  recopient ne valent pas une info qui survit à une contradiction.

Pour chaque source retenue, note la date où l'information est vraie (pas seulement
la date de publication) : c'est le `date_info` dont l'ingestion aura besoin, et ce
qui a pu changer (politique, version, loi) se juge à cette date.

## Étape 4 — Auto-contrôle AVANT de répondre

- [ ] Playbook lu et appliqué ; coffre consulté si Standard ou Approfondi.
- [ ] Savoir stable : Kiwix consulté avant le web ; savoir mouvant : Kiwix sauté.
- [ ] Chaque affirmation clé tient à une source assez haute dans l'échelle.
- [ ] Sujet à enjeu : j'ai tenté de réfuter, et l'info a tenu.
- [ ] Rien qui ait pu changer sans que j'aie vérifié la date.
- [ ] Effort proportionné : ni source bâclée, ni requêtes inutiles.
- [ ] Format adapté, en français, sources citées.

Si un point cloche, corrige maintenant, avant de répondre.

## Étape 5 — Restituer

Toujours en français, sources citées avec leur niveau de fiabilité, et sur un point
sensible un mot sur *pourquoi* la source fait autorité. Ce qui vient du coffre se cite
sur deux niveaux : la page `[[…]]` ET sa source (§7, étape 6).

- **Éclair** : la réponse en une phrase et le lien.
- **Standard** : quelques points structurés, les sources, les désaccords éventuels.
- **Approfondi** : mini-rapport (synthèse, points clés, **ce qui reste incertain ou
  contesté**, sources). Une incertitude assumée vaut mieux qu'une fausse certitude.

## Étape 6 — Après la réponse

**Ingérer.** Standard ou Approfondi avec coffre accessible : exécute INGEST
(`AGENTS.md` §6), un commit dans le dépôt du coffre. Éclair : rien.

**Leçon à chaud.** Si, et seulement si, la recherche a appris quelque chose qui
resservira à D'AUTRES recherches (une source qui fait autorité dans un domaine, un
piège, une requête qui a débloqué), ajoute UNE ligne dans la bonne catégorie du
playbook, suffixée *(recherche AAAA-MM-JJ)*. « Le site X fait autorité sur Y » se
généralise ; « la réponse était 4.2.1 » non. Le plus souvent, il n'y a rien à
ajouter. Si la leçon existe déjà, ne l'ajoute pas ; si la catégorie dépasse son
plafond, fusionne ou retire la moins utile. Commit dans le dépôt du skill.

Le lint mensuel du coffre (`AGENTS.md` §8, L9) ajoute lui aussi des leçons, tirées du
contenu du coffre. La leçon à chaud capte ce que le lint ne voit pas : le chemin de
la recherche.

## Historique

- 2026-06-17 : V2 (triage, auto-contrôle, mémoires playbook et interaction, `/rétro`).
- 2026-12-03 : adossée au coffre. `interaction.md` retirée (doublon de la mémoire de
  Claude) ; `/rétro`, jamais utilisée en six mois, remplacée par la leçon à chaud ;
  outils mis à jour (WebSearch standard ou étendu avant le navigateur).
- 2026-12-04 : étape 2 bis, appel du skill `recherche-kiwix` (sources hors ligne)
  pour le savoir stable avant le web ; le savoir mouvant va droit au web.
