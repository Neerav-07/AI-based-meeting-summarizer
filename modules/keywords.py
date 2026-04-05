# modules/keywords.py
# ─────────────────────────────────────────────
# PURPOSE: Extract the most important keywords
# from the meeting transcript using TF-IDF.
# ─────────────────────────────────────────────

from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

# Custom stopwords for meeting transcripts
# WHY: Standard stopword lists miss common but uninformative
# words that appear frequently in meeting conversations
MEETING_STOPWORDS = {
    'good', 'morning', 'afternoon', 'evening', 'today', 'yesterday',
    'tomorrow', 'yes', 'no', 'okay', 'ok', 'right', 'sure', 'well',
    'just', 'like', 'know', 'think', 'going', 'make', 'let', 'got',
    'get', 'got', 'also', 'need', 'fail', 'without', 'everyone',
    'somebody', 'something', 'anything', 'nothing', 'everything',
    'monday', 'tuesday', 'wednesday', 'thursday', 'friday',
    'saturday', 'sunday', 'week', 'month', 'year', 'day', 'end',
    'said', 'say', 'told', 'tell', 'asked', 'ask', 'come', 'came',
    'able', 'want', 'make', 'made', 'send', 'sent', 'address'
}


def extract_keywords(sentences, top_n=10):
    """
    Extract top N keywords from the transcript
    using TF-IDF word scores.

    WHY: TF-IDF gives high scores to words that are
    frequent in this document but rare in general —
    these are the most topic-specific keywords.

    Args:
        sentences : list of sentences from preprocessing
        top_n     : number of keywords to return

    Returns:
        keywords  : list of top keyword strings
    """
    if not sentences:
        return []

    vectorizer = TfidfVectorizer(
        stop_words='english',     # remove common english stopwords
        ngram_range=(1, 1),       # single words only
        max_features=100,         # consider top 100 words max
        min_df=1                  # include words appearing at least once
    )

    try:
        # Fit on individual sentences so IDF is calculated properly
        tfidf_matrix = vectorizer.fit_transform(sentences)

        # Get all feature (word) names
        feature_names = vectorizer.get_feature_names_out()

        # Sum TF-IDF scores across all sentences for each word
        word_scores = np.array(tfidf_matrix.sum(axis=0)).flatten()

        # Pair words with their scores
        word_score_pairs = list(zip(feature_names, word_scores))

        # Sort by score descending
        sorted_words = sorted(word_score_pairs, key=lambda x: x[1], reverse=True)

        # Filter rules:
        # 1. Word must be 3+ characters
        # 2. Word must NOT be in our meeting stopwords list
        # 3. Word must not be purely numeric
        keywords = [
            word for word, score in sorted_words
            if len(word) >= 3
            and word.lower() not in MEETING_STOPWORDS
            and not word.isnumeric()
        ][:top_n]

        return keywords

    except Exception as e:
        print(f"Keyword extraction error: {e}")
        return []


def extract_keywords_with_scores(sentences, top_n=10):
    """
    Same as extract_keywords but also returns scores.
    Useful for debugging and display purposes.

    Returns:
        list of (keyword, score) tuples
    """
    if not sentences:
        return []

    vectorizer = TfidfVectorizer(
        stop_words='english',
        ngram_range=(1, 1),
        max_features=100,
        min_df=1
    )

    try:
        tfidf_matrix = vectorizer.fit_transform(sentences)
        feature_names = vectorizer.get_feature_names_out()
        word_scores = np.array(tfidf_matrix.sum(axis=0)).flatten()

        word_score_pairs = list(zip(feature_names, word_scores))
        sorted_words = sorted(word_score_pairs, key=lambda x: x[1], reverse=True)

        # Apply same filters as extract_keywords
        keywords_with_scores = [
            (word, round(float(score), 4))
            for word, score in sorted_words
            if len(word) >= 3
            and word.lower() not in MEETING_STOPWORDS
            and not word.isnumeric()
        ][:top_n]

        return keywords_with_scores

    except Exception as e:
        print(f"Keyword extraction error: {e}")
        return []