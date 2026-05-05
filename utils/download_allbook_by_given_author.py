import requests
import pandas as pd


def download_book_by_given_author(searched_author):
    try:
        df = pd.read_csv("pg_catalog.csv")
    except Exception:
        print("Erreur : impossible de lire pg_catalog.csv")
        return []

    if not searched_author or not searched_author.strip():
        print("Erreur : auteur invalide.")
        return []

    books = []
    result_ids = []

    searched_author = searched_author.strip().lower()

    for _, row in df.iterrows():
        author_cell = str(row["Authors"])

        parts = author_cell.split(",")

        if len(parts) >= 2:
            lastname = parts[0].strip().lower()
            firstname = parts[1].strip().lower()
            fullname = firstname + " " + lastname

            possible_names = [lastname, firstname, fullname]

            if searched_author in possible_names:
                books.append({
                    "id": row["Text#"],
                    "title": row["Title"],
                    "author": row["Authors"]
                })
                result_ids.append((row["Text#"], row["Title"]))

    if not books:
        print("Aucun livre trouvé pour cet auteur.")
        return []

    print(books)

    banned_titles = [
        "HTML Edition",
        "Index of"
    ]

    for book_id, title in result_ids:
        skip = False

        for banned in banned_titles:
            if banned.lower() in str(title).lower():
                skip = True
                break

        if skip:
            continue

        url = f"https://www.gutenberg.org/ebooks/{book_id}.txt.utf-8"

        try:
            response = requests.get(url, timeout=20)
            response.raise_for_status()
        except requests.RequestException:
            print(f"Erreur pendant le téléchargement de {title}")
            continue

        safe_title = str(title)
        forbidden_chars = ['/', '\\', ':', '*', '?', '"', '<', '>', '|']

        for char in forbidden_chars:
            safe_title = safe_title.replace(char, "_")

        filename = f"{safe_title}.txt"

        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(response.text)

            print(f"Livre sauvegardé dans {filename}")
        except Exception:
            print(f"Erreur pendant l'enregistrement de {title}")

    return books