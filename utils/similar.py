import math
import re
from collections import Counter
from utils.topics import clean_gutemberg_text
from get_book_text import get_book_text
import csv

def load_book(csv_file="pg_catalog.csv"):
    books = {}
    with open(csv_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Text#"].isdigit():
                book_id = int(row["Text#"])
                books[book_id] = {
                    "title": row["Title"],
                    "bookshelves": row["Bookshelves"]
                }

    return books

BOOKS = load_book()

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "if", "then", "so",
    "of", "in", "on", "at", "to", "for", "from", "by", "with",
    "is", "are", "was", "were", "be", "been",
    "have", "has", "had", "do", "does", "did",
    "i", "you", "he", "she", "it", "we", "they",
    "me", "him", "her", "us", "them",
    "my", "your", "his", "their", "our",
    "this", "that", "these", "those",
    "as", "not", "no", "very", "too", "can", "could", "would", "should",
    "will", "just", "all", "any", "some", "only",
    "what", "which", "who", "when", "where", "why", "how"
}


def tokenize_words(text):
    return re.findall(r"[a-zA-ZÀ-ÿ']+", text.lower())


def filter_words(words):
    return [word for word in words if word not in STOPWORDS and len(word) > 2]


def prepare_book_words(book_id):
    filename = get_book_text(book_id)

    if not filename:
        return []

    text = get_book_text(book_id)
    text = clean_gutemberg_text(text)

    words = tokenize_words(text)
    words = filter_words(words)

    words = words[:3000]

    counts = Counter(words)
    filtered_words = []

    for word in words:
        if counts[word] >= 2:
            filtered_words.append(word)

    return filtered_words


def compute_tf(word_counts): #calcul de l'importance des mots (count/total)
    total = sum(word_counts.values())

    if total == 0:
        return {}

    tf = {}
    for word, count in word_counts.items():
        tf[word] = count / total

    return tf


def compute_idf(documents): #mot rare ou commun (indice de fréquence dans les livres)
    total_documents = len(documents)
    document_frequency = Counter()

    for document in documents:
        unique_words = set(document)
        for word in unique_words:
            document_frequency[word] += 1

    idf = {}
    for word, count in document_frequency.items():
        idf[word] = math.log(total_documents / (1 + count)) + 1

    return idf


def compute_tfidf_vector(words, idf): #on combien l'importance du mot dans le livre et sa rareté dans le corpus
    tf = compute_tf(Counter(words))
    vector = {}

    for word, value in tf.items():
        vector[word] = value * idf.get(word, 0)

    return vector


def cosine_similarity(vector1, vector2): #on compare la direction et le profil des mots importants
    common_words = set(vector1.keys()) & set(vector2.keys())

    dot_product = 0
    for word in common_words:
        dot_product += vector1[word] * vector2[word]

    norm1 = math.sqrt(sum(value * value for value in vector1.values()))
    norm2 = math.sqrt(sum(value * value for value in vector2.values()))

    if norm1 == 0 or norm2 == 0:
        return 0

    return dot_product / (norm1 * norm2)

def filter_corpus_words(corpus_words):
    document_frequency = Counter()

    for words in corpus_words.values():
        for word in set(words):
            document_frequency[word] += 1

    total_books = len(corpus_words)
    filtered_corpus = {}

    for book_id, words in corpus_words.items():
        filtered_words = []

        for word in words:
            freq = document_frequency[word]

            if freq == 1:
                continue

            if freq > total_books * 0.8:
                continue

            filtered_words.append(word)

        filtered_corpus[book_id] = filtered_words

    return filtered_corpus

def boosted_similarity(target_id, current_id, cosine_score):
    target_category = BOOKS[target_id]["category"]
    current_category = BOOKS[current_id]["category"]

    if target_category == current_category:
        return cosine_score + 0.15

    return cosine_score


def similar(book_id):
    if book_id not in BOOKS:
        return [f"Le livre {book_id} n'est pas dans le corpus imposé."]

    corpus_words = {}

    for current_id in BOOKS:
        words = prepare_book_words(current_id)
        corpus_words[current_id] = words

    corpus_words = filter_corpus_words(corpus_words)

    documents = list(corpus_words.values())
    idf = compute_idf(documents)

    vectors = {}
    for current_id, words in corpus_words.items():
        vectors[current_id] = compute_tfidf_vector(words, idf)

    target_vector = vectors[book_id]
    scores = []

    for current_id, vector in vectors.items():
        if current_id == book_id:
            continue

        cosine_score = cosine_similarity(target_vector, vector)
        final_score = boosted_similarity(book_id, current_id, cosine_score)
        scores.append((current_id, final_score))

    scores.sort(key=lambda item: item[1], reverse=True)

    result = []
    for current_id, _ in scores[:5]:
        result.append(BOOKS[current_id]["title"])

    return result