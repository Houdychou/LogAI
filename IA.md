# Utilisation de l'intelligence artificielle

## 02/12 · ChatGPT · Rédaction du README

- Demande : Rédiger un README pour le projet LogAI.
- Gardé : La présentation, les objectifs et les technologies envisagées.
- Corrigé : Aucune correction.
- Rejeté : Aucun élément.
- Commit : db1fa11

## 10/12 · ChatGPT · Détection des IP suspectes

- Demande : Accompagnement dans la création d'une règle de
détection des adresses IP suspectes.
- Gardé : Le principe de détection par seuil de 5 échecs
de connexion.
- Corrigé : Remplacement de > par >= et passage du
dictionnaire en paramètre pour éviter une dépendance
à une variable globale.
- Rejeté : Aucun élément.
- Commit : 40ee400

### 12/12 · ChatGPT · Intégration du modèle GPT-OSS 120B via Groq

- Demande : Aide pour intégrer un modèle d'intelligence artificielle via l'API Groq et lui transmettre les logs au format JSON.
- Gardé : La structure de l'appel API, la séparation des rôles `system` et `user`, ainsi que les instructions d'analyse des logs.
- Corrigé : La syntaxe du paramètre `model`.
- Rejeté : rien
- Commit : e86b82d

## 13/12 · IA · Création de l'interface Flask

- Demande : Créer une interface web permettant d'importer des logs JSON, de sélectionner un modèle et d'afficher les résultats.
- Gardé : L'interface Flask, la sélection des modèles et la séparation des résultats Python et LLM.
- Corrigé : Simplification du code, de la validation des données et de la gestion des erreurs.
- Rejeté : Les fonctions et les éléments jugés inutiles ou trop complexes.
- Commit : À compléter.

## 13/12 · ChatGPT · Exportation des logs Windows

- Demande : Obtenir de véritables logs Windows au format JSON pour tester l'application.
- Gardé : La commande PowerShell permettant d'extraire les événements 4624 et 4625.
- Corrigé : Remplacement du paramètre AsArray, incompatible avec ma version de PowerShell.
- Rejeté : Aucun élément.
- Commit : Aucun si la commande n'a pas été ajoutée au dépôt.

## 14/12 · ChatGPT · Tests de l'application

- Demande : Accompagnement dans les tests fonctionnels et la comparaison des trois modèles.
- Gardé : Le protocole de test sur les logs fictifs et le test d'un fichier JSON invalide.
- Corrigé : Aucune modification du code pendant ces tests.
- Rejeté : Aucun élément.
- Commit : Aucun, tests manuels.

## 14/12 · ChatGPT · Mise à jour du README

- Demande : Actualiser la documentation du projet.
- Gardé : La présentation des fonctionnalités, les instructions d'installation, les résultats des tests et les limites.
- Corrigé : À compléter selon les modifications effectuées.
- Rejeté : Aucun élément.
- Commit : À compléter.

## 14/12 · ChatGPT · Rédaction du rapport

- Demande : Aide à la rédaction du rapport de projet en reprenant la structure de mes précédents rapports.
- Gardé : La structure et les explications correspondant au développement de LogAI.
- Corrigé : À compléter après relecture.
- Rejeté : À compléter après relecture.
- Commit : Aucun si le rapport n'est pas ajouté au dépôt.