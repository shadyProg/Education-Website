

import re


try:
    import pyarabic.araby as araby
    PYARABIC_AVAILABLE = True
except ImportError:
    PYARABIC_AVAILABLE = False
    print("[WARNING] pyarabic not installed. Arabic normalization will be limited.")
    print("          Run: pip install pyarabic")

try:
    from nltk.stem import PorterStemmer
    from nltk.stem.isri import ISRIStemmer
    NLTK_STEMMERS_AVAILABLE = True
    _porter = PorterStemmer()
    _isri   = ISRIStemmer()
except ImportError:
    NLTK_STEMMERS_AVAILABLE = False
    print("[WARNING] nltk stemmers not found. Run: pip install nltk")


ENGLISH_STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "if", "in", "on", "at",
    "to", "for", "of", "with", "by", "from", "is", "are", "was",
    "were", "be", "been", "being", "have", "has", "had", "do",
    "does", "did", "will", "would", "could", "should", "may",
    "might", "shall", "can", "not", "no", "nor", "so", "yet",
    "both", "either", "neither", "each", "few", "more", "most",
    "other", "some", "such", "than", "too", "very", "just", "as",
    "its", "it", "this", "that", "these", "those", "i", "me",
    "my", "we", "our", "you", "your", "he", "she", "they", "them",
    "his", "her", "their", "what", "which", "who", "whom", "how",
    "when", "where", "why", "all", "any", "about", "above", "after",
    "before", "between", "into", "through", "during", "up", "down",
    "out", "off", "over", "under", "again", "then", "once", "here",
    "there", "only", "own", "same", "also", "s", "t",
}


ARABIC_STOP_WORDS = {
    "في", "من", "على", "إلى", "عن", "مع", "هذا", "هذه", "ذلك",
    "تلك", "التي", "الذي", "الذين", "اللواتي", "وهو", "وهي",
    "فهو", "فهي", "أو", "أن", "إن", "كان", "كانت", "يكون",
    "تكون", "قد", "لا", "لم", "لن", "ما", "هل", "بل", "بعد",
    "قبل", "حين", "عند", "غير", "حتى", "إذا", "لو", "كل",
    "بعض", "جميع", "أي", "ثم", "أيضا", "كما", "ولا", "وقد",
    "وكان", "فإن", "وإن", "ولم", "أما", "إذ", "منذ", "حول",
    "خلال", "عبر", "ضد", "نحو", "رغم", "وفق", "طبقا", "إلا",
    "فقط", "هو", "هي", "هم", "هن", "أنا", "نحن", "أنت", "أنتم",
    "وهذا", "وهذه", "وذلك", "فقد", "لكن", "لكي", "كي", "مما",
    "مما", "حيث", "بين", "دون", "تحت", "فوق", "أمام", "خلف",
}



# ENGLISH PIPELINE

def tokenize_english(text):

    if not text or not isinstance(text, str):
        return []
    text = text.lower()
    return re.findall(r'[a-z]+', text)


def remove_english_stopwords(tokens):
    
    if not tokens:
        return []
    result = []
    for t in tokens:
        if t not in ENGLISH_STOP_WORDS:
            result.append(t)
    return result
    #return [t for t in tokens if t not in ENGLISH_STOP_WORDS]


def stem_english(word):
    
    if not word:
        return ""
    if len(word) <= 2:
        return word

    if NLTK_STEMMERS_AVAILABLE:
        try:
            return _porter.stem(word)
        except Exception:
            pass  

    
    w = word

    
    if w.endswith("sses"):
        w = w[:-2]
    elif w.endswith("ies") and len(w) > 4:
        w = w[:-2]
    elif w.endswith("ss"):
        pass
    elif w.endswith("s") and len(w) > 3:
        w = w[:-1]

    
    if w.endswith("ing") and len(w) > 5:
        w = w[:-3]
        if w.endswith("nn") and len(w) > 2:
            w = w[:-1]

    
    if w.endswith("ed") and len(w) > 4:
        w = w[:-2]


    if w.endswith("er") and len(w) > 5:
        w = w[:-2]

    
    if w.endswith("ly") and len(w) > 4:
        w = w[:-2]

    return w if w else word   


def preprocess_english(text):

    tokens  = tokenize_english(text)
    tokens  = remove_english_stopwords(tokens)
    stemmed = []

    for t in tokens:
        stemmed.append(stem_english(t))

    
    result = []

    for t in stemmed:
        if t:
            result.append(t)

    return result
# filter out empty strings    



# ARABIC PIPELINE

def normalize_arabic(text):
    
    if not text or not isinstance(text, str):
        return ""

    if PYARABIC_AVAILABLE:
        try:
            text = araby.strip_tashkeel(text)
            text = araby.strip_tatweel(text)
            text = araby.normalize_alef(text)
            text = araby.normalize_teh(text)    # ة → ه
            return text
        except Exception:
            pass  
    
    text = re.sub(r'[\u064B-\u065F\u0670]', '', text)
    
    text = re.sub(r'\u0640', '', text)
    
    text = re.sub(r'[أإآ]', 'ا', text)
    
    text = re.sub(r'ى', 'ي', text)
    
    text = re.sub(r'ة', 'ه', text)
    return text


def tokenize_arabic(text):

    if not text or not isinstance(text, str):
        return []
    return re.findall(r'[\u0600-\u06FF]+', text)


def remove_arabic_stopwords(tokens):
    
    if not tokens:
        return []
    return [t for t in tokens if t not in ARABIC_STOP_WORDS]


def stem_arabic(word):

    if not word:
        return ""
    if len(word) <= 2:
        return word

    if NLTK_STEMMERS_AVAILABLE:
        try:
            return _isri.stem(word)
        except Exception:
            pass

    return word   


def preprocess_arabic(text):
    """
    Full Arabic pipeline: normalize → tokenize → stop-word removal → stemming.
    Returns a list of clean, stemmed tokens.

    This is the single entry point for Arabic text.
    Both documents AND queries must use this function.
    """
    text    = normalize_arabic(text)
    tokens  = tokenize_arabic(text)
    tokens  = remove_arabic_stopwords(tokens)
    stemmed = [stem_arabic(t) for t in tokens]
    return [t for t in stemmed if t]



# UNIFIED ENTRY POINT

def preprocess(text, language):
    
    if not text:
        return []
    
    lang = language.lower().strip() if language else ""

    if lang == "english":
        return preprocess_english(text)
    elif lang == "arabic":
        return preprocess_arabic(text)
    else:
        print(f"[WARNING] Unknown language '{language}'. No preprocessing applied.")
        return []


# ═════════════════════════════════════════════════════════════
# QUICK SELF-TEST  (run: python preprocessing.py)
# ═════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("=" * 55)
    print("Preprocessing Pipeline — Self Test")
    print("=" * 55)

    en_samples = [
        "The Students are running quickly in the university",
        "Climate change affects the global economy greatly",
        "",          # edge: empty
        None,        # edge: None
        "123 456",   # edge: numbers only
        "is the a",  # edge: all stop words
    ]

    print("\n── English Pipeline ──────────────────────────────────")
    for s in en_samples:
        result = preprocess(s, "english")
        print(f"  IN : {repr(s)}")
        print(f"  OUT: {result}")
        print()

    ar_samples = [
        "الطلاب يدرسون في الجامعات المصرية",
        "تغير المناخ يؤثر على الاقتصاد العالمي",
        "",          # edge: empty
        None,        # edge: None
        "في على من", # edge: all stop words
    ]

    print("── Arabic Pipeline ───────────────────────────────────")
    for s in ar_samples:
        result = preprocess(s, "arabic")
        print(f"  IN : {repr(s)}")
        print(f"  OUT: {result}")
        print()
