# modules/summarizer.py
# ─────────────────────────────────────────────
# PURPOSE: Score sentences using TF-IDF and
# return the most important ones as a summary.
# ─────────────────────────────────────────────

from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np


def score_sentences_tfidf(sentences):
    """
    Score each sentence using TF-IDF.
    WHY: Sentences containing rare but frequent terms
    are likely the most informative ones.

    Returns:
        scores: list of (sentence, score) tuples sorted by importance
    """
    if not sentences or len(sentences) < 2:
        return [(s, 1.0) for s in sentences]

    # TF-IDF Vectorizer converts sentences into a matrix of scores
    # Each row = one sentence, Each column = one word
    vectorizer = TfidfVectorizer(
        stop_words='english',    # ignore common words like 'the', 'is'
        ngram_range=(1, 2)       # consider single words AND two-word phrases
    )

    try:
        # Build the TF-IDF matrix
        tfidf_matrix = vectorizer.fit_transform(sentences)

        # Score each sentence = sum of TF-IDF scores of all its words
        sentence_scores = np.array(tfidf_matrix.sum(axis=1)).flatten()

        # Pair each sentence with its score
        scored = list(zip(sentences, sentence_scores))

        return scored

    except Exception as e:
        print(f"TF-IDF scoring error: {e}")
        return [(s, 1.0) for s in sentences]


def get_summary(sentences, num_sentences=3):
    """
    Generate an extractive summary by picking
    the top N highest-scoring sentences.

    WHY extractive summary: We pick real sentences
    from the transcript — no hallucination, easy to explain.

    Args:
        sentences    : list of original sentences
        num_sentences: how many sentences to include in summary

    Returns:
        summary      : summary as a single string
        key_points   : list of top sentences (for display)
    """
    if not sentences:
        return "No content to summarize.", []

    # If transcript is very short, return it as-is
    if len(sentences) <= num_sentences:
        return ' '.join(sentences), sentences

    # Step 1: Score all sentences
    scored_sentences = score_sentences_tfidf(sentences)

    # Step 2: Sort by score (highest first)
    sorted_sentences = sorted(scored_sentences, key=lambda x: x[1], reverse=True)

    # Step 3: Pick top N sentences
    top_sentences = sorted_sentences[:num_sentences]

    # Step 4: Reorder them in ORIGINAL order (so summary reads naturally)
    # WHY: Sorted by score gives jumbled order — we restore original flow
    top_set = set([s for s, _ in top_sentences])
    ordered_summary = [s for s in sentences if s in top_set]

    # Step 5: Build output
    summary = ' '.join(ordered_summary)
    key_points = ordered_summary

    return summary, key_points