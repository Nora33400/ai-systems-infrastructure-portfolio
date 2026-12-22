# AIONE Core — Iteration 01

**État : prototype local testé, non certifié.** Python 3.10+ recommandé ; bibliothèque standard uniquement. Testé avec Python 3.13.5. Le prototype est indépendant des dépôts existants et ne les modifie pas.

## Objectif P0
Hypothèse : une personne coordonnant plusieurs projets AIONE a besoin de savoir quelles preuves manquent, pourquoi une étape est bloquée et ce qui a changé entre deux versions. Le registre ne valide jamais automatiquement une affirmation technique. Le besoin réel et les alternatives (gestionnaire de tâches, registre documentaire, outil de gouvernance) restent à comparer auprès d'utilisateurs. Les notes AIONE P0/P1/P2, le plan d'intégration produit et le portfolio TimeWarp ont motivé ce choix.

## Lancer (PowerShell ou terminal, après extraction)

```powershell
python -m unittest -v
python aione_core.py demo
python aione_core.py register aione-core "AIONE Core"
python aione_core.py report aione-core
```

La démonstration utilise une base en mémoire et des preuves entièrement fictives. Le registre réel démarre avec les 15 critères non vérifiés. Les autres commandes créent ou modifient une base SQLite locale (`--db` avant la sous-commande pour choisir le fichier). Ne pas utiliser une base existante importante pour les essais.

### Exemple de saisie (démonstration, ne pas traiter comme validation réelle)

```powershell
python aione_core.py --db essai.sqlite3 register demo "Projet fictif"
python aione_core.py --db essai.sqlite3 evidence demo P0.need "fixture-01" "Exemple synthétique"
python aione_core.py --db essai.sqlite3 decide demo P0.need accepted "Operateur demo" "Decision fictive" --evidence-id 1
python aione_core.py --db essai.sqlite3 report demo
python aione_core.py --db essai.sqlite3 revise demo "Contexte modifie"
python aione_core.py --db essai.sqlite3 history demo
```

Adapter l'identifiant de preuve à la valeur retournée. Le champ SHA-256 facultatif est une empreinte déclarée, pas un calcul automatique du fichier ni une vérification d'authenticité. Les sources sont des références textuelles, jamais ouvertes automatiquement.

## Contrat logique

P0_REVIEW → P1_REVIEW → P2_PREPARATION → P2_FEEDBACK_PENDING → ITERATION_RECORDED. Les cinq décisions P0 acceptées ouvrent la revue P1, les cinq P1 ouvrent la préparation P2, les quatre premiers critères P2 permettent d'enregistrer un retour, le cinquième clôt le cycle documentaire. Ces états n'autorisent aucune exécution, publication, dépense ou contractualisation. Un rejet rétablit le blocage correspondant. Une révision explicite invalide tous les acquis courants, tout en conservant l'historique. Les décisions ultérieures peuvent être documentées en avance, mais ne permettent pas de contourner le calcul des étapes. Si les hypothèses changent, créer une révision avant de réévaluer les étapes suivantes.

## Limites et sécurité

- Confiance dans l'opérateur local et les permissions du système de fichiers. Le nom de l'examinateur est une déclaration, pas une identité authentifiée ; aucune indépendance de revue n'est automatiquement démontrée.
- SQLite non chiffré, journal logique non inviolable, absence de signature, de protections anti-rollback et de gestion de secrets. Ne stocker aucune donnée sensible. Le prototype n'est pas un système multi-utilisateur.
- Aucun client réseau, moteur de commandes externes ou agent autonome. L'application n'établit pas à elle seule une isolation réseau de l'OS.
- L'intégration TileMindFS, NOX, EXONET, TimeMindFS, OMNI-T et FractalOS est une cible architecturale ; seules les règles locales de registre, de révision et de passage sont implémentées ici.
- Les tests vérifient des règles sur données synthétiques ; pas d'audit indépendant, ni de test de charge, de concurrence avancée ou de sécurité OS.

## Prochaine itération

P0 : confirmer le besoin, comparer les solutions, inventorier les modules existants, formaliser les menaces et critères. P1 : ajouter une interface d'import de preuves contrôlée, une liaison TileMindFS par empreinte vérifiée, une identité locale authentifiée et un historique protégé. P2 : démonstration sur cas autorisé, mesure de l'utilité et revue humaine ; aucune offre payante ni engagement sans autorisations applicables.

## Fichiers
- `aione_core.py` : registre et CLI.
- `test_aione_core.py` : 18 tests unitaires.
- `TEST_RESULTS.txt` : sortie réelle des tests.
- `DEMO_SYNTHETIC.json` : résultat de démonstration.
