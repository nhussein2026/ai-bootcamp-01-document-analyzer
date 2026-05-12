# 📄 Intelligent Document Analyzer

> AI Bootcamp — Assignment 01 | Built without LLMs or generative AI APIs

A Streamlit web application that allows users to upload PDF or DOCX files and perform intelligent document analysis using classical NLP techniques.

---

## 🚀 Live Demo

👉 [Open on Streamlit](https://your-app-name.streamlit.app) ← *replace with your deployed URL*

---

## ✨ Features

### 1. Document Summarization
- Extracts the most important sentences using **frequency-based extractive summarization**
- Summary length is at least **10% of the original document**
- Preserves main ideas, key concepts, and important information
- No LLMs or generative AI APIs used — purely statistical NLP

### 2. Heading & Subheading Extraction
- **PDF:** Detects headings using regex patterns (e.g. `1.`, `1.1`, `2.` — numbered titles starting with a capital letter)
- **DOCX:** Detects headings using Word's built-in `Heading` paragraph styles
- Displays extracted headings as a structured index / table of contents

### 3. Semantic Search
- Enter a keyword, phrase, or topic sentence
- The app searches the document semantically using **TF-IDF vectorization** and **cosine similarity**
- Returns the top 5 most relevant sentences with similarity scores

---

## 🛠️ Tech Stack

| Purpose | Library |
|---|---|
| Web UI | `streamlit` |
| PDF text extraction | `PyPDF2` |
| DOCX text extraction | `python-docx` |
| NLP preprocessing | `nltk` (tokenization, stopwords) |
| HTML cleaning | `beautifulsoup4` |
| Summarization | Frequency-based scoring (custom implementation) |
| Semantic search | `scikit-learn` — `TfidfVectorizer`, `cosine_similarity` |

---

## ⚙️ System Architecture

```
Upload PDF / DOCX
       ↓
Extract Raw Text
       ↓
Clean & Preprocess Text
  (lowercase, remove HTML, URLs, punctuation, extra whitespace)
       ↓
Tokenize into Sentences
       ↓
  ┌────────────────────────────────┐
  │  Summarization                 │  ← Word frequency scoring → top N sentences
  │  Heading Extraction            │  ← Regex (PDF) / Style detection (DOCX)
  │  Semantic Search               │  ← TF-IDF vectors + cosine similarity
  └────────────────────────────────┘
       ↓
Display Results in Streamlit UI
```

---

## 📦 Installation & Local Setup

### Prerequisites
- Python 3.8 or higher
- pip

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`

---

## 📋 Requirements

Create a `requirements.txt` file with the following:

```
streamlit
PyPDF2
python-docx
nltk
beautifulsoup4
scikit-learn
```

---

## 📁 Project Structure

```
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── sample_docs/         # Sample PDF and DOCX files for testing (optional)
```

---

## 🧪 How to Use

1. Open the app (locally or via the Streamlit link above)
2. Upload a **PDF** or **DOCX** file using the file uploader
3. The app will automatically:
   - Extract and display a **summary**
   - Show **extracted headings** as a table of contents
   - Display individual **pages** (PDF only)
4. Use the **search box** to enter a query and retrieve the most semantically relevant sentences from the document

---

## 📌 Important Notes

- This project uses **only classical NLP and statistical methods** — no ChatGPT, Gemini, Claude, or any external LLM/generative AI API is used in the core logic
- Summarization is **extractive** (selects existing sentences), not abstractive
- Semantic search is powered by **TF-IDF + cosine similarity** (no neural embeddings)

---

## 🏗️ Challenges & Design Decisions

- **PDF heading detection** relies on regex patterns for numbered titles since PyPDF2 does not expose font metadata. For more accurate detection, PyMuPDF could be used in a future version.
- **Sentence scoring** uses a word-frequency approach rather than TextRank to keep the implementation simple and dependency-light.
- **Indentation bug note:** The original code had a Python indentation issue where sentence scoring and summary generation were accidentally nested inside the word-frequency loop — this is a known limitation that can affect summary quality.

---

## 📚 Libraries Used

- [Streamlit](https://streamlit.io/) — web UI framework
- [PyPDF2](https://pypdf2.readthedocs.io/) — PDF text extraction
- [python-docx](https://python-docx.readthedocs.io/) — DOCX parsing
- [NLTK](https://www.nltk.org/) — tokenization and stopwords
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) — HTML cleaning
- [scikit-learn](https://scikit-learn.org/) — TF-IDF and cosine similarity

---

## 👤 Author

**Nasser Hussein**  
AI Bootcamp — Assignment 01  
Submitted for review via GitHub + Streamlit

---

*Built as part of the AI Bootcamp curriculum. All core logic implemented using classical NLP — no generative AI APIs used.*