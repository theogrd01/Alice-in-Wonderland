from utils.topics import clean_gutemberg_text , decoupage_chapters, extract_topics, get_book_text
from utils.lexdiv import lexdiv
from utils.entities import entities
from utils.summarize import summarize
from utils.similar import BOOKS
from utils.topics import extract_topics
from utils.info import get_book_info
from utils.book_cover import book_cover

def card(book_id):
    text = get_book_text(book_id)
    text = clean_gutemberg_text(text)
    chapters = decoupage_chapters(text)
    topics_dict = extract_topics(chapters)


    card = {
        "info": get_book_info(book_id),
        "lexdiv": lexdiv(book_id),
        "topics": topics_dict,
        "entities": entities(book_id),
        "summary": summarize(book_id),
        "similar": [BOOKS[book_id]["title"]]
        
    }
    book_cover(book_id)
    return card