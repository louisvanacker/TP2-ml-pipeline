# Réponses aux questions

1. **Quelle différence entre CI et CD ?**
   La CI (Intégration Continue) automatise les étapes de vérification du code : tests,
   entraînement, évaluation. Elle s'assure que chaque modification ne casse pas le projet.
   Le CD (Déploiement Continu) va plus loin : si la CI passe, le modèle validé est
   automatiquement déployé en production sans intervention manuelle.

2. **Quel est le rôle d'un trigger ?**
   Un trigger est un déclencheur qui lance automatiquement la pipeline suite à un événement
   précis : un push sur GitHub, une modification de fichier, un schedule (ex: chaque nuit),
   ou un seuil de performance franchi. Il évite de lancer manuellement la pipeline.

3. **Pourquoi utiliser un fichier YAML pour décrire une pipeline ?**
   Le YAML est lisible par les humains et par les machines. Il permet de décrire les étapes
   de façon déclarative, de versionner la pipeline dans Git comme du code, et de la
   partager facilement entre développeurs ou outils (GitHub Actions, Azure DevOps, etc.).

4. **Quels avantages apporte l'automatisation dans un projet ML ?**
   Elle garantit la reproductibilité (même résultat à chaque exécution), détecte rapidement
   les régressions de performance, réduit les erreurs humaines, et accélère le cycle
   entraînement → validation → déploiement.

5. **Pourquoi est-il risqué de déployer un modèle sans étape de validation ?**
   Un modèle moins performant que le précédent pourrait être mis en production sans qu'on
   s'en aperçoive, entraînant de mauvaises prédictions pour les utilisateurs finaux.
   La validation automatique avec un seuil minimal est le filet de sécurité qui empêche
   ce scénario.
