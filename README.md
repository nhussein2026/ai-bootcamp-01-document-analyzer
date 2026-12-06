<!-- readme-standard: 1.1 -->
# Document Analyzer (AI Bootcamp Assignment 1)

## Overview

A Streamlit app that analyses an uploaded PDF or Word (DOCX) file without LLMs or generative AI APIs. It extracts the text, builds an extractive summary from word counts, lists the document's headings and searches the text with TF-IDF and cosine similarity. For a PDF it also shows the text of each page.

## Project Journey

I built this in May 2026 as the first assignment of an AI engineering bootcamp. The task was to analyse documents with classical NLP only, with no LLMs or generative AI APIs. It is the first of three bootcamp assignments; the others are [ai-bootcamp-02-device-advisor-agent](https://github.com/nhussein2026/ai-bootcamp-02-device-advisor-agent) and [ai-bootcamp-03-essay-agent](https://github.com/nhussein2026/ai-bootcamp-03-essay-agent).

- **Role:** Sole developer
- **Team:** Solo
- **Dates:** May 2026

## Project Status

**Archived.** No longer worked on. The app runs locally; the Streamlit Cloud demo is no longer public. Kept for reference.

## Technologies

| Category | Used |
| --- | --- |
| Languages | Python |
| Frameworks and Libraries | Streamlit, NLTK (sentence and word tokenizers, English stopwords), PyPDF2, python-docx, Beautiful Soup 4, scikit-learn (`TfidfVectorizer`, `cosine_similarity`) |
| Development Tools | Google Colab (first version), pip |

## How to Run

Prerequisites: Python 3 and pip.

```bash
git clone https://github.com/nhussein2026/ai-bootcamp-01-document-analyzer.git
cd ai-bootcamp-01-document-analyzer
pip install -r requirements.txt
streamlit run app.py
```

The app opens at <http://localhost:8501>. On start it downloads the NLTK data it needs (`punkt`, `punkt_tab`, `stopwords`), so it needs an internet connection.

## Project Structure

```text
app.py            the whole app: upload, text extraction, cleaning, summary, headings, search, page viewer
requirements.txt  Python dependencies
```

## Learning

### Key Concepts

- **Text extraction**: PyPDF2 reads the text of each PDF page; python-docx reads Word paragraphs and their styles.
- **Text cleaning**: lower case, HTML removed with Beautiful Soup, then URLs, punctuation and extra whitespace removed with regular expressions.
- **Extractive summary**: words are counted without stopwords, each sentence is scored by the counts of its words, and the top 10% of sentences (at least 3) are kept in their original order.
- **Heading detection**: in a PDF, numbered lines such as `1.2 Results` (regular expression); in a Word file, paragraphs with a `Heading` style.
- **TF-IDF search**: the sentences and the query become TF-IDF vectors, and the five sentences with the highest cosine similarity are shown with their scores.

## Limitations

**Known bugs**
- Punctuation is removed before the text is split into sentences, so the whole document becomes one sentence. The summary then shows the full cleaned text, and search always returns that one result.

**Technical limitations**
- PDF headings are found only when they are numbered and start with a capital letter; PyPDF2 gives no font sizes.
- Only English stopwords are used.
- Search matches words, not meaning: a query that uses different words from the document finds nothing useful.

## Credits

- The assignment was set by the AI engineering bootcamp.

## License

No licence: all rights reserved. © 2026 Nasser Hussein.
