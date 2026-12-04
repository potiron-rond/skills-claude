# Skills de recherche pour Claude

Skills pour [Claude Code](https://claude.com/claude-code) (et Claude.ai), en français,
qui donnent à Claude une méthode de recherche proportionnée et fiable.

| Skill | Rôle |
|---|---|
| [`recherche-web-evolutive-v2`](recherche-web-evolutive-v2/SKILL.md) | Recherche internet : triage de l'effort (Éclair / Standard / Approfondi), échelle de fiabilité des sources de 1 à 4, auto-contrôle avant de répondre, et un carnet de leçons ([`playbook.md`](recherche-web-evolutive-v2/references/playbook.md)) qui s'enrichit à chaque recherche. |
| [`recherche-kiwix`](recherche-kiwix/SKILL.md) | Recherche hors ligne dans des fichiers `.zim` servis par [Kiwix](https://kiwix.org) (Wikipédia, etc.) pour le savoir stable, avant d'aller sur le web. Démarre `kiwix-serve` tout seul. |
| [`recherche-web-evolutive`](recherche-web-evolutive/SKILL.md) | Première version, conservée pour l'historique. |

Le skill web s'appuie aussi sur un « second cerveau » personnel (un coffre de notes
Markdown décrit par un `AGENTS.md`). Sans ce coffre, les étapes qui le concernent
sont simplement sautées : le skill fonctionne seul.

## Installation

Copier le dossier du skill voulu dans `~/.claude/skills/` (Claude Code), ou importer
le paquet `recherche-web-evolutive-v2.skill` dans Claude.ai.

Pour `recherche-kiwix` : Python 3, [kiwix-tools](https://download.kiwix.org/release/kiwix-tools/)
et au moins un fichier `.zim`. Indiquer leurs emplacements dans
`recherche-kiwix/scripts/config.json`. Le script est écrit pour Windows.

## Évolution

L'historique Git montre comment les skills évoluent à l'usage : chaque leçon ajoutée
au playbook est un commit daté.
