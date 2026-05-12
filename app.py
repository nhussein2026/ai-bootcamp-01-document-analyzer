# -*- coding: utf-8 -*-

import streamlit as st

import os
import re
import string

from collections import defaultdict
from heapq import nlargest

import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

from PyPDF2 import PdfReader
import docx

from bs4 import BeautifulSoup

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')


st.title("AI Bootcamp Assignment 01 ")

st.write(
    "Upload PDF or DOCX files for summarization, heading extraction, and semantic search."
)

# App logic
uploaded_file = st.file_uploader(
    "Upload PDF or DOCX file",
    type=["pdf", "docx"]
)

# pdf/docx extraction
if uploaded_file is not None:

    filename = uploaded_file.name
    ext = os.path.splitext(filename)[1].lower()

    raw_text = ""

    if ext == ".pdf":

        reader = PdfReader(uploaded_file)

        for page in reader.pages:
            text = page.extract_text()
            if text:
                raw_text += text + "\n"

        st.success("PDF text extracted successfully")

    elif ext == ".docx":

        doc = docx.Document(uploaded_file)

        for para in doc.paragraphs:
            raw_text += para.text + "\n"

        st.success("DOCX text extracted successfully")

    else:
        st.error("Unsupported file type")
        st.stop()

    stop_words = set(stopwords.words('english'))

    # --- Text Cleaning ---
    def clean_text(text):
        text = text.lower()
        text = BeautifulSoup(text, "html.parser").get_text()
        text = re.sub(r'http\S+|www\S+', '', text)
        text = text.translate(str.maketrans('', '', string.punctuation))
        text = re.sub(r'\s+', ' ', text).strip()
        return text

    cleaned_text = clean_text(raw_text)
    sentences = sent_tokenize(cleaned_text)

    # --- Summarization ---
    # Step 1: Build word frequency table
    word_freq = defaultdict(int)

    for sentence in sentences:
        words = word_tokenize(sentence.lower())
        for word in words:
            if word not in stop_words and word.isalpha():
                word_freq[word] += 1

    # Step 2: Score each sentence (FIX: this must be OUTSIDE the word_freq loop)
    sentence_scores = {}

    for sentence in sentences:
        words = word_tokenize(sentence.lower())
        for word in words:
            if word in word_freq:
                if sentence not in sentence_scores:
                    sentence_scores[sentence] = word_freq[word]
                else:
                    sentence_scores[sentence] += word_freq[word]

    # Step 3: Select top sentences (FIX: also OUTSIDE the loop)
    summary_length = min(
        len(sentences),
        max(3, int(len(sentences) * 0.1))
    )

    summary_sentences = nlargest(
        summary_length,
        sentence_scores,
        key=sentence_scores.get
    )

    summary_sentences = sorted(
        summary_sentences,
        key=lambda s: sentences.index(s)
    )

    summary = " ".join(summary_sentences)

    # Display Summary
    st.subheader("Summary")
    st.write(summary)

    # --- Heading Extraction ---
    headings = []

    if ext == ".pdf":
        lines = raw_text.split('\n')
        pattern = r'^\d+(\.\d+)*\s+[A-Z].+'
        for line in lines:
            line = line.strip()
            if re.match(pattern, line):
                headings.append(line)

    elif ext == ".docx":
        for para in doc.paragraphs:
            if para.style and "Heading" in para.style.name:
                headings.append(para.text)

    # Display Headings (FIX: was only inside the docx block — now covers both)
    st.subheader("Extracted Headings")
    if headings:
        for heading in headings:
            st.write("-", heading)
    else:
        st.info("No headings detected in this document.")

    # --- Semantic Search ---
    vectorizer = TfidfVectorizer()
    sentence_vectors = vectorizer.fit_transform(sentences)

    query = st.text_input("Enter your search query")

    if query:
        query_vector = vectorizer.transform([query])
        similarities = cosine_similarity(query_vector, sentence_vectors).flatten()
        top_indices = similarities.argsort()[-5:][::-1]

        st.subheader("Search Results")
        for idx in top_indices:
            st.write(f"Score: {similarities[idx]:.4f}")
            st.write(sentences[idx])
            st.write("---")

    # --- Page Viewer (PDF only) ---
    if ext == ".pdf":
        st.subheader("Pages")
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            with st.expander(f"Page {i+1}"):
                st.write(text)