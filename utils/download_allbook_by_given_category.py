import requests
import pandas as pd


def download_book_by_given_category(searched_category):
    try:
        df = pd.read_csv("pg_catalog.csv")
    except Exception:
        print("Erreur : impossible de lire pg_catalog.csv")
        return []

    if not searched_category or not searched_category.strip():
        print("Erreur : catégorie invalide.")
        return []

    books = []
    result_ids = []

    searched_category = searched_category.strip().lower()

    for _, row in df.iterrows():
        category_cell = str(row["Bookshelves"])
        parts = category_cell.split(";")

        for part in parts:
            part = part.strip()

            if part.startswith("Category:"):
                category_name = part.replace("Category:", "").strip().lower()

                if searched_category in category_name:
                    books.append({
                        "id": row["Text#"],
                        "title": row["Title"],
                        "author": row["Authors"]
                    })
                    result_ids.append((row["Text#"], row["Title"]))
                    break

    if not books:
        print("Aucun livre trouvé pour cette catégorie.")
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