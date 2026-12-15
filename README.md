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

### Phase 3 — Autonomous AI Agents ✅

- Stateful workflow orchestration using LangGraph.
- Conditional routing and LLM-based decision-making.
- Integration of RAG and deterministic financial calculation tools.
- Autonomous tool selection and iterative multi-tool execution.
- Conversation state management.
- Strict tool argument validation using Pydantic.
- Division-by-zero error handling.
- Graph recursion limits.
- Source citation preservation across tool calls.
- Structured financial report generation.
- Standardized currency and financial units.
- Manual agent behaviour and reliability testing.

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
- LangGraph
- LangChain Core
- LangChain OpenAI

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

## Run the Autonomous Agent

Interactive financial question answering:

    python src/autonomous_agent.py

Structured financial report generation:

    python src/agent_report.py

## Current Limitations

- Financial table extraction may lose structural information.
- Chunk boundaries may separate financial figures from their original headings.
- Retrieval and citation accuracy require broader evaluation.
- Autonomous tool selection remains probabilistic.
- Errors in retrieved financial information can propagate through calculations.
- Structured output validation does not guarantee factual accuracy.
- Error handling covers tested scenarios rather than all possible failures.
- Source citations require broader independent verification.

See DEVLOG.md for detailed development notes.