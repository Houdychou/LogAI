# LogAI

## Présentation

LogAI est un projet réalisé dans le cadre de ma deuxième année d'études en cybersécurité.

L'objectif est de développer un outil d'analyse de logs de sécurité Windows combinant deux approches :

- Une analyse déterministe basée sur des règles Python.
- Une analyse contextuelle réalisée par un LLM via l'API Groq.

L'application permet de comparer ces deux approches afin d'identifier leurs avantages et leurs limites.

## Fonctionnalités

- Importation de logs Windows au format JSON.
- Analyse des événements 4624 et 4625.
- Comptage des échecs de connexion.
- Comptage des échecs par adresse IP.
- Identification des IP suspectes à partir de cinq échecs de connexion.
- Sélection du modèle d'intelligence artificielle.
- Analyse des comportements potentiellement suspects.
- Présentation des hypothèses et des recommandations.
- Affichage des résultats dans une interface web.
- Gestion des fichiers JSON invalides.

## Technologies utilisées

- Python
- Flask
- HTML / CSS
- JSON
- API Groq
- Python-dotenv
- Git et GitHub

## Modèles d'intelligence artificielle

Trois modèles sont disponibles dans l'application :

- GPT-OSS 120B
- GPT-OSS 20B
- Qwen 3.8 27B

## Installation

Cloner le dépôt GitHub, puis installer les dépendances :

```bash
pip install -r requirements.txt
```

Créer un fichier `.env` à la racine du projet et renseigner une clé API Groq :

```env
GROQ_KEY=votre_cle_api
```

## Lancement

Exécuter la commande suivante :

```bash
python app.py
```

Accéder ensuite à l'application depuis un navigateur :

http://127.0.0.1:5000

## Utilisation

1. Importer un fichier de logs JSON.
2. Sélectionner un modèle d'intelligence artificielle.
3. Cliquer sur « Lancer l'analyse ».
4. Consulter et comparer les résultats du moteur Python et du LLM.

## Tests réalisés

| Test | Résultat |
|---|---|
| Importation de logs fictifs | Réussi |
| Importation de vrais logs Windows | Réussi |
| Comptage des échecs de connexion | Réussi |
| Détection des IP suspectes | Réussi |
| Utilisation des trois modèles | Réussi |
| Importation d'un JSON invalide | Fichier rejeté |

## Sécurité

La clé API est stockée dans une variable d'environnement et ne doit pas être publiée sur GitHub.

Les logs étant transmis à une API externe, il est recommandé d'utiliser uniquement des données fictives ou anonymisées.

L'intelligence artificielle constitue une aide à l'analyse et non une preuve qu'une attaque a eu lieu.

## Limites

- Le seuil de détection est fixé à cinq échecs de connexion.
- Le moteur Python ne prend pas en compte de fenêtre temporelle.
- Les logs Windows doivent être convertis au format JSON avant leur importation.
- Les LLM peuvent produire des erreurs de comptage, des hallucinations ou des conclusions insuffisamment justifiées.
- L'analyse IA dépend de la disponibilité et des limites de l'API Groq.

## Perspectives d'amélioration

- Ajouter de nouvelles règles de détection.
- Intégrer une fenêtre temporelle dans la détection.
- Prendre en charge directement les fichiers EVTX.
- Automatiser l'anonymisation des logs.
- Approfondir la comparaison des modèles d'intelligence artificielle.

## Utilisation de l'intelligence artificielle

Les contributions de l'intelligence artificielle au développement du projet sont documentées dans le fichier `IA.md`.

## État du projet

Prototype fonctionnel testé sur des données fictives et de véritables événements Windows.