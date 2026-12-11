# Agentic AI for Financial Document Analysis

A portfolio project developing an autonomous AI agent for financial document analysis using large language models, retrieval-augmented generation (RAG), and deterministic financial calculation tools.

The system uses the RBC 2025 Annual Report as its primary data source.

## Project Progress

### Phase 1 — LLM Fundamentals ✅

- LLM API integration using Groq and GPT-OSS-20B.
- Structured financial information extraction.
- JSON Schema and Pydantic validation.
- Financial calculation tools.
- Automated tool selection and execution.
- Error handling and behavioural testing.

### Phase 2 — Retrieval-Augmented Generation ✅

- PDF extraction and document preprocessing.
- Fixed-character, boundary-aware, and token-aware chunking.
- Local embedding generation using all-MiniLM-L6-v2.
- Persistent storage of 1,795 document embeddings.
- Cosine similarity and semantic retrieval.
- Automatic LLM-based query rewriting.
- BM25 keyword retrieval.
- Hybrid retrieval using Reciprocal Rank Fusion (RRF).
- Context-grounded answer generation with PDF page citations.
- Handling of insufficient source information.
- Manual retrieval and answer evaluation.

### Initial Evaluation Results

- Baseline RAG answer accuracy: 3/5 (60%).
- Improved RAG answer accuracy: 5/5 (100%).
- Successfully corrected errors involving consolidated versus segment-level financial figures.
- Successfully handled questions about unavailable financial information.

These results represent a small manual test set reused during development and do not establish accuracy on unseen questions.

### Phase 3 — Autonomous AI Agents

- [ ] Implement LangGraph workflow.
- [ ] Integrate document retrieval and financial calculation tools.
- [ ] Implement autonomous tool selection.
- [ ] Implement response validation and error handling.
- [ ] Generate structured financial reports.

### Phase 4 — Evaluation and Portfolio

- [ ] Evaluate agent accuracy and reliability.
- [ ] Implement automated tests.
- [ ] Document architecture and limitations.
- [ ] Prepare a demonstration.
- [ ] Finalize and publish the portfolio project.

## Technology Stack

- Python 3.11
- Groq API
- GPT-OSS-20B
- Pydantic
- PyPDF
- PyTorch
- Hugging Face Transformers
- Sentence Transformers
- NumPy
- BM25
- Reciprocal Rank Fusion

## Setup

Create and activate the Conda environment:

```bash
conda env create -f environment.yml
conda activate agentic_ai
```

Copy `.env.example` to `.env` and configure your API credentials.

Place the RBC 2025 Annual Report at:

`data/rbc_2025_annual_report.pdf`

## Run the RAG Pipeline

```bash
python src/document_ingestion.py
python src/text_preprocessing.py
python src/boundary_chunking.py
python src/token_chunking.py
python src/document_embeddings.py
python src/rag.py
```

The report and generated data are stored locally.

## Current Limitations

- Financial table extraction may lose structural information.
- Chunk boundaries may separate financial figures from their original headings.
- Retrieval and citation accuracy require broader evaluation.
- The current RAG pipeline is not yet an autonomous agent.

See DEVLOG.md for detailed development notes.