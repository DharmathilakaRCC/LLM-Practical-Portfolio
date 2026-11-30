# Lab 05 - Corrective and Evidence-Verified RAG

## 1. Project Overview

This project implements a local Retrieval-Augmented Generation (RAG) assistant for university lecture documents.

The system uses a Corrective and Evidence-Verified RAG approach. It checks the relevance of retrieved evidence, retries weak searches with a rewritten query, and verifies that an answer is supported before presenting it to the user.

## 2. Group 3 Task

The project investigates whether a corrective retrieval mechanism can reduce unsupported answers and improve abstention when the uploaded documents do not contain enough evidence.

## 3. Features

- Upload multiple PDF lecture documents.
- Extract and split PDF text into chunks.
- Create embeddings using `qwen3-embedding:0.6b`.
- Store document embeddings in ChromaDB.
- Generate answers using `llama3.2:3b`.
- Compare Baseline RAG with Corrective RAG.
- Check retrieval relevance before answering.
- Retry weak retrieval using a rewritten query.
- Verify that retrieved evidence supports the final answer.
- Abstain when the documents do not provide enough evidence.

## 4. System Architecture

The system follows a document-ingestion pipeline and a question-answering pipeline.

### Architecture diagram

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

## 5. Technologies Used

| Component | Technology |
|---|---|
| Programming language | Python |
| User interface | Streamlit |
| Language model | Ollama - `llama3.2:3b` |
| Embedding model | Ollama - `qwen3-embedding:0.6b` |
| Vector database | ChromaDB |
| RAG framework | LangChain |
| PDF processing | PyPDF |
| Environment | Python virtual environment |

## 6. Project Structure

```text
Lab 05-Corrective-Evidence-Verified-RAG/
│
├── app.py
├── architecture.md
├── evaluation_questions.md
├── evaluation_results.md
├── .gitignore
│
├── documents/
│   └── PDF lecture documents
│
├── screenshots/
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
│
├── chroma_db/       # Local vector database
└── rag_env/         # Python virtual environment
```

The `chroma_db` and `rag_env` directories are local runtime folders. They are not application source-code files.

## 7. Setup Instructions

### 7.1 Install Ollama models

Download the required models:

```powershell
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
ollama list
```

### 7.2 Create and prepare the Python environment

Create a Python 3.12 virtual environment:

```powershell
py -3.12 -m venv rag_env
```

Install the required packages:

```powershell
.\rag_env\Scripts\python.exe -m pip install langchain langchain-community langchain-ollama langchain-chroma chromadb streamlit pypdf sentence-transformers pandas
```

### 7.3 Run the application

Start the Streamlit application:

```powershell
.\rag_env\Scripts\python.exe -m streamlit run app.py
```

Open the local address displayed in the terminal, usually:

```text
http://localhost:8501
```

### 7.4 Use the system

1. Upload one or more PDF documents.
2. Click **Build knowledge base**.
3. Choose either **Baseline RAG** or **Corrective RAG**.
4. Enter a question.
5. Click **Get answer**.
6. Review the answer, retrieval score, evidence verification and retrieved text.

## 8. Evaluation

The evaluation questions are stored in `evaluation_questions.md`.

The evaluation dataset includes:

- Supported questions based on the uploaded lecture PDFs.
- Unsupported questions, such as a FIFA World Cup question and a Bitcoin-price question.
- Comparisons of Baseline RAG and Corrective RAG behaviour.

The evaluation was used to examine how both approaches respond to relevant, broad and unsupported questions.

## 9. Results and Observations

The evaluation showed differences between Baseline RAG and Corrective RAG.

### Baseline RAG

Baseline RAG may generate an answer when retrieved information is only partly relevant. This can lead to responses that are not sufficiently supported by the uploaded documents.

### Corrective RAG

Corrective RAG checks the retrieved evidence before finalising an answer. It can retry weak retrieval using a rewritten query and verify whether the evidence supports the generated response.

For a broad comparison of traditional machine learning and deep learning, the corrective system abstained because the verifier found insufficient supporting evidence. This is safer than presenting an answer containing unsupported claims.

For focused questions that closely matched the uploaded lecture documents, the Corrective RAG system was able to provide evidence-verified answers.

For unsupported questions, such as the FIFA World Cup question, the system retried retrieval and then abstained when sufficient evidence was not found.

### Key observations

- Baseline RAG can generate answers from partially relevant retrieved information.
- Corrective RAG introduces an additional relevance-checking stage.
- Query rewriting provides another opportunity to retrieve relevant evidence.
- Evidence verification helps identify answers that are not sufficiently supported.
- Abstention helps prevent unsupported answers from being presented as reliable information.
- Focused questions that match the uploaded documents are more suitable for evidence-based responses.

Detailed evaluation questions and results are available in:

- `evaluation_questions.md`
- `evaluation_results.md`

## 10. Results and Evidence

The following screenshots provide evidence of the implementation and evaluation.

### Ollama model setup

![Ollama models](<screenshots/L5 ss1.png>)

*Figure 1: Ollama models downloaded and available locally: llama3.2:3b and qwen3-embedding:0.6b.*

### Application interface

![Application home](<screenshots/L5 ss2.png>)

*Figure 2: Initial Corrective University RAG Assistant interface before document upload.*

### Knowledge base creation

![Knowledge base created](<screenshots/L5 ss3.png>)

*Figure 3: Week 1, Week 2 and Week 3 PDFs uploaded. The knowledge base was created from 90 pages and 91 text chunks.*

### Baseline RAG evaluation

![Baseline broad question](<screenshots/L5 ss4.png>)

*Figure 4: Baseline RAG response for the broad traditional machine learning versus deep learning question.*

### Corrective RAG evidence verification

![Corrective evidence check](<screenshots/L5 ss5.png>)

*Figure 5: Corrective RAG result for the broad question, showing that evidence verification failed.*

### Unsupported question evaluation

![Baseline unsupported question](<screenshots/L5 ss6.png>)

*Figure 6: Baseline RAG response to the unsupported FIFA World Cup question.*

### Query rewriting and abstention

![Corrective retry and abstention](<screenshots/L5 ss7.png>)

*Figure 7: Corrective RAG retried the unsupported FIFA question with an improved search query and then abstained.*

### Retrieved evidence

![Retrieved evidence](<screenshots/L5 ss8.png>)

*Figure 8: Retrieved evidence details showing source documents, page numbers and text chunks.*

### Detailed Baseline RAG response

![Detailed baseline answer](<screenshots/L5 ss9.png>)

*Figure 9: Detailed Baseline RAG answer for the traditional machine learning versus deep learning question.*

### Corrective RAG verification result

![Corrective verification result](<screenshots/L5 ss10.png>)

*Figure 10: Corrective RAG answer area with relevance score and failed evidence verification.*

### Focused question evaluation

![Baseline focused answer](<screenshots/L5 ss11.png>)

*Figure 11: Baseline RAG answer for the focused neural-network-architectures question.*

### Evidence-verified focused answer

![Corrective focused answer](<screenshots/L5 ss12.png>)

*Figure 12: Corrective RAG answer for the focused question, including source pages for RNN, LSTM, CNN and Transformers.*

## 11. Learning Outcomes

Through this practical, I learned how to:

- Build a local RAG application using Ollama.
- Convert PDF documents into searchable text chunks.
- Create embeddings and store them in ChromaDB.
- Retrieve document evidence for user questions.
- Compare Baseline RAG and Corrective RAG approaches.
- Use retrieval-quality checking and query rewriting.
- Verify answer support using retrieved evidence.
- Reduce unsupported answers through safe abstention.

## 12. Conclusion

This project demonstrates that a RAG system should not only retrieve information and generate an answer. It should also assess the quality of retrieved evidence and verify that the evidence supports the answer.

The Corrective and Evidence-Verified RAG approach improves trustworthiness by answering supported questions while abstaining when the uploaded documents do not contain sufficient evidence.

Through this practical, I gained experience in building a local RAG application, implementing corrective retrieval mechanisms and evaluating the reliability of generated answers.