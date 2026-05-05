import requests
import os
def get_book_text(book_id):
    filename = f"{book_id}.txt" 
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    else:
        url = f"https://www.gutenberg.org/ebooks/{book_id}.txt.utf-8"
        try:
            response = requests.get(url, timeout=20)
            response.raise_for_status()
            text = response.text
            with open(filename, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"Book saved to {filename}")
        except requests.RequestException as e:
            print(f"Error fetching book {book_id}: {e}")
            return None

        text = response.text

    start_marker = "*** START OF THE PROJECT GUTENBERG EBOOK"
    end_marker = "*** END OF THE PROJECT GUTENBERG EBOOK"

    start = text.find(start_marker)
    end = text.find(end_marker)

    if start != -1:
        text = text[start:]

    if end != -1:
        text = text[:end]

    return text