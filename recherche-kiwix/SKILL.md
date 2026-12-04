---
name: recherche-kiwix
description: >-
  Recherche dans les sources hors ligne de potiron rond servies par Kiwix (fichiers
  .zim : Wikipédia FR aujourd'hui, d'autres demain). Sert le SAVOIR STABLE :
  définitions, notions, histoire, sciences, techniques établies, biographies,
  géographie, œuvres. Appelé par recherche-web-evolutive-v2 avant le web pour
  ce type de question ; à utiliser aussi directement quand potiron rond demande de
  chercher « dans Kiwix », « dans Wikipédia hors ligne » ou « dans mes ZIM ».
  NE PAS utiliser pour le savoir mouvant (prix, actualité, versions,
  disponibilités, lois récentes, réputation actuelle) : les ZIM sont des
  instantanés datés.
---

# Recherche Kiwix (sources hors ligne)

Un outil, pas une politique de recherche : ce skill trouve et lit des articles dans
les ZIM locaux. Qui l'appelle (le skill web, ou potiron rond directement) décide du
reste : triage, coffre, fiabilité, restitution.

## L'outil

Tout passe par un seul script, qui **démarre le serveur tout seul** s'il le faut
(kiwix-serve sur `127.0.0.1:8090`, invisible, aucune action de potiron rond) :

```
python "<dossier de ce skill>/scripts/kiwix.py" <commande>
```

(Le dossier de ce skill est celui qui contient ce `SKILL.md`.)

| Commande | Usage |
|---|---|
| `sources` | Liste des sources disponibles, avec leur date (= date de l'instantané). |
| `search "requête" [-b SOURCE] [-n 8]` | Plein texte : titres, chemins, extraits. Sans `-b`, cherche dans toutes les sources. |
| `suggest "titre" [-b SOURCE]` | Titres approchants, pour viser un article précis. |
| `read SOURCE "Titre"` ou `read /content/…` | L'article en texte (titres en Markdown). |
| `read … --toc` | Seulement le plan de l'article. |
| `read … --section "mot"` | Une seule section (et ses sous-sections). |
| `read … --max N` | Longueur maximale (12 000 caractères par défaut). |
| `status`, `restart`, `stop` | Entretien du serveur. |

`SOURCE` accepte un nom partiel (`wikipedia` suffit).

## Méthode

1. **Viser.** Un sujet nommé (personne, lieu, notion) → `suggest` puis `read`. Une
   question floue ou transversale → `search` avec 2 à 4 mots-clés, dans la langue de
   la source (Wikipédia FR : en français).
2. **Lire économe.** Article long → `--toc` d'abord, puis `--section` sur ce qui
   répond. Ne pas aspirer 12 000 caractères pour une date.
3. **Recouper dans Kiwix.** Si la réponse tient à un seul passage ambigu, lire un
   deuxième article lié (autre angle, article de détail).
4. **Juger si Kiwix suffit.** Rends à l'appelant un verdict explicite :
   - **suffisant** : la réponse est claire, sourcée par l'article, et le sujet ne
     bouge pas depuis la date de l'instantané ;
   - **partiel** : il manque un point précis (dire lequel) → le web complète ce
     point seulement ;
   - **insuffisant** : rien de pertinent, article trop vague, contradictions, ou
     sujet qui a pu évoluer depuis la date de l'instantané → web.

## Fiabilité et citation

- Wikipédia = **niveau 2** de l'échelle du skill web (secondaire réputée), pas une
  source primaire. Sur un point à enjeu, l'appelant peut avoir besoin d'une source
  de niveau 1 sur le web.
- Cite : titre de l'article, source et **date de l'instantané** (donnée par
  `sources`), par ex. *« Tour Eiffel », Wikipédia FR hors ligne (instantané
  2026-05-18)*. Cette date sert de `date_info` pour une ingestion dans le coffre.
- Les images du ZIM « maxi » sont des miniatures ; ne pas compter dessus.

## Ajouter une source

potiron rond dépose un fichier `.zim` n'importe où sous `T:\wiki\Data` : il est servi au
prochain appel, le script relance le serveur tout seul. Les dossiers surveillés se
règlent dans `scripts/config.json` (`zim_dirs`). Un dossier accentué est contourné
par une jonction dans `T:\wiki\kiwix-tools\liens-zim` ; un **nom de fichier**
accentué ne l'est pas (le script demande de le renommer).

## Pannes

- `kiwix-serve.exe introuvable` : la lettre du disque est cherchée automatiquement
  sur tous les lecteurs ; sinon corriger `scripts/config.json`.
- Le serveur ne démarre pas : lire `scripts/kiwix-serve.log`.
- `HTTP 404` sur `read` : titre inexact → `suggest`.
- Kiwix indisponible : le dire en une ligne à l'appelant, qui passe au web.
