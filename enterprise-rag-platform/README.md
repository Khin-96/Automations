# Enterprise RAG Intelligence Platform

The Enterprise RAG (Retrieval-Augmented Generation) Intelligence Platform is a production-grade documentation search, parsing, and query-resolution engine. It integrates dual-vector embeddings and deep keyword indices using hybrid search, resolving natural language questions with contextual accuracy, traceable citations, and automated factual verification.

## Core Architectural System

```mermaid
graph TD
    A[User Query] --> B[Query Rewriting & Synonym Expansion]
    B --> C[Hybrid Ingestion Engines]
    
    subgraph Data Retrieval Layer
        C --> D[TF-IDF Dense Vector Search]
        C --> E[BM25 Emulated Sparse Keyword Search]
        D --> F[Vector Match Scores]
        E --> G[Keyword Frequency Scores]
    end
    
    F --> H[Reciprocal Rank Fusion - RRF]
    G --> H
    
    H --> I[Cross-Encoder Top-N Candidate Reranking]
    I --> J[Synthesized Prompt Assembly]
    
    subgraph LLM Generation & Verification
        J --> K[LLM Response Generation]
        K --> L[Natural Language Inference Guardrail]
        L -->|Hallucination Detected| M[Self-Correction Pipeline]
        M -->|Corrected Output| N[Output Response & Metadata Citations]
        L -->|Factual Validation OK| N
    end
    
    N --> O[Ragas Metrics Framework Evaluation]
    O --> P[Faithfulness Score]
    O --> Q[Answer Relevance Score]
    O --> R[Context Recall Score]
```

## Platform Highlights

1. **Query Rewriting and Synonym Expansion**: Translates natural language queries to capture domain-specific terminology (e.g. mapping "wfh rules" to "remote work policies", "encryption standards" to "AES-256", "Kong" to "API Gateway").
2. **Hybrid Search and Reciprocal Rank Fusion**: Integrates vector space distances with statistical keyword occurrence (BM25 methodology). Reorganizes matches using reciprocal ranks to bypass score scale differences.
3. **Self-Correction Guardrails**: Validates all generated statements against source documents. Identifies logical variances or unverified factual claims, executing a rewrite loop to correct unsupported claims.
4. **Traceable Citations & Metadata**: Tags responses with distinct document tracking indices mapping back to precise internal file sources (e.g. Notion, Confluence, GitHub).
5. **Ragas Metrics Framework**: Calculates continuous deployment scores for:
   - **Faithfulness**: Percent of generated answers verified directly by retrieved snippets.
   - **Answer Relevance**: The degree to which the generated text aligns with the query intent.
   - **Context Recall**: Measure of whether retrieval matched all key metadata parameters.

## Execution and Test Execution

Run the interactive CLI environment using the Python executable:

```bash
python test_rag.py
```

### Script API Overview

- `rag_pipeline.py`: House of the `RAGPipeline` class.
  - `load_and_chunk_documents()`: Implements character-level chunking with semantic overlap.
  - `build_vector_space()`: Calculates global IDF vocabulary maps and builds L2-normalized TF-IDF vector embeddings for each document.
  - `hybrid_search(query, top_n)`: Executes simultaneous vector and keyword pipelines, applying RRF scoring to return top-rank records.
  - `run_pipeline(query)`: Processes the complete workflow from rewrite, hybrid search, LLM text generation, self-corrective parsing, to Ragas metric checks.
- `mock_data.json`: Local document repository representing company guidelines, engineering architectures, and compliance specifications.
