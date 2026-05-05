import csv 

def get_book_info(book_id, csv_file="pg_catalog.csv"):
    with open(csv_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Text#"] == str(book_id):
                return {
                    "id": row["Text#"],
                    "Authors": row["Authors"],
                    "Bookshelves": row["Bookshelves"],
               
            }
   