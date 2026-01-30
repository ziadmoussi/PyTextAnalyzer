def count_lines(content):
    """Compte le nombre de lignes dans le contenu."""
    if not content:
        return 0
    return len(content.splitlines())

def count_words(content):
    """Compte le nombre de mots dans le contenu brut."""
    return len(content.split())

def count_chars(content):
    """Compte le nombre total de caractères (incluant les espaces)."""
    return len(content)

def calculate_word_frequency(words):
    """
    Calcule la fréquence de chaque mot.
    Retourne un dictionnaire {mot: occurrence}.
    """
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency

def find_most_frequent(frequency_dict):
    """Trouve le mot le plus fréquent dans le dictionnaire de fréquences."""
    if not frequency_dict:
        return None, 0
    
    # Trouver le mot avec la valeur maximale
    most_frequent = max(frequency_dict, key=frequency_dict.get)
    return most_frequent, frequency_dict[most_frequent]
