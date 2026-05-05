import re
from collections import Counter
from utils.topics import clean_gutemberg_text
from get_book_text import get_book_text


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


def split_sentences(text):
    text = re.sub(r"\s+", " ", text)
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return [sentence.strip() for sentence in sentences if sentence.strip()]


def tokenize_words(text):
    return re.findall(r"[a-zA-ZÀ-ÿ']+", text.lower())


def filter_words(words):
    return [word for word in words if word not in STOPWORDS and len(word) > 2]


def is_dialogue_sentence(sentence):
    lowered = sentence.lower()

    dialogue_markers = [
        "said",
        "cried",
        "replied",
        "began",
        "asked",
        "shouted",
        "whispered"
    ]

    if sentence.startswith(("“", '"', "'")):
        return True

    if sentence.count('"') >= 2 or sentence.count("“") >= 1 or sentence.count("”") >= 1:
        return True

    for marker in dialogue_markers:
        if marker in lowered:
            return True

    return False


def is_title_sentence(sentence):
    upper_sentence = sentence.upper().strip()

    if "CHAPTER" in upper_sentence:
        return True

    return False


def is_punctuation_sentence(sentence):
    if "_" in sentence:
        return True

    if "(" in sentence or ")" in sentence:
        return True

    return False

def is_first_person_sentence(sentence):
    lowered = sentence.lower()

    first_person_markers = [
        " i ",
        " i'",
        " i'm",
        " i’ve",
        " i've",
        " i’ll",
        " i'll",
        " me ",
        " my ",
        " myself"
    ]

    padded_sentence = f" {lowered} "

    for marker in first_person_markers:
        if marker in padded_sentence:
            return True

    return False


def summarize(book_id):
    filename = get_book_text(book_id)

    if not filename:
        return f"Impossible de télécharger le livre {book_id}."

    text = get_book_text(book_id)
    text = clean_gutemberg_text(text)

    sentences = split_sentences(text)
    sentences = sentences[:120]

    summary_text = " ".join(sentences)

    words = tokenize_words(summary_text)
    words = filter_words(words)

    if not sentences or not words:
        return "Impossible de générer le résumé."

    word_frequencies = Counter(words)
    sentence_scores = {}

    for index, sentence in enumerate(sentences):
        if is_title_sentence(sentence):
            continue

        if is_dialogue_sentence(sentence):
            continue

        if is_punctuation_sentence(sentence):
            continue
        
        if is_first_person_sentence(sentence):
            continue

        sentence_words = tokenize_words(sentence)
        sentence_words = filter_words(sentence_words)

        if len(sentence_words) < 5:
            continue

        if len(sentence_words) > 30:
            continue

        score = 0
        for word in sentence_words:
            score += word_frequencies[word]

        sentence_scores[index] = score / len(sentence_words)

    if not sentence_scores:
        return "Impossible de générer le résumé."

    best_indexes = sorted(
        sentence_scores,
        key=sentence_scores.get,
        reverse=True
    )[:4]

    best_indexes.sort()

    summary = " ".join(sentences[index] for index in best_indexes)
    return summary