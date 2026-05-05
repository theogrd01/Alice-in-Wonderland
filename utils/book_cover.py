import requests
import os

def book_cover(book_id):
    filename = f"cover_{book_id}.jpg" 
    if os.path.exists(filename):
        print(f"cover book already exists at {filename}")
    else:
        url = f"https://www.gutenberg.org/cache/epub/{book_id}/images/cover.jpg"
        try:
            response = requests.get(url, timeout=20)
            response.raise_for_status()
            with open(filename, "wb") as f:
                f.write(response.content)
            print(f"cover book saved to {filename}")
            return filename
        except requests.RequestException as e:
            print(f"Error fetching book {book_id}: {e}")
            return None