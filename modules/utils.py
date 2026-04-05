# modules/utils.py
# ─────────────────────────────────────────────
# PURPOSE: Structure the final output from all
# modules into a clean, unified dictionary.
# ─────────────────────────────────────────────

from modules.preprocessing import preprocess
from modules.summarizer import get_summary
from modules.keywords import extract_keywords
from modules.action_items import get_action_items


def analyze_transcript(text, num_summary_sentences=3, num_keywords=10):
    """
    MASTER PIPELINE FUNCTION
    Runs all modules in sequence and returns
    a structured output dictionary.

    WHY: Having one function that calls everything
    makes the Streamlit app code clean and simple.

    Args:
        text                 : raw transcript text
        num_summary_sentences: how many sentences in summary
        num_keywords         : how many keywords to extract

    Returns:
        result : dictionary with all analysis results
    """

    # ── Step 1: Preprocess ────────────────────
    sentences, cleaned_text, tokens = preprocess(text)

    if not sentences:
        return {
            "error"       : "Transcript is too short or empty.",
            "summary"     : "",
            "key_points"  : [],
            "keywords"    : [],
            "action_items": []
        }

    # ── Step 2: Summarize ─────────────────────
    summary, key_points = get_summary(
        sentences,
        num_sentences=num_summary_sentences
    )

    # ── Step 3: Extract Keywords ──────────────
    keywords = extract_keywords(sentences, top_n=num_keywords)

    # ── Step 4: Detect Action Items ───────────
    raw_actions, formatted_actions = get_action_items(sentences)

    # ── Step 5: Structure Output ──────────────
    result = {
        "summary"     : summary,
        "key_points"  : key_points,
        "keywords"    : keywords,
        "action_items": raw_actions,
        "stats"       : {
            "total_sentences" : len(sentences),
            "summary_sentences": len(key_points),
            "total_keywords"  : len(keywords),
            "total_actions"   : len(raw_actions),
            "compression"     : f"{round(len(key_points)/len(sentences)*100)}%"
        }
    }

    return result