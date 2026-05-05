import argparse
from get_book_text import get_book_text
from utils.topics import clean_gutemberg_text, decoupage_chapters, extract_topics
from utils.lexdiv import lexdiv
from utils.entities import entities
from utils.summarize import summarize
from utils.download_allbook_by_given_author import download_book_by_given_author
from utils.similar import similar
from utils.card import card


def build_parser():
    parser = argparse.ArgumentParser(
        prog="bookworm.py",
        description="Outil en ligne de commande pour analyser un livre Gutenberg et générer une book card."
    )

    operations = parser.add_mutually_exclusive_group(required=True)
    operations.add_argument("--lexdiv", action="store_true", help="Retourne les métriques de diversité lexicale d’un livre.")
    operations.add_argument("--topics", action="store_true", help="Retourne les 10 mots-clés principaux de chaque section d’un livre.")
    operations.add_argument("--entities", action="store_true", help="Retourne les personnages et les lieux détectés dans un livre.")
    operations.add_argument("--summarize", action="store_true", help="Retourne un court résumé d’un livre.")
    operations.add_argument("--similar", action="store_true", help="Retourne les 5 livres les plus similaires à un livre donné.")
    operations.add_argument("--card", action="store_true", help="Retourne la fiche complète d’un livre.")
    operations.add_argument("--download_by_author", action="store_true", help="Retourne la ou les fiche(s) complète(s) de tous ses ouvrages et les télécharges")
    operations.add_argument("--download_by_category", action="store_true", help="Retourne la ou les fiche(s) complète(s) des ouvrages de la categorie et les télécharges")
    
    parser.add_argument("value", nargs="+", help="ID du livre ou nom de l’auteur.")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    book_id = int(args.value[0])

    if args.lexdiv:
        book_id = int(args.value[0])
        print(lexdiv(book_id))
    elif args.topics:
        book_id = int(args.value[0])
        text = get_book_text(book_id)
        if text:
            text = clean_gutemberg_text(text)
            chapters = decoupage_chapters(text)
            topics_dict = extract_topics(chapters)
            print(topics_dict)
    elif args.entities:
        book_id = int(args.value[0])
        print(entities(book_id))
    elif args.summarize:
        book_id = int(args.value[0])
        print(summarize(book_id))
    elif args.similar:
        book_id = int(args.value[0])
        print(similar(book_id))
    elif args.card:
       book_id = int(args.value[0])
       print(card(book_id))
    elif args.download_by_author:
        if not isinstance(args.value, str):
            raise TypeError("searched_author doit être une chaîne de caractères.")
        searched_author = " ".join(args.value).lower()
        print(download_book_by_given_author(searched_author))
    elif args.download_by_category:
        if not isinstance(args.value, str):
            raise TypeError("searched_category doit être une chaîne de caractères.")
        searched_category = " ".join(args.value).lower()
        print(download_book_by_given_author(searched_category))


if __name__ == "__main__":
    main()
