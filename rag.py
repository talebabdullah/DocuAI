import requests
import numpy as np
import streamlit as st


# ==========================================
# DOKUMENTABSCHNITTE ERSTELLEN
# ==========================================

def split_sections(text, min_length=120):

    sections = []
    current_section = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        is_heading = (
            line.isupper()
            and len(line) < 80
        )

        if is_heading and current_section:

            sections.append(
                "\n".join(current_section)
            )

            current_section = []

        current_section.append(line)

    if current_section:

        sections.append(
            "\n".join(current_section)
        )


    # Zu kurze Abschnitte zusammenführen
    merged_sections = []
    pending = ""

    for section in sections:

        if pending:

            pending += "\n" + section

        else:

            pending = section

        if len(pending) >= min_length:

            merged_sections.append(pending)

            pending = ""

    if pending:

        if merged_sections:

            merged_sections[-1] += "\n" + pending

        else:

            merged_sections.append(pending)

    return merged_sections


# ==========================================
# CHUNKING
# ==========================================

def create_chunks(
    documents,
    chunk_size=1000,
    overlap=200
):

    chunks = []

    for document in documents:

        sections = split_sections(
            document["text"]
        )

        for section in sections:

            start = 0

            while start < len(section):

                end = min(
                    start + chunk_size,
                    len(section)
                )

                if end < len(section):

                    boundary = section.rfind(
                        " ",
                        start,
                        end
                    )

                    if boundary > start + chunk_size // 2:

                        end = boundary

                chunk_text = section[start:end].strip()

                if chunk_text:

                    chunks.append({
                        "text": chunk_text,
                        "filename": document["filename"],
                        "page": document["page"]
                    })

                if end >= len(section):
                    break

                start = max(
                    start + 1,
                    end - overlap
                )

    return chunks


# ==========================================
# EMBEDDINGS ERSTELLEN
# ==========================================

def get_embeddings(texts):

    response = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "qwen3-embedding:0.6b",
            "input": texts
        },
        timeout=300
    )

    response.raise_for_status()

    return np.array(
        response.json()["embeddings"]
    )


# ==========================================
# EMBEDDING-CACHING
# ==========================================

def get_cached_embeddings(texts):

    cache_key = tuple(texts)

    cache = st.session_state.get(
        "doc_embeddings_cache"
    )

    if (
        cache is not None
        and cache["key"] == cache_key
    ):

        print("Dokumentvektoren aus Cache")

        return cache["vectors"]

    print("Dokumentvektoren werden berechnet")

    vectors = get_embeddings(texts)

    st.session_state["doc_embeddings_cache"] = {
        "key": cache_key,
        "vectors": vectors
    }

    return vectors


# ==========================================
# SEMANTISCHE SUCHE
# ==========================================

def search_documents(
    question,
    documents,
    top_k=3
):

    chunks = create_chunks(documents)

    if not chunks:

        return []

    # Dateinamen als zusätzlichen Kontext nutzen
    texts = [
        f"Dokument: {chunk['filename']}\n"
        f"Inhalt: {chunk['text']}"
        for chunk in chunks
    ]

    vectors = get_cached_embeddings(texts)

    query = (
        "Instruct: Retrieve passages that contain "
        "information necessary to answer the question.\n"
        f"Query: {question}"
    )

    query_vector = get_embeddings([query])[0]


    # Kosinus-Ähnlichkeit
    similarities = (
        vectors @ query_vector
    ) / (
        np.linalg.norm(vectors, axis=1)
        * np.linalg.norm(query_vector)
        + 1e-10
    )


    # Relevanteste Textabschnitte auswählen
    indices = np.argsort(
        similarities
    )[::-1][:top_k]

    results = []

    for index in indices:

        result = chunks[index].copy()

        result["score"] = float(
            similarities[index]
        )

        results.append(result)

    return results