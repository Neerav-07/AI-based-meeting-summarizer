# test_action_items.py

from modules.preprocessing import preprocess
from modules.action_items import get_action_items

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

# Step 2: Detect action items
raw_items, formatted_items = get_action_items(sentences)

print("=== ACTION ITEMS DETECTED ===")
for item in formatted_items:
    print(item)

print()
print(f"Total action items found: {len(raw_items)}")