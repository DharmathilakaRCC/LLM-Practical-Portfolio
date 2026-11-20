# Corrective and Evidence-Verified RAG Architecture

```mermaid
flowchart TD
    A[User uploads PDF documents] --> B[Extract PDF text]
    B --> C[Split text into chunks]
    C --> D[Create embeddings with qwen3-embedding:0.6b]
    D --> E[Store vectors in ChromaDB]

    F[User question] --> G[Retrieve relevant chunks]
    G --> H{Relevance score strong enough?}

    H -- No --> I[Rewrite query and retry retrieval]
    I --> J{Evidence found after retry?}
    J -- No --> K[Abstain: No supported answer]
    J -- Yes --> L[Generate answer with llama3.2:3b]

    H -- Yes --> L
    L --> M{Evidence verification}
    M -- Supported --> N[Show answer with retrieved evidence]
    M -- Unsupported --> K
```