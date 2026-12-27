# Portfolio Web · Raphaël Niffoi

Site statique pour GitHub Pages, sans cookies, sans API privée et sans dépendances externes.

## Pages

- `index.html` : accueil professionnel
- `projects.html` : catalogue R&D et slides accessibles
- `competences.html` : estimation IA non certifiante des compétences et expériences déclarées
- `evidence.html` : matrice des preuves et recherche
- `research.html` : méthode R&D et transparence sur l'assistance IA

## Sources et limites

La page de compétences s'appuie sur le référentiel [COMPETENCE_CARTOGRAPHIE_2026.md](../COMPETENCE_CARTOGRAPHIE_2026.md), et garde les autoévaluations déclarées distinctes des niveaux contextualisés.\n\nLe catalogue est alimenté par l'instantané `data.js`, basé sur `EVIDENCE_MATRIX.md` au moment de la publication. La provenance et l'assistance IA sont documentées dans `AUTHORSHIP_AND_AI_ASSISTANCE.md`. P4 est un niveau de preuve technique, pas un certificat professionnel. Le score de compétence de 1 à 5 est une estimation éditoriale contextualisée, pas un diplôme ou une qualification réglementée.

## Activation GitHub Pages

Le workflow `.github/workflows/portfolio-pages.yml` publie le contenu de `site/` depuis `main`. Configurer **Settings → Pages → Build and deployment → Source = GitHub Actions**. La fusion d'une PR peut déclencher le déploiement si GitHub Pages est activé.

## Checklist

- Lien navigation et pages internes
- Affichage mobile (375 px) et grand écran
- Navigation clavier et technologies d'assistance
- Limites et sources de chaque réalisation
- Aucun secret, donnée privée, trace de santé ou dépôt privé

Prompt Copilot complet : [COPILOT_PORTFOLIO_PROMPT.md](../COPILOT_PORTFOLIO_PROMPT.md).
