# Lab 05 - Corrective and Evidence-Verified RAG

## Project overview

This project implements a local Retrieval-Augmented Generation (RAG) assistant for university lecture documents.

The system uses a Corrective and Evidence-Verified RAG approach. It checks the relevance of retrieved evidence, retries weak searches with a rewritten query, and verifies that an answer is supported before presenting it to the user.

## Group 3 Task

The project investigates whether a corrective retrieval mechanism can reduce unsupported answers and improve abstention when the uploaded documents do not contain enough evidence.

## Features

- Upload multiple PDF lecture documents.
- Extract and split PDF text into chunks.
- Create embeddings using `qwen3-embedding:0.6b`.
- Store document embeddings in ChromaDB.
- Generate answers using `llama3.2:3b`.
- Compare Baseline RAG with Corrective RAG.
- Check retrieval relevance before answering.
- Retry weak retrieval using a rewritten query.
- Verify that the retrieved evidence supports the final answer.
- Abstain when the documents do not provide enough evidence.

## Architecture

```mermaid
flowchart TD
    A[User uploads PDF documents] --> B[Extract PDF text]
    B --> C[Split text into chunks]
    C --> D[Create embeddings with qwen3-embedding:0.6b]
    D --> E[Store vectors in ChromaDB]

    F[User question] --> G[Retrieve relevant chunks]
    G --> H{Is the relevance score strong enough?}

    H -- No --> I[Rewrite query and retry retrieval]
    I --> J{Was relevant evidence found?}
    J -- No --> K[Abstain: no supported answer]
    J -- Yes --> L[Generate answer using llama3.2:3b]

    H -- Yes --> L
    L --> M{Does evidence support the answer?}
    M -- Yes --> N[Show verified answer and retrieved evidence]
    M -- No --> K
```

## Technologies used

| Component | Technology |
|---|---|
| User interface | Streamlit |
| Language model | Ollama - `llama3.2:3b` |
| Embedding model | Ollama - `qwen3-embedding:0.6b` |
| Vector database | ChromaDB |
| RAG framework | LangChain |
| PDF processing | PyPDF |
| Programming language | Python |

## Project structure

```text
Lab 05-Corrective-Evidence-Verified-RAG/
├── app.py
├── architecture.md
├── evaluation_questions.md
├── evaluation_results.md
├── ├── screenshots/
│   ├── L5 ss1.png
│   ├── L5 ss2.png
│   ├── L5 ss3.png
│   ├── L5 ss4.png
│   ├── L5 ss5.png
│   ├── L5 ss6.png
│   ├── L5 ss7.png
│   ├── L5 ss8.png
│   ├── L5 ss9.png
│   ├── L5 ss10.png
│   ├── L5 ss11.png
│   └── L5 ss12.png
├── documents/
├── chroma_db/
└── rag_env/
```

## Setup instructions

### 1. Install Ollama models

```powershell
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
ollama list
```

### 2. Create and prepare the Python environment

```powershell
py -3.12 -m venv rag_env

.\rag_env\Scripts\python.exe -m pip install langchain langchain-community langchain-ollama langchain-chroma chromadb streamlit pypdf sentence-transformers pandas
```

### 3. Run the application

```powershell
.\rag_env\Scripts\python.exe -m streamlit run app.py
```

Open the local address displayed in the terminal, usually:

```text
http://localhost:8501
```

### 4. Use the system

1. Upload one or more PDF documents.
2. Click **Build knowledge base**.
3. Choose either **Baseline RAG** or **Corrective RAG**.
4. Enter a question.
5. Click **Get answer**.
6. Review the answer, retrieval score, evidence verification, and retrieved text.

## Evaluation dataset

The evaluation questions are stored in `evaluation_questions.md`.

The dataset includes:

- supported questions based on the uploaded lecture PDFs;
- unsupported questions, such as a FIFA World Cup question and a Bitcoin-price question;
- comparison of Baseline RAG and Corrective RAG behaviour.

## Results summary

The evaluation showed that Baseline RAG may produce an answer when retrieved information is only partly relevant.

Corrective RAG checks the retrieved evidence before finalising an answer. For a broad comparison of traditional machine learning and deep learning, the corrective system abstained because the verifier found insufficient supporting evidence. This is safer than giving an answer that may contain unsupported claims.

For focused questions that closely matched the uploaded documents, the Corrective RAG system was able to provide evidence-verified answers.

For unsupported questions, the intended behaviour is to abstain and state that the answer cannot be found in the uploaded documents.

Detailed results are available in `evaluation_results.md`.

## Evidence

| Evidence | Screenshot |
|---|---|
| Ollama models downloaded and available locally: `llama3.2:3b` and `qwen3-embedding:0.6b` | ![Ollama models](<screenshots/L5 ss1.png>) |
| Initial Corrective University RAG Assistant interface before document upload | ![Application home](<screenshots/L5 ss2.png>) |
| Week 1, Week 2, and Week 3 PDFs uploaded; knowledge base created from 90 pages and 91 text chunks | ![Knowledge base created](<screenshots/L5 ss3.png>) |
| Baseline RAG response for the broad traditional machine learning versus deep learning question | ![Baseline broad question](<screenshots/L5 ss4.png>) |
| Corrective RAG result for the broad question, showing evidence verification failed | ![Corrective evidence check](<screenshots/L5 ss5.png>) |
| Baseline RAG response to the unsupported FIFA World Cup question | ![Baseline unsupported question](<screenshots/L5 ss6.png>) |
| Corrective RAG retried the unsupported FIFA question with an improved search query, then abstained | ![Corrective retry and abstention](<screenshots/L5 ss7.png>) |
| Retrieved evidence details showing the source document, page numbers, and text chunks | ![Retrieved evidence](<screenshots/L5 ss8.png>) |
| Detailed Baseline RAG answer for the traditional machine learning versus deep learning question | ![Detailed baseline answer](<screenshots/L5 ss9.png>) |
| Full Corrective RAG answer area with relevance score and failed evidence verification | ![Corrective verification result](<screenshots/L5 ss10.png>) |
| Baseline RAG answer for the focused neural-network-architectures question | ![Baseline focused answer](<screenshots/L5 ss11.png>) |
| Corrective RAG answer for the focused question, including source pages for RNN, LSTM, CNN, and Transformers | ![Corrective focused answer](<screenshots/L5 ss12.png>) |

## Learning outcomes

Through this practical, I learned how to:

- build a local RAG application using Ollama;
- convert PDF documents into searchable text chunks;
- create embeddings and store them in ChromaDB;
- retrieve document evidence for user questions;
- compare baseline and corrective RAG approaches;
- use retrieval-quality checking and query retry;
- verify answer support using retrieved evidence;
- reduce unsupported answers through safe abstention.

## Conclusion

This project demonstrates that a RAG system should not only retrieve information and generate an answer. It should also assess the quality of retrieved evidence and verify that the evidence supports the answer.

The Corrective and Evidence-Verified RAG approach improves trustworthiness by answering supported questions while abstaining when the uploaded documents do not contain sufficient evidence.