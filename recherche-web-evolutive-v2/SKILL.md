---
name: recherche-web-evolutive-v2
description: >-
  Recherche internet adaptative et auto-apprenante (V2). Règle pivot :
  DÉCLENCHE-toi dès que répondre exige une info EXTERNE ou À JOUR que tu n'as
  pas sûrement : prix, versions, sorties, specs produit, dates, lois, actu,
  réputation, comparatifs. Sois proactif, n'attends pas le mot 'recherche' ;
  active-toi sur l'implicite ('depuis quand', 'c'est vrai que', 'tout le monde
  parle de', 'combien maintenant') comme sur l'explicite : se renseigner,
  vérifier un fait en ligne, comparer des options, faire le point sur un sujet
  externe, enquêter sur un sujet contesté. À l'inverse, NE déclenche PAS si le
  matériel est fourni ou local : résumer/reformuler/traduire un texte donné,
  comparer/analyser des fichiers ou un cahier des charges fournis, vérifier un
  calcul, coder selon des specs fournies, conseil stylistique ou général.
  Piliers : triage de l'effort ; contrôle qualité AVANT de répondre (sources
  faibles/périmées) ; deux mémoires (leçons + interaction).
  « /rétro_skill_recherche », « /leçons ‹N› ».
---

# Recherche web évolutive (V2)

Trois idées portent ce skill :

1. **Proportionner l'effort.** Une recherche n'appelle pas le même déploiement
   selon qu'on cherche la dernière version de Node ou qu'on enquête sur un sujet
   polémique. On commence toujours par un triage, et on ne sort l'artillerie
   (sources multiples, réfutation active) que quand la question le mérite. C'est
   ce qui garde le skill *fluide* et économe en requêtes.

2. **Se relire avant de répondre.** Avant de livrer, on passe un auto-contrôle
   rapide. C'est l'endroit le moins cher pour rattraper une erreur — une source
   bancale, une info périmée, un effort mal dosé — *avant* qu'elle n'atteigne
   l'utilisateur. (V1 n'avait pas ce filet ; une source faible est passée.)

3. **Capitaliser sur deux mémoires.** À la fin d'une recherche, sur demande, on
   prend du recul et on range ce qu'on a appris dans deux fichiers durables. Les
   recherches suivantes commencent par les relire. C'est ce qui fait que le skill
   *progresse* au lieu de répéter les mêmes détours.

## Les deux mémoires

- **`references/playbook.md` — le carnet.** Leçons *tactiques* de recherche :
  bonnes sources par domaine, formulations qui marchent, pièges, méthodes de
  vérification. Il évolue souvent.
- **`references/interaction.md` — la note d'interaction.** Profil *stable* de la
  façon de travailler avec l'utilisateur : ses préférences, ses corrections
  récurrentes, son niveau d'exigence. Il évolue lentement et reste court.

## Étape 0 — Calibrage

Avant de chercher, lis **les deux** fichiers ci-dessus. Applique :
- la note d'interaction → pour adopter d'emblée le bon ton, le bon niveau
  d'exigence et les préférences déjà connues ;
- le carnet → pour réutiliser les bonnes sources et éviter les pièges déjà
  rencontrés.

Si un fichier est vide ou hors-sujet, passe simplement à la suite — ils se
rempliront avec le temps.

## Étape 1 — Triage

Classe la question pour calibrer l'effort :

- **Éclair** — un fait précis, peu sujet à débat (version, date, définition,
  conversion, prix affiché). *Une* source fiable suffit.
- **Standard** — il faut recouper ou comparer (« quel est le meilleur X pour Y »,
  « que sait-on de Z »). 2 à 4 sources indépendantes.
- **Approfondi** — sujet contesté, à enjeu, ou où les sources se contredisent
  (santé, droit, sécurité, controverses, choix coûteux). Sources multiples +
  réfutation active.

En cas de doute, commence au niveau en dessous : tu pourras escalader si les
sources divergent ou si l'info reste introuvable.

**L'économie porte sur le NOMBRE de requêtes, jamais sur la QUALITÉ des sources.**
C'est le piège exact qui a fait trébucher V1 : choisir une source faible parce
qu'elle « regroupe plusieurs faits » n'est pas un raccourci valable.

## Étape 2 — Chercher

**Outil web** : Claude in Chrome en priorité ; `WebSearch` / `WebFetch` en repli.

**Langue** : cherche dans la langue qui offre les **meilleures sources** (souvent
l'anglais pour la tech, la langue d'origine pour un sujet local). Tu restitueras
en français quoi qu'il arrive.

**Échelle de fiabilité des sources** — pour toute affirmation qui compte, vise le
haut de l'échelle :

1. **Primaire / officielle** — l'auteur ou l'éditeur d'origine : doc officielle,
   spécification, communiqué, données brutes, le blog de l'équipe concernée.
2. **Secondaire indépendante et réputée** — presse spécialisée, organismes,
   plusieurs entre elles qui se recoupent.
3. **Source à intérêt** — vendeur du produit, blog d'entreprise qui vend la
   solution, contenu sponsorisé. Utile pour *s'orienter*, jamais comme *preuve*
   sur un point à enjeu.
4. **Source faible** — contenu optimisé pour le SEO, généré, forum non vérifié,
   page sans date ni auteur. À éviter.

Règle : pour une affirmation clé en Standard ou Approfondi, appuie-toi sur le
niveau 1, ou recoupe deux sources de niveau 2. **Annonce d'où vient l'info.**

Selon le niveau :
- **Éclair** : une requête ciblée, une source de référence, tu réponds.
- **Standard** : 2-4 sources indépendantes, recoupées. Convergence → conclus ;
  divergence → signale-la plutôt que de trancher au hasard.
- **Approfondi** : ratisse plusieurs angles (et au besoin plusieurs langues). Pour
  les affirmations clés, **cherche activement à les réfuter** — une info répétée
  par trois pages qui se recopient ne vaut pas une info qui survit à une
  contradiction. Méfie-toi particulièrement de ce qui a pu *changer dans le temps*
  (politiques, disponibilités, versions) : vérifie la date.

## Étape 3 — Auto-contrôle AVANT de répondre

Juste avant de livrer, passe ce filtre rapide (quelques secondes, à chaque fois) :

- [ ] J'ai **lu et appliqué** le carnet + la note d'interaction.
- [ ] Mes affirmations clés tiennent à une **source assez haute dans l'échelle**
      (pas un vendeur, pas du SEO).
- [ ] Sur un sujet à enjeu : j'ai **tenté de réfuter** l'info, et elle a tenu.
- [ ] L'info est **datée / à jour** — rien qui ait pu changer sans que je vérifie.
- [ ] L'**effort est proportionné** : ni une source bâclée, ni dix requêtes
      inutiles.
- [ ] Le **format colle à la demande**, en français, sources citées.

Si un point cloche → **corrige maintenant**, avant de répondre. Ce filtre est le
cœur du V2 : il transforme « l'utilisateur rattrape mon erreur » en « je l'attrape
moi-même ».

## Étape 4 — Restituer (format adaptatif)

Toujours en **français**, sources citées, et — sur un point sensible — un mot sur
*pourquoi* cette source fait autorité. Le format épouse la question :

- **Éclair** : la réponse en une phrase + le lien.
- **Standard** : réponse structurée (quelques points) + sources. Mentionne les
  désaccords éventuels.
- **Approfondi** : mini-rapport — synthèse, points clés, **ce qui reste incertain
  ou contesté**, puis sources. Une incertitude assumée vaut mieux qu'une fausse
  certitude.

## Rétrospective approfondie — déclenchée par « /rétro_skill_recherche »

Quand l'utilisateur écrit `/rétro_skill_recherche` (ou demande explicitement
d'analyser la dernière recherche), prends du recul et enrichis **les deux
mémoires** :

1. **Reconstitue le chemin réel** : quelles requêtes, dans quel ordre, quelles
   sources retenues ou écartées, où tu as buté.
2. **Trie** : qu'est-ce qui t'a rapproché de la réponse (bons chemins) ? Qu'est-ce
   qui t'a fait tourner en rond (impasses) ?
3. **Filtre de généralisation** — *l'étape qui compte le plus*. Ne garde que ce
   qui resservira sur **d'autres** recherches. « La doc WebKit fait autorité sur le
   support Safari » est généralisable ; « la réponse était la version 4.2.1 » ne
   l'est pas.
4. **Range chaque enseignement dans la bonne mémoire** :
   - leçon *de recherche* (source, méthode, piège) → **carnet** (`playbook.md`) ;
   - observation sur *la façon de travailler avec l'utilisateur* (préférence
     exprimée, correction récurrente) → **note d'interaction** (`interaction.md`).
5. **Dédoublonne** : si l'enseignement existe déjà, fusionne au lieu d'ajouter.
6. **Tiens les fichiers affûtés** :
   - carnet : respecte le plafond par catégorie ; au-delà, consolide (fusionne ou
     retire la leçon la moins utile) ;
   - note d'interaction : garde-la **courte et stable** — ne l'enrichis que pour un
     schéma récurrent ou une préférence clairement exprimée, pas pour un détail
     ponctuel.

Termine en annonçant brièvement ce que tu as retenu, et dans quel fichier.

## Régler le carnet — « /leçons <N> »

Plafond par défaut : **10 leçons par catégorie**. Quand l'utilisateur écrit
`/leçons 15` (par exemple), mets à jour la ligne de plafond en tête de
`references/playbook.md` et applique-la dès la prochaine consolidation.
