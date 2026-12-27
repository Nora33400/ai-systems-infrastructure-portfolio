# Prompt principal pour GitHub Copilot — Portfolio R&D professionnel

Tu travailles dans le dépôt **Nora33400/ai-systems-infrastructure-portfolio**, sur la branche de travail ou une branche de fonctionnalité dédiée. L'auteur et nom affiché sont **Raphaël Niffoi**. Le portfolio est destiné à montrer une pratique autodidacte de conception de systèmes IA et R&D, avec honnêteté, rigueur et une présentation de qualité professionnelle.

## Mission

Améliore le site GitHub Pages existant dans `site/` (ne le recrée pas à côté) pour obtenir un portfolio **sobre, carré, propre, haut de gamme, responsive, accessible, rapide et entièrement statique**. Priorité : lisibilité, crédibilité, navigation simple, consultation sur iPhone et ordinateur. Utilise HTML, CSS et JavaScript natifs, sans dépendance distante.

Le site comprend des sections :
1. **Accueil** : proposition de valeur claire, accès directs aux réalisations, limites et compétences.
2. **Catalogue R&D** : fiches pour AIONE, FractalOS, MMR, Forge, Flow Recovery, TileMindFS, mémoire/contexte, benchmark IA locale, ordonnanceurs et autres entrées réellement sourcées. Recherche instantanée, filtres, liens explicites.
3. **Slides / projets vedettes** : présentation accessible au clavier avec boutons précédent/suivant, résumé, preuve et limitation par slide, pas de défilement automatique imposé.
4. **Recherche exploratoire** : TimeWarp comme **modèle temporel symbolique**, EXONET/NOX/STASE comme architectures proposées et OMEGA/Quantum Core/interfaces 3D comme exploration ou simulation selon les sources. Aucune affirmation d'effet physique démontré.
5. **Compétences & expériences** : synthèse de l'autodidaxie, expérience déclarée (association Le Nom Lieu : informatique/musique ; primeur ; livraison Sushi Design ; stage mécanique), sans dates inventées.
6. **Preuves** : lien vers `EVIDENCE_MATRIX.md`, `CLAIM_EVIDENCE_MAP.md`, `REPRODUCE.md` et rapports. Utiliser les niveaux P0 à P4 **uniquement comme maturité/preuve de chaque artefact**, jamais comme diplômes.

## Charte de crédibilité

Lis **README.md**, **PORTFOLIO_INDEX.md**, **EVIDENCE_MATRIX.md**, **CLAIM_EVIDENCE_MAP.md**, **AUTHORSHIP_AND_AI_ASSISTANCE.md**, **FINAL_PUBLICATION_AUDIT.md**, **COMPETENCE_CARTOGRAPHIE_2026.md**, ainsi que `site/data.js` avant tout changement. Ne fabrique aucun nombre de tests, diplôme, emploi, certification, titre scientifique ou démonstration. Les projets déjà attestés par code/tests gardent leurs limitations exactes. Les idées discutées mais non publiquement vérifiées doivent porter un marqueur « conceptuel » ou « à documenter » ; ne publie pas de retranscriptions privées sans accord.

Concernant l'estimation des compétences : explicite qu'il s'agit d'une **appréciation non certifiante assistée par IA**, fondée sur des traces de travail et limitée aux projets personnels. Échelle possible :
1/5 découverte ; 2/5 pratique guidée ; 3/5 autonomie sur projets personnels ; 4/5 maîtrise évaluée en contexte de travail ; 5/5 expertise reconnue par des tiers.
Ne revendique pas les niveaux 4/5 ou 5/5 en l'absence de preuves indépendantes. Les contributions IA au code, à la documentation et aux tests doivent rester déclarées. Ne confonds pas direction d'un projet et écriture autonome de chaque ligne de code.

## Design et accessibilité

Conserver/raffiner la palette existante bleu nuit, menthe claire, gris bleuté. Construire une hiérarchie visuelle soignée, cartes carrées arrondies modérément, grille responsive 1/2/3 colonnes, animations sobres réduites selon `prefers-reduced-motion`. Utiliser des éléments HTML sémantiques, contrastes lisibles, liens explicites, styles `:focus-visible`, skip link, titres hiérarchisés, labels d'inputs, navigation clavier et `aria-live` pour les changements de slides / résultats filtrés. Ne pas injecter du HTML venant de GitHub : utiliser `textContent`.

Ne pas introduire de CDN, tracker, cookie, secret, mail personnel, téléphone privé, information de santé, dépôts privés, ou données confidentielles. Respecter la CSP existante. Les ressources et liens doivent être relatifs au dossier `site/` pour fonctionner à l'URL de projet GitHub Pages.

## Conditions d'acceptation

- Les pages `site/index.html`, `site/projects.html`, `site/competences.html`, `site/evidence.html` et `site/research.html` sont reliées entre elles.
- Les filtres du catalogue fonctionnent avec les données de `site/data.js`, sans erreur JavaScript, y compris si la liste est vide.
- Les slides peuvent être parcourues au clic et au clavier ; elles affichent une preuve/une limitation et ne se lancent pas automatiquement.
- Toutes les réalisations présentées comme testées ont une preuve GitHub accessible ; les autres restent marquées comme conceptuelles.
- Les expériences ne comportent aucune date ni responsabilité inventées ; les évaluations 1–5 sont qualifiées, non certifiées.
- Sur viewport 375 px, aucun débordement horizontal non intentionnel.
- Le HTML/CSS/JS ne nécessite pas de compilation ni de service externe ; les pages fonctionnent hors ligne, hors chargement facultatif des dépôts publics.
- Contrôler les chemins locaux, les liens publics, la CSP, les propriétés sémantiques, les scripts, ainsi que l'absence de données personnelles sensibles.
- Exécuter les validateurs disponibles dans le dépôt. Résumer dans le PR : changements, captures si disponibles, tests exécutés, limites restantes.

## Publication

Le workflow `.github/workflows/portfolio-pages.yml` déploie le dossier `site/` lors de changements sur `main`. Préserver le workflow existant et sa permission minimale. Ne pas pousser directement sur `main` ni activer la publication sans instruction explicite ; préparer une pull request pour revue. Après merge, il faut que GitHub **Settings → Pages → Build and deployment → Source = GitHub Actions** soit configuré.

## Méthode d'exécution

1. Auditer l'existant et lister les preuves réellement disponibles.
2. Proposer de petites modifications cohérentes sans supprimer la documentation probante.
3. Implémenter et tester les interactions / l'accessibilité.
4. Vérifier les affirmations et supprimer celles sans source.
5. Livrer un diff lisible, une synthèse des validations et une PR prête à relire.

**Exigence non négociable : présenter un excellent niveau de soin et de transparence, sans auto-certification professionnelle par IA.**

## Identifiants de compétences et entrepreneuriat

Maintenir les 15 identifiants documentés dans `COMPETENCE_CARTOGRAPHIE_2026.md` : `DEV-PY`, `SYS-OS`, `AI-LLM`, `NET-INFRA`, `SEC-CTRL`, `MATH-MOD`, `PHYS-SIM`, `PHI-CRIT`, `MUS-MAO`, `ART-TEXT`, `IDEATION`, `RD-EXP`, `PROJ-ORG`, `COM-ADAPT`, `LEARN-AUTO`. Une compétence possède **un niveau contextualisé, une confiance, une observation et si disponible une preuve**. Conserver la distinction entre autoévaluation historique et estimation IA actuelle, ainsi qu'entre savoir théorique, preuve d'implémentation et expérience salariée/indépendante.

Des démarches d'autoentrepreneuriat ont été **explorées** : ne jamais les présenter comme immatriculation, chiffre d'affaires, statut actif, clientèle ou expérience professionnelle rémunérée, à défaut de justificatifs publics et autorisation expresse. Ne pas publier des détails des conversations privées.
