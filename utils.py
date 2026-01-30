import string

def clean_text(text):
    """
    Nettoie le texte : conversion en minuscules et suppression de la ponctuation.
    """
    # Conversion en minuscules
    text = text.lower()
    
    # Gestion des apostrophes (spécifique au français)
    text = text.replace("'", " ").replace("’", " ")
    
    # Suppression de la ponctuation
    translator = str.maketrans('', '', string.punctuation)
    text = text.translate(translator)
    
    return text

def get_words(text):
    """
    Découpe le texte nettoyé en une liste de mots.
    """
    cleaned_text = clean_text(text)
    return cleaned_text.split()
