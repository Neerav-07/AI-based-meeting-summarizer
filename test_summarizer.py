# test_summarizer.py

from modules.preprocessing import preprocess
from modules.summarizer import get_summary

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

# Step 2: Summarize
summary, key_points = get_summary(sentences, num_sentences=3)

print("=== SUMMARY ===")
print(summary)

print()
print("=== KEY POINTS ===")
for i, point in enumerate(key_points):
    print(f"{i+1}. {point}")

print()
print(f"Original sentences : {len(sentences)}")
print(f"Summary sentences  : {len(key_points)}")
print(f"Compression ratio  : {round(len(key_points)/len(sentences)*100)}%")