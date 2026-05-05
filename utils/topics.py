import re
import nltk
from nltk.corpus import stopwords
from collections import Counter
from get_book_text import get_book_text

def clean_gutemberg_text(text: str) -> str:
    start_marker = "*** START OF THE PROJECT GUTENBERG EBOOK"
    end_marker = "*** END OF THE PROJECT GUTENBERG EBOOK"
   
    end_pos = text.find(end_marker)
    if end_pos != -1:
        text = text[:end_pos] 


    start_pos = text.find(start_marker)
    if start_pos != -1:
        text = text[start_pos:]
        first_newline = text.find("\n")
        if first_newline != -1:
            text = text[first_newline:]

    return text.strip()

def excract_words(text: str) -> list:
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text) 
    
    stop_words = set(stopwords.words('english'))

    custom_stops = {
        'said', 'asked', 'thought', 'went', 'came', 'looked', 'oh',
        'ive', 'im', 'id', 'youre', 'theyre', 'dont', 'didnt', 
        'could', 'would', 'shall', 'might', 'saying', 'know', 'see', 'like', 'one', 'get', 'go', 'make',
        'also', 'us', 'well', 'even', 'much', 'many', 'time', 'day', 'night', 'year', 'people',
        'say', 'says', 'told', 'asked', 'replied', 'answered', 'added', 'continued', 'exclaimed'
    }

    stop_words.update(custom_stops)
  
  
    words = text.split()
    return [w for w in words if w not in stop_words and not w.isdigit()]

def decoupage_chapters(text: str) -> list[str]:
    pattern = r"^CHAPTER\s+(?:[IVXLCDM]+|\d+)\b\.?"
    matches = list(re.finditer(pattern, text, re.MULTILINE))

    chapters = []

    for i, match in enumerate(matches):
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)

        chapter_text = text[start:end].strip()
        if chapter_text:
            chapters.append(chapter_text)

    return chapters


def extract_topics(chapters: list[str]) -> dict:
    topics_results = {}
    
    for i, chapter_content in enumerate(chapters, 1):
       
        words = excract_words(chapter_content) 
        
        
        counts = Counter(words)
        
       
        top_10 = [word for word, count in counts.most_common(10)]
        
        topics_results[i] = top_10
        
    return topics_results
