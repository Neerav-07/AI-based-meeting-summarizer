# modules/action_items.py
# ─────────────────────────────────────────────
# PURPOSE: Detect action items from meeting transcript
# using rule-based pattern matching.
# ─────────────────────────────────────────────

import re

# Trigger patterns that indicate action items
ACTION_PATTERNS = [
    r'\bwill\b',
    r'\bneed to\b',
    r'\bneeds to\b',
    r'\bshould\b',
    r'\bmust\b',
    r'\bhave to\b',
    r'\bhas to\b',
    r'\bassign\b',
    r'\bdeadline\b',
    r'\bresponsible\b',
    r'\bfollow.?up\b',
    r'\baction item\b',
    r'\btake care of\b',
    r'\bmake sure\b',
    r'\bensure\b',
    r'\bcomplete\b',
    r'\bsubmit\b',
    r'\bschedule\b',
    r'\bdeliver\b',
    r'\bsend\b',
    r'\bby (monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b',
    r'\bby (next|end of|eod|tomorrow)\b',
]

# Compile all patterns for efficiency
COMPILED_PATTERNS = [re.compile(p, re.IGNORECASE) for p in ACTION_PATTERNS]


def detect_action_items(sentences):
    """
    Scan each sentence for action item trigger patterns.
    """
    if not sentences:
        return []

    action_items = []

    for sentence in sentences:
        for pattern in COMPILED_PATTERNS:
            if pattern.search(sentence):
                if sentence not in action_items:
                    action_items.append(sentence)
                break

    return action_items


def format_action_items(action_items):
    """
    Format action items for clean display.
    """
    if not action_items:
        return ["No action items detected."]

    formatted = []
    for i, item in enumerate(action_items, start=1):
        item = ' '.join(item.split())
        formatted.append(f"{i}. {item}")

    return formatted


def get_action_items(sentences):
    """
    MASTER FUNCTION — detects and formats action items.
    Call this from other modules.

    Args:
        sentences : list of sentences from preprocessing

    Returns:
        raw      : list of raw action item strings
        formatted: list of numbered, formatted strings
    """
    raw = detect_action_items(sentences)
    formatted = format_action_items(raw)
    return raw, formatted