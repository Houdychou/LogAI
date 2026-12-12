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
- Commit : à compléter