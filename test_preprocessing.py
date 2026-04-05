# test_preprocessing.py

from modules.preprocessing import preprocess

sample = '''Um, good morning everyone. So, uh, we need to discuss the project deadline.
John will handle the frontend tasks. The team should finish testing by Friday.
You know, we also need to assign the database work to Sarah.
The client is expecting the delivery next week, okay?'''

sentences, cleaned, tokens = preprocess(sample)

print('=== ORIGINAL SENTENCES ===')
for i, s in enumerate(sentences):
    print(f'{i+1}. {s}')

print()
print('=== CLEANED TEXT ===')
print(cleaned)

print()
print('=== TOKENS (lemmatized) ===')
print(tokens)