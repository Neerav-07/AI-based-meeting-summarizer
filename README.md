# 🎙️ AI Meeting Summarization Agent

A Python-based NLP tool that analyzes raw meeting transcripts and automatically generates:
- 📋 Concise extractive summary
- 🔑 Key points from the discussion
- 🏷️ Important keywords
- ✅ Action items with checkbox UI

---

## 🖥️ Demo
Paste any meeting transcript → Click Analyze → Get instant insights!

---

## 🏗️ Project Structuremeeting_summarizer/
│── app.py                  ← Streamlit UI
│── requirements.txt        ← Dependencies
│── README.md               ← Project docs
│── modules/
│   │── preprocessing.py    ← Text cleaning & tokenization
│   │── summarizer.py       ← TF-IDF summarization
│   │── keywords.py         ← Keyword extraction
│   │── action_items.py     ← Rule-based action detection
│   │── utils.py            ← Master pipeline function
│── data/                   ← Sample transcripts
│── outputs/                ← Saved results

---

## ⚙️ Technology Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| NLTK | Tokenization, lemmatization, stopwords |
| scikit-learn | TF-IDF vectorization |
| NetworkX | (Available for TextRank extension) |
| Streamlit | Web UI |
| Regex | Action item pattern matching |

---

## 🚀 How to Run

### 1. Clone or download the project
### 2. Create and activate virtual environment
```bashpython -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

### 3. Install dependencies
```bashpip install -r requirements.txt

### 4. Download NLTK data
```bashpython -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('punkt_tab')"

### 5. Run the app
```bashstreamlit run app.py

---

## 🧠 How It Works

### PipelineRaw Transcript
↓
Preprocessing    → Remove fillers, clean text, tokenize, lemmatize
↓
Summarization    → TF-IDF sentence scoring → Top N sentences
↓
Keyword Extract  → TF-IDF word scoring → Top N keywords
↓
Action Detection → Rule-based pattern matching → Action items
↓
Streamlit UI     → Display all results

### Modules Explained
- **preprocessing.py** — Removes filler words (uh, um), cleans punctuation,
  tokenizes sentences, lemmatizes words
- **summarizer.py** — Scores sentences using TF-IDF, picks top N by score,
  restores original reading order
- **keywords.py** — Scores words using TF-IDF, filters stopwords,
  returns most topic-specific terms
- **action_items.py** — Scans sentences for 20+ trigger patterns
  (will, should, need to, assign, deadline, etc.)
- **utils.py** — Master pipeline that calls all modules and
  returns structured output dictionary

---

## 🧪 Sample InputGood morning everyone. Today we are here to discuss the quarterly project update.
John will handle the frontend tasks and ensure the UI is ready by next week.
The team should finish testing by Friday without fail.
We also need to assign the database optimization work to Sarah.
The project manager will schedule a follow-up meeting to address concerns.

## ✅ Sample Output
- **Summary:** Top 3 most informative sentences
- **Keywords:** team, project, client, frontend, database...
- **Action Items:** 6 tasks detected with checkboxes

---

## 👨‍💻 Author
- Mini Project — AI/ML / NLP
- Built with Python + Streamlit