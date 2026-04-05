# test_keywords.py

from modules.preprocessing import preprocess
from modules.keywords import extract_keywords, extract_keywords_with_scores

sample = '''Good morning everyone. Today we are here to discuss the quarterly project update.
The development team has completed the backend API integration successfully.
John will handle the frontend tasks and ensure the UI is ready by next week.
The team should finish testing by Friday without fail.
We also need to assign the database optimization work to Sarah as soon as possible.
The client is expecting the final delivery next Monday morning.
There were some budget concerns raised by the finance team yesterday.
The project manager will schedule a follow-up meeting to address these concerns.
Everyone should send their status update reports by end of day today.
We need to make sure all documentation is complete before the client demo.'''

# Step 1: Preprocess
sentences, cleaned_text, tokens = preprocess(sample)

# Step 2: Extract keywords
keywords = extract_keywords(sentences, top_n=10)
keywords_scored = extract_keywords_with_scores(sentences, top_n=10)

print("=== TOP KEYWORDS ===")
print(keywords)

print()
print("=== KEYWORDS WITH SCORES ===")
for word, score in keywords_scored:
    print(f"  {word:20s} → {score}")