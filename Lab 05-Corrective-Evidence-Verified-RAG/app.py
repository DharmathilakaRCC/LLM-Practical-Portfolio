import shutil
from io import BytesIO
from pathlib import Path

import streamlit as st
from pypdf import PdfReader

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


BASE_DIR = Path(__file__).parent
CHROMA_DIR = BASE_DIR / "chroma_db"
DOCUMENTS_DIR = BASE_DIR / "documents"

MODEL_NAME = "llama3.2:3b"
EMBEDDING_MODEL = "qwen3-embedding:0.6b"
RELEVANCE_THRESHOLD = 0.35


st.set_page_config(
    page_title="Corrective University RAG",
    page_icon="🎓",
    layout="wide"
)


@st.cache_resource
def get_models():
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)

    llm = ChatOllama(
        model=MODEL_NAME,
        temperature=0
    )

    return embeddings, llm


def extract_documents(uploaded_files):
    documents = []

    for uploaded_file in uploaded_files:
        file_bytes = uploaded_file.getvalue()
        reader = PdfReader(BytesIO(file_bytes))

        DOCUMENTS_DIR.mkdir(exist_ok=True)

        file_path = DOCUMENTS_DIR / uploaded_file.name
        file_path.write_bytes(file_bytes)

        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""

            if page_text.strip():
                documents.append(
                    Document(
                        page_content=page_text,
                        metadata={
                            "source": uploaded_file.name,
                            "page": page_number
                        }
                    )
                )

    return documents


def create_vector_store(uploaded_files):
    embeddings, _ = get_models()

    if CHROMA_DIR.exists():
        shutil.rmtree(CHROMA_DIR)

    raw_documents = extract_documents(uploaded_files)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(raw_documents)

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(CHROMA_DIR),
        collection_name="university_documents"
    )

    return vector_store, len(raw_documents), len(chunks)


def load_vector_store():
    embeddings, _ = get_models()

    if not CHROMA_DIR.exists():
        return None

    return Chroma(
        collection_name="university_documents",
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )


def retrieve_documents(vector_store, query):
    results = vector_store.similarity_search_with_relevance_scores(
        query,
        k=4
    )

    if not results:
        return [], 0.0

    best_score = max(score for _, score in results)
    documents = [document for document, _ in results]

    return documents, best_score


def create_better_query(question):
    _, llm = get_models()

    prompt = f"""
Rewrite this university-document question into a short search query.

Question: {question}

Return only the improved search query.
"""

    return llm.invoke(prompt).content.strip()


def create_context(documents):
    context_parts = []

    for document in documents:
        source = document.metadata.get("source", "Unknown file")
        page = document.metadata.get("page", "Unknown page")

        context_parts.append(
            f"[Source: {source}, page {page}]\n"
            f"{document.page_content}"
        )

    return "\n\n".join(context_parts)


def generate_answer(question, documents):
    _, llm = get_models()

    context = create_context(documents)

    prompt = f"""
You are a university knowledge assistant.

Answer only using the context below.
If the context does not contain the answer, say:
"I could not find enough evidence in the uploaded documents to answer this."

Use clear language. Mention the source document name and page number.

Context:
{context}

Question:
{question}
"""

    return llm.invoke(prompt).content.strip()


def verify_answer(question, answer, documents):
    _, llm = get_models()

    context = create_context(documents)

    prompt = f"""
Check whether the answer is fully supported by the document context.

Return only one word:
SUPPORTED
or
UNSUPPORTED

Question:
{question}

Answer:
{answer}

Context:
{context}
"""

    verdict = llm.invoke(prompt).content.strip().upper()

    return "SUPPORTED" in verdict and "UNSUPPORTED" not in verdict


def baseline_rag_answer(vector_store, question):
    documents, score = retrieve_documents(vector_store, question)

    if not documents:
        return {
            "answer": "No relevant documents were retrieved.",
            "documents": [],
            "score": 0.0
        }

    answer = generate_answer(question, documents)

    return {
        "answer": answer,
        "documents": documents,
        "score": score
    }


def corrective_rag_answer(vector_store, question):
    documents, score = retrieve_documents(vector_store, question)

    retried = False
    improved_query = None

    if score < RELEVANCE_THRESHOLD:
        retried = True
        improved_query = create_better_query(question)

        retry_documents, retry_score = retrieve_documents(
            vector_store,
            improved_query
        )

        if retry_score > score:
            documents = retry_documents
            score = retry_score

    if score < RELEVANCE_THRESHOLD:
        return {
            "answer": (
                "I could not find enough evidence in the uploaded "
                "documents to answer this."
            ),
            "documents": documents,
            "score": score,
            "retried": retried,
            "improved_query": improved_query,
            "verified": False
        }

    answer = generate_answer(question, documents)
    verified = verify_answer(question, answer, documents)

    if not verified:
        answer = (
            "I could not find enough evidence in the uploaded "
            "documents to answer this."
        )

    return {
        "answer": answer,
        "documents": documents,
        "score": score,
        "retried": retried,
        "improved_query": improved_query,
        "verified": verified
    }


st.title("🎓 Corrective University RAG Assistant")
st.caption(
    "Upload university PDFs, retrieve evidence, retry weak searches, "
    "and avoid unsupported answers."
)

with st.sidebar:
    st.header("Document management")

    uploaded_files = st.file_uploader(
        "Upload university PDF documents",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Build knowledge base", type="primary"):
        if not uploaded_files:
            st.warning("Upload at least one PDF first.")
        else:
            with st.spinner("Reading PDFs and building the vector database..."):
                _, page_count, chunk_count = create_vector_store(uploaded_files)

            st.success(
                f"Knowledge base created from {page_count} pages "
                f"and {chunk_count} text chunks."
            )

    if st.button("Clear knowledge base"):
        if CHROMA_DIR.exists():
            shutil.rmtree(CHROMA_DIR)

        if DOCUMENTS_DIR.exists():
            shutil.rmtree(DOCUMENTS_DIR)

        st.success("Knowledge base cleared.")

vector_store = load_vector_store()

if vector_store is None:
    st.info("Upload PDFs in the sidebar and click Build knowledge base.")
    st.stop()

mode = st.radio(
    "Select system mode",
    ["Corrective RAG", "Baseline RAG"],
    horizontal=True
)

question = st.text_input(
    "Ask a question about the uploaded university documents",
    placeholder="For example: What are the entry requirements?"
)

if st.button("Get answer", type="primary"):
    if not question.strip():
        st.warning("Enter a question first.")
    else:
        with st.spinner("Searching documents and preparing an answer..."):
            if mode == "Baseline RAG":
                result = baseline_rag_answer(vector_store, question)
            else:
                result = corrective_rag_answer(vector_store, question)

        st.subheader("Answer")
        st.write(result["answer"])

        st.subheader("Retrieval information")
        st.write(
            f"Best retrieval relevance score: "
            f"{result['score']:.3f}"
        )

        if mode == "Corrective RAG":
            st.write(f"Corrective retry used: {result['retried']}")
            st.write(f"Evidence verified: {result['verified']}")

            if result["improved_query"]:
                st.write(
                    "Improved search query: "
                    f"{result['improved_query']}"
                )

        with st.expander("Retrieved evidence"):
            for index, document in enumerate(result["documents"], start=1):
                source = document.metadata.get("source", "Unknown file")
                page = document.metadata.get("page", "Unknown page")

                st.markdown(
                    f"### Evidence {index}: {source}, page {page}"
                )
                st.write(document.page_content[:1200])