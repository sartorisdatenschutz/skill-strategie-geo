# Skill Claude Code : stratégie GEO

Construit une stratégie d'acquisition SEO × GEO pour être cité et recommandé dans Google, ChatGPT, Gemini et Perplexity.

Le skill part des offres de l'entreprise et des questions de ses acheteurs, pas du volume de recherche. Il produit une stratégie en 10 étapes, une roadmap de 90 jours et 10 actions prioritaires.

Créé par Timothée Boussardon, consultant SEO et GEO : [organikk.co](https://organikk.co)

## Installation

```bash
git clone https://github.com/timboussardon-sketch/skill-strategie-geo.git
cp -R skill-strategie-geo/strategie-geo ~/.claude/skills/
```

Puis, dans Claude Code : « stratégie GEO pour [site] ».

## Contenu

| Fichier | Rôle |
|---|---|
| `strategie-geo/SKILL.md` | Les 10 étapes, le format du livrable en 13 parties, les règles |
| `strategie-geo/references/` | Univers de requêtes, preuves et entités, mesure, modèles de pages, portefeuilles |
| `strategie-geo/scripts/build_dashboard.py` | Tableau de bord HTML hors ligne à partir des CSV du dossier `data/` |

Tableau de bord :

```bash
python3 strategie-geo/scripts/build_dashboard.py <dossier-projet> "Nom de la marque"
```
