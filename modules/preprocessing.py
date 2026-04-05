# modules/preprocessing.py
# ─────────────────────────────────────────────
# PURPOSE: Clean and prepare raw transcript text
# before summarization and analysis.
# ─────────────────────────────────────────────

import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.stem import WordNetLemmatizer

# ── Initialize tools ──────────────────────────
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# Filler words commonly found in spoken transcripts
FILLER_WORDS = {
    'uh', 'um', 'ugh', 'hmm', 'oh', 'ah',
    'like', 'okay', 'ok', 'right', 'yeah',
    'you know', 'i mean', 'sort of', 'kind of'
}


def remove_filler_words(text):
    """
    Remove spoken filler words/phrases from text.
    WHY: Transcripts contain verbal habits that add no meaning.
    """
    # Remove multi-word fillers first (e.g. "you know")
    for phrase in ['you know', 'i mean', 'sort of', 'kind of']:
        text = re.sub(r'\b' + phrase + r'\b', '', text, flags=re.IGNORECASE)

    # Remove single-word fillers
    single_fillers = ['uh', 'um', 'ugh', 'hmm', 'oh', 'ah', 'okay', 'ok']
    for word in single_fillers:
        text = re.sub(r'\b' + word + r'\b', '', text, flags=re.IGNORECASE)

    # FIX: Clean up leftover stray commas and spaces after filler removal
    # e.g. ", good morning" → "good morning"
    text = re.sub(r'\s*,\s*,', ',', text)       # double commas → single
    text = re.sub(r'^\s*,\s*', '', text)         # leading comma
    text = re.sub(r',\s*\.', '.', text)          # comma before period
    text = re.sub(r'\s*,\s*([a-z])', r' \1', text)  # stray comma mid-sentence

    return text


def clean_text(text):
    """
    Basic text cleaning:
    - Lowercase
    - Remove special characters
    - Remove extra spaces
    WHY: Consistent format helps all NLP tools work better.
    """
    # Lowercase everything
    text = text.lower()

    # FIX: Remove stray punctuation left after filler removal
    # Keep only letters, numbers, spaces, and sentence-ending punctuation
    text = re.sub(r'[^a-z0-9\s\.]', '', text)

    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()

    return text


def tokenize_sentences(text):
    """
    Split text into individual sentences.
    WHY: Summarization works sentence by sentence.
    """
    sentences = sent_tokenize(text)

    cleaned_sentences = []
    for s in sentences:
        # FIX 1: Remove stray punctuation like ?, !, stray commas
        s = re.sub(r'[^\w\s\.]', '', s)   # keep only words, spaces, periods
        s = s.strip()

        # FIX 2: Lower the word threshold to 3 so short sentences aren't dropped
        if len(s.split()) >= 3:
            cleaned_sentences.append(s)

    return cleaned_sentences

def tokenize_and_lemmatize(text):
    """
    Split text into words and reduce each word to its root form.
    Example: 'running' → 'run', 'meetings' → 'meeting'
    WHY: Helps keyword extraction find related word forms together.
    """
    words = word_tokenize(text)

    # Keep only alphabetic words, remove stopwords, lemmatize
    cleaned_words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word.isalpha() and word not in stop_words
    ]

    return cleaned_words


def preprocess(text):
    """
    MASTER FUNCTION — runs the full preprocessing pipeline.
    Call this function from other modules.

    Returns:
        original_sentences : list of sentences (original casing, for display)
        cleaned_text       : fully cleaned text string
        tokens             : list of meaningful words (lemmatized)
    """
    if not text or not text.strip():
        return [], "", []

    # Step 1: Remove filler words
    text = remove_filler_words(text)

    # Step 2: Extract sentences BEFORE lowercasing
    # (sent_tokenize works better on original casing)
    original_sentences = tokenize_sentences(text)

    # Step 3: Clean the text
    cleaned_text = clean_text(text)

    # Step 4: Tokenize and lemmatize
    tokens = tokenize_and_lemmatize(cleaned_text)

    return original_sentences, cleaned_text, tokens