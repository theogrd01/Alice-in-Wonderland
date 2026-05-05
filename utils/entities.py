import spacy
from get_book_text import get_book_text

try:
    nlp = spacy.load("en_core_web_lg")
except Exception as e:
    raise RuntimeError(f"Impossible de charger le modèle spaCy : {e}")


def model_spacy(text):
    if not text or not text.strip():
        raise ValueError("Le texte fourni à spaCy est vide.")

    characters = []
    locations = []

    seen_characters = set()
    seen_locations = set()

    banned_words = [
        "ebook",
        "gutenberg",
        "project gutenberg",
        "project gutenberg license",
        "license",
        "release",
        "contents",
        "table of contents",
        "illustrations",
        "illustration",
        "produced by",
        "credits",
        "credit",
        "editor",
        "editors",
        "transcriber",
        "transcriber's note",
        "note",
        "notes",
        "preface",
        "introduction",
        "prologue",
        "epilogue",
        "latitude",
        "longitude",
        "said",
        "mystery",
        "adventures"
    ]

    roman_numerals = {
        "i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x",
        "xi", "xii", "xiii", "xiv", "xv", "xvi", "xvii", "xviii", "xix", "xx"
    }

    taille_morceau = 500000

    try:
        for debut_morceau in range(0, len(text), taille_morceau):
            fin_morceau = debut_morceau + taille_morceau
            texte_morceau = text[debut_morceau:fin_morceau]

            doc = nlp(texte_morceau)

            for ent in doc.ents:
                valeur_entite = ent.text.strip()
                valeur_entite_minuscule = valeur_entite.lower().strip()

                if not valeur_entite or len(valeur_entite) < 2:
                    continue

                if "\n" in valeur_entite or "\r" in valeur_entite:
                    continue

                skip = False
                for mot_interdit in banned_words:
                    if mot_interdit in valeur_entite_minuscule:
                        skip = True
                        break

                if skip:
                    continue

                if valeur_entite_minuscule.startswith("chapter"):
                    continue

                valeur_sans_points = valeur_entite_minuscule.replace(".", "").strip()
                if valeur_sans_points in roman_numerals:
                    continue

                if ent.label_ == "PERSON":
                    if valeur_entite_minuscule not in seen_characters:
                        seen_characters.add(valeur_entite_minuscule)
                        characters.append(valeur_entite)

                elif ent.label_ == "GPE" or ent.label_ == "LOC":
                    if valeur_entite_minuscule not in seen_locations:
                        seen_locations.add(valeur_entite_minuscule)
                        locations.append(valeur_entite)

    except Exception as e:
        raise RuntimeError(f"Erreur pendant l'analyse spaCy : {e}")

    return {
        "characters": characters,
        "locations": locations
    }


def entities(book_id):
    if not isinstance(book_id, int):
        raise TypeError("book_id doit être un entier.")

    if book_id <= 0:
        raise ValueError("book_id doit être supérieur à 0.")

    try:
        text = get_book_text(book_id)
    except Exception as e:
        raise RuntimeError(f"Impossible de récupérer le livre {book_id} : {e}")

    if not text or not text.strip():
        raise ValueError(f"Le texte du livre {book_id} est vide.")

    try:
        result = model_spacy(text)
    except Exception as e:
        raise RuntimeError(f"Impossible d'extraire les entités du livre {book_id} : {e}")

    return result