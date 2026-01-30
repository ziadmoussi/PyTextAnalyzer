import os
import sys
from utils import get_words
from analyzer import (
    count_lines, 
    count_words, 
    count_chars, 
    calculate_word_frequency, 
    find_most_frequent
)

def analyze_file(file_path):
    """Effectue l'analyse complète d'un fichier."""
    if not os.path.exists(file_path):
        print(f"❌ Erreur : Le fichier '{file_path}' n'existe pas.")
        return

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"❌ Une erreur est survenue lors de la lecture : {e}")
        return

    # Statistiques de base
    n_lines = count_lines(content)
    n_words = count_words(content)
    n_chars = count_chars(content)

    # Analyse détaillée (mots nettoyés)
    words_list = get_words(content)
    frequency = calculate_word_frequency(words_list)
    top_word, top_count = find_most_frequent(frequency)

    # Affichage des résultats
    print("\n" + "="*40)
    print(f"📊 RAPPORT D'ANALYSE : {os.path.basename(file_path)}")
    print("="*40)
    print(f"📄 Lignes      : {n_lines}")
    print(f"🔤 Mots        : {n_words}")
    print(f"🔠 Caractères  : {n_chars}")
    print("-" * 20)
    
    if top_word:
        print(f"⭐ Mot le plus fréquent : '{top_word}' ({top_count} fois)")
    
    print("\n📈 Top 5 des mots les plus fréquents :")
    # Trier par fréquence décroissante
    sorted_words = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    for word, count in sorted_words[:5]:
        print(f" - {word.ljust(15)} : {count}")
    
    print("="*40 + "\n")

def main():
    # Permettre de passer un fichier en argument
    if len(sys.argv) > 1:
        file_to_analyze = sys.argv[1]
    else:
        # Fichier par défaut
        file_to_analyze = "sample.txt"
        
    analyze_file(file_to_analyze)

if __name__ == "__main__":
    main()
