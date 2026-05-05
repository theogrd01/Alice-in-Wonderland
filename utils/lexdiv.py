from collections import Counter
from get_book_text import get_book_text


def clean_text(text):
    text = text.lower()

    punctuation = [
        ".", ",", ";", ":", "!", "?", '"', "(", ")", "[", "]",
        "{", "}", "-", "_", "*", "/", "\\", "|", "#", "$", "%",
        "&", "=", "+", "<", ">", "~", "`"
    ]

    for character in punctuation:
        text = text.replace(character, " ")

    words = text.split()
    return words


def lexdiv(book_id):
    if not isinstance(book_id, int):
        raise TypeError("book_id doit être un entier.")

    if book_id <= 0:
        raise ValueError("book_id doit être supérieur à 0.")

    try:
        text = get_book_text(book_id)
    except Exception as e:
        raise RuntimeError(f"Impossible de récupérer le livre {book_id}: {e}")

    if not text or not text.strip():
        raise ValueError(f"Le texte du livre {book_id} est vide.")

    words = clean_text(text)

    if not words:
        raise ValueError(f"Aucun mot exploitable trouvé dans le livre {book_id}.")

    counts = Counter(words)

    tok = len(words)
    typ = len(counts)

    hap = 0
    for count in counts.values():
        if count == 1:
            hap += 1

    if tok != 0:
        ttr = typ / tok
        mwl = sum(len(word) for word in words) / tok
    else:
        ttr = 0
        mwl = 0

    if typ != 0:
        mwf = tok / typ
    else:
        mwf = 0

    return {
        "tok": tok,
        "typ": typ,
        "hap": hap,
        "ttr": round(ttr, 4),
        "mwl": round(mwl, 4),
        "mwf": round(mwf, 4)
    }