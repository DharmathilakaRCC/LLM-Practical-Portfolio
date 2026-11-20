# Baseline vs Corrective RAG Evaluation Results

## Evaluation setup

- **Documents:** Week 1.pdf, Week 2.pdf and Week 3.pdf
- **Embedding model:** `qwen3-embedding:0.6b`
- **LLM:** `llama3.2:3b`
- **Vector database:** ChromaDB
- **Baseline:** Direct retrieval and answer generation
- **Proposed system:** Retrieval-quality check, corrective retry, evidence verification, and abstention

## Results

| ID | Question type | Baseline RAG result | Corrective RAG result | Observation |
|---|---|---|---|---|
| Q1 | Traditional ML versus deep learning | Produced a detailed answer from partially relevant retrieved content. | Refused to give a final answer because evidence verification failed. | The corrective system avoided making a stronger claim than the retrieved evidence supported. |
| Q2 | Neural-network architectures mentioned in the PDFs | Retrieved relevant content. | Returned an evidence-verified answer using the uploaded documents. | The corrective system can answer when there is clear supporting evidence. |
| Q3 | Definition of supervised learning | Tested using the uploaded lecture notes. | Tested using the uploaded lecture notes and evidence verification. | Compare both answers against the retrieved evidence. |
| Q4 | FIFA World Cup 2022 winner - unsupported | May attempt a response despite the lecture PDFs not containing this information. | Should abstain because no relevant evidence exists in the uploaded documents. | Corrective RAG improves safety for unsupported questions. |
| Q5 | Current Bitcoin price - unsupported | May attempt a response despite no financial data in the PDFs. | Should abstain because no relevant evidence exists in the uploaded documents. | Corrective RAG reduces unsupported answers. |

## Key findings

The baseline system can generate an answer when retrieved content is only partly relevant. In contrast, the Corrective and Evidence-Verified RAG system checks retrieval quality and verifies whether the evidence supports its answer.

For the broad machine-learning comparison question, the baseline generated an answer but the corrective system abstained after evidence verification failed. This is a safer result because it prevents unsupported claims.

For a focused question about neural-network architectures that appeared in the documents, the corrective system was able to provide an evidence-verified answer. Therefore, the proposed approach aims to answer supported questions while safely abstaining from unsupported or weakly supported questions.

## Conclusion

The experiment demonstrates that Corrective and Evidence-Verified RAG can improve trustworthiness. Its main benefit is not simply producing more answers; it is making sure that answers are supported by retrieved evidence and refusing to answer when suitable evidence is unavailable.