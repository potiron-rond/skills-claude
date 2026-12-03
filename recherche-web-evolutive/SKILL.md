---
name: recherche-web-evolutive
description: >-
  Méthode de recherche internet adaptative et auto-apprenante. À utiliser dès
  qu'une tâche demande de chercher des informations en ligne — vérification
  factuelle rapide, comparaison multi-sources, ou investigation approfondie sur
  un sujet contesté. Déclenche ce skill chaque fois que l'utilisateur veut
  « chercher », « se renseigner », « vérifier », « trouver », « comparer »,
  « enquêter », « faire le point sur », suivre une actualité, ou pose une
  question dont la réponse exige des informations récentes ou externes (prix,
  versions, specs, avis, faits, événements). Un triage calibre l'effort à la
  question pour ne pas surcharger les recherches simples ; une vérification
  adversariale protège les sujets à enjeu ; un carnet de leçons s'enrichit au
  fil du temps. Reconnaît aussi « /rétro_skill_recherche » (analyser la
  dernière recherche pour en tirer des leçons) et « /leçons <N> » (régler le
  nombre de leçons gardées par catégorie).
---

# Recherche web évolutive

Deux idées portent ce skill :

1. **Proportionner l'effort.** Une recherche n'appelle pas le même déploiement
   selon qu'on cherche la dernière version de Node ou qu'on enquête sur un sujet
   polémique. On commence donc toujours par un triage, et on ne sort l'artillerie
   (sources multiples, vérification adversariale) que quand la question le mérite.
   C'est ce qui garde le skill *fluide* et économe en requêtes.

2. **Capitaliser.** À la fin d'une recherche, sur demande, on prend du recul sur
   le chemin parcouru — ce qui a fait avancer, ce qui a fait perdre du temps — et
   on en tire des leçons généralisables rangées dans un carnet
   (`references/playbook.md`). Les recherches suivantes commencent en consultant ce
   carnet. C'est ce qui fait que le skill *progresse* au lieu de répéter les mêmes
   détours.

## Étape 0 — Consulter le carnet

Avant de chercher, lis `references/playbook.md`. Il contient les leçons accumulées
lors de recherches passées (bonnes sources par domaine, formulations qui marchent,
pièges à éviter). Applique ce qui est pertinent pour la question du moment. Si le
carnet est vide ou hors-sujet, passe simplement à la suite — il se remplira avec le
temps.

## Étape 1 — Triage

Classe la question pour calibrer l'effort :

- **Éclair** — un fait précis, peu sujet à débat (version, date, définition,
  conversion, prix affiché). *Une* source fiable suffit.
- **Standard** — il faut recouper ou comparer (« quel est le meilleur X pour Y »,
  « que sait-on de Z »). 2 à 4 sources d'origines différentes.
- **Approfondi** — sujet contesté, à enjeu, ou où les sources se contredisent
  (santé, droit, controverses, choix coûteux). Sources multiples + vérification
  active.

En cas de doute, commence au niveau en dessous : tu pourras toujours escalader si
les sources divergent ou si l'info reste introuvable. Mieux vaut une requête de
trop par prudence que dix par réflexe.

## Étape 2 — Chercher

**Outil web** : Claude in Chrome en priorité ; `WebSearch` / `WebFetch` en repli.

**Langue** : cherche dans la langue qui offre les **meilleures sources** (souvent
l'anglais pour la tech, la langue d'origine pour un sujet local ou régional). Tu
restitueras en français quoi qu'il arrive.

Selon le niveau :

- **Éclair** : une requête ciblée, une source de référence, tu réponds.
- **Standard** : 2-4 sources indépendantes. Recoupe-les. Si elles convergent,
  conclus ; si elles divergent, signale le désaccord plutôt que de trancher au
  hasard.
- **Approfondi** : ratisse plusieurs angles (et au besoin plusieurs langues). Pour
  les affirmations clés, **cherche activement à les réfuter** — une info répétée par
  trois pages qui se recopient ne vaut pas une info qui survit à une contradiction.
  Garde la trace des sources au fil de l'eau.

## Étape 3 — Restituer (format adaptatif)

Toujours en **français**, sources citées. Le format épouse la question :

- **Éclair** : la réponse en une phrase + le lien.
- **Standard** : réponse structurée (quelques points) + les sources. Mentionne les
  désaccords éventuels.
- **Approfondi** : mini-rapport — synthèse, points clés, **ce qui reste incertain
  ou contesté**, puis sources. Une incertitude assumée vaut mieux qu'une fausse
  certitude.

## Évaluer une source (rapidement)

Quelques réflexes, sans en faire une thèse : privilégie l'autorité (source primaire,
officielle, spécialisée), la fraîcheur (date de publication ou de mise à jour) et le
recoupement. Méfie-toi d'une source unique, du contenu sponsorisé ou manifestement
optimisé pour le référencement, et des chiffres sans origine traçable.

## Rétrospective — déclenchée par « /rétro_skill_recherche »

Quand l'utilisateur écrit `/rétro_skill_recherche` (ou demande explicitement
d'analyser la dernière recherche pour en apprendre), prends du recul sur la
recherche qui vient d'avoir lieu :

1. **Reconstitue le chemin réel** : quelles requêtes, dans quel ordre, quelles
   sources retenues ou écartées, où tu as buté.
2. **Trie** : qu'est-ce qui t'a rapproché de la réponse (bons chemins) ? Qu'est-ce
   qui t'a fait tourner en rond (impasses) ?
3. **Filtre de généralisation** — *l'étape qui compte le plus*. Ne garde que ce qui
   resservira sur **d'autres** recherches. « La doc officielle de Stripe est
   excellente pour les questions d'API de paiement » est généralisable ; « la
   réponse était la version 4.2.1 » ne l'est pas. Une leçon trop spécifique pollue
   le carnet sans jamais resservir.
4. **Dédoublonne** : si la leçon existe déjà (même formulée autrement), fusionne au
   lieu d'ajouter.
5. **Range** la leçon dans `references/playbook.md`, sous la bonne catégorie, en une
   ou deux lignes nettes.
6. **Respecte le plafond** (voir ci-dessous) : si une catégorie le dépasse,
   consolide — fusionne deux leçons proches, ou retire la moins utile. Le carnet doit
   rester un outil affûté, pas un journal qui gonfle.

Termine en annonçant brièvement à l'utilisateur ce que tu as retenu (ou pourquoi tu
n'as rien retenu, si la recherche n'a rien appris de neuf).

## Régler le carnet — « /leçons <N> »

Plafond par défaut : **10 leçons par catégorie**. Quand l'utilisateur écrit
`/leçons 15` (par exemple), mets à jour la ligne de plafond en tête de
`references/playbook.md` avec la nouvelle valeur, et applique-la dès la prochaine
consolidation. Ce réglage permet d'ajuster la taille du carnet à l'usage réel.
