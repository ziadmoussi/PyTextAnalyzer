# 📝 Analyseur de Texte Automatique

Ce projet est un outil simple et puissant écrit en **Python** pour analyser le contenu de fichiers texte (`.txt`). 

Il a été conçu pour être à la fois pédagogique (pour apprendre les bases de Python) et fonctionnel.

## 🚀 Fonctionnalités
- 📄 **Comptage des lignes** : nombre total de lignes dans le fichier.
- 🔤 **Comptage des mots** : nombre total de mots (bruts).
- 🔠 **Comptage des caractères** : longueur totale du texte.
- ⭐ **Mot le plus fréquent** : identification du mot qui apparaît le plus souvent.
- 📈 **Top 5 des fréquences** : affichage des 5 mots les plus utilisés après nettoyage.

## 📂 Structure du Projet
Le code est divisé en plusieurs fichiers pour une meilleure organisation :
- `main.py` : Point d'entrée du programme. Gère l'interface CLI et la lecture des fichiers.
- `utils.py` : Fonctions de nettoyage (minuscules, suppression ponctuation, gestion des apostrophes).
- `analyzer.py` : Cœur algorithmique (calculs statistiques et fréquences).
- `sample.txt` : Fichier d'exemple pour tester l'outil.

## 🛠️ Installation et Utilisation
1. Assurez-vous d'avoir Python installé.
2. Placez vos fichiers `.txt` dans le dossier du projet.
3. Lancez l'analyse depuis votre terminal :
   ```powershell
   python main.py votre_fichier.txt
   ```
   *(Si aucun fichier n'est spécifié, le programme analysera `sample.txt` par défaut)*.

## 🧠 Concepts Python Abordés
- **Lecture de fichiers** (`with open(...)`)
- **Manipulation de chaînes** (`string.punctuation`, `translate`)
- **Structures de données** (Listes, Dictionnaires)
- **Logique algorithmique** (Boucles, tris de dictionnaires)
- **Modularité** (Importation de fonctions entre fichiers)
