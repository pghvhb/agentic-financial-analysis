# Agentic AI for Financial Document Analysis

An autonomous financial intelligence agent combining
large language models, hybrid retrieval-augmented
generation (RAG), deterministic financial tools,
and stateful workflow orchestration.

The application analyzes the Royal Bank of Canada's
2025 Annual Report and provides interactive financial
question answering, source references, financial
calculations, and structured JSON reports.

## Application Demo

### Financial Question Answering

![Financial Analysis](docs/images/financial_analysis.png)

### Autonomous Tool Execution

![Agent Execution](docs/images/agent_execution.png)

### Structured Financial Reports

![Structured Report](docs/images/structured_report.png)

### Automated Testing

![Automated Testing](docs/images/automated_testing.png)

### End-to-End Evaluation

![Evaluation Results](docs/images/evaluation_results.png)

## Key Features

- Autonomous tool selection and iterative execution
  using LangGraph.
- Hybrid retrieval combining semantic search and BM25
  keyword search through Reciprocal Rank Fusion (RRF).
- LLM-based query rewriting.
- Local document embeddings.
- Deterministic financial calculations.
- Strict Pydantic argument and output validation.
- Structured, downloadable JSON financial reports.
- Source page references and tool execution history.
- Interactive Streamlit dashboard.
- Automated unit testing through pytest.
- Division-by-zero and API rate-limit handling.

## System Architecture

```mermaid
flowchart TD

    subgraph Ingestion["Offline Document Processing"]
        PDF["RBC 2025 Annual Report"]
        EXT["PDF Extraction — PyPDF"]
        PRE["Text Preprocessing"]
        CHK["Boundary and Token-Aware Chunking"]
        EMB["Sentence Transformer Embeddings"]
        STORE["Local Chunks and Embeddings"]

        PDF --> EXT --> PRE --> CHK --> EMB --> STORE
    end

    subgraph Retrieval["Hybrid RAG Pipeline"]
        QR["LLM Query Rewriting"]
        SEM["Semantic Search"]
        BM["BM25 Keyword Search"]
        RRF["Reciprocal Rank Fusion"]
        CTX["Retrieved Context"]
        RAG["LLM Financial Answer Generation"]

        QR --> SEM
        QR --> BM
        SEM --> RRF
        BM --> RRF
        RRF --> CTX --> RAG
    end

    subgraph Agent["LangGraph Autonomous Agent"]
        INPUT["User Question"]
        LLM["LLM Decision-Making"]
        DEC{"Tool Call Required?"}
        TOOL["ToolNode"]
        SEARCH["Financial Report Tool"]
        CALC["Deterministic Financial Calculator"]
        MSG["Tool Results and Message State"]
        ANS["Final Answer with Citations"]

        INPUT --> LLM --> DEC
        DEC -->|Yes| TOOL
        TOOL --> SEARCH
        TOOL --> CALC
        CALC --> MSG
        MSG --> LLM
        DEC -->|No| ANS
    end

    subgraph Output["Structured Output"]
        STRUCT["LLM Structured Generation"]
        VAL["Pydantic Schema Validation"]
        JSON["JSON Financial Report"]

        STRUCT --> VAL --> JSON
    end

    STORE --> SEM
    STORE --> BM
    SEARCH --> QR
    RAG --> MSG
    ANS --> STRUCT
```
### Architecture Overview

The system separates offline document processing from online autonomous agent execution.

**1. Document Processing Layer**

Financial documents are extracted, preprocessed, and divided into boundary-aware and token-aware chunks. A local Sentence Transformer model generates normalized, 384-dimensional embeddings. Document chunks and embeddings are stored locally for retrieval.

**2. Hybrid Retrieval Layer**

User queries are rewritten by an LLM to improve retrieval relevance. Semantic similarity search and BM25 keyword search are combined using Reciprocal Rank Fusion (RRF). Retrieved passages provide financial context and source page references for grounded answer generation.

**3. Agent Orchestration Layer**

LangGraph manages the agent's message state, conditional routing, and iterative tool execution. The LLM determines whether to retrieve financial information, perform calculations, or answer directly. Graph recursion limits constrain the execution workflow.

**4. Tool Layer**

The agent has access to two primary tools:

- Financial report search through the hybrid RAG pipeline.
- Deterministic profit margin calculation with strict argument validation and division-by-zero handling.

**5. Structured Output Layer**

The final financial answer can optionally be converted into a machine-readable JSON report using LLM-based structured generation and Pydantic schema validation.

### Design Principles

- Separation of deterministic computation from probabilistic reasoning.
- Evidence-grounded financial answer generation.
- Modular and reusable components.
- Stateful autonomous tool execution.
- Local document embeddings.
- Explicit validation and error handling.
- Traceability through source references and execution history.

## Document Processing

The document processing pipeline includes PDF
extraction, text normalization, boundary-aware
chunking, token-aware chunking, and embedding generation.

- Source document: RBC 2025 Annual Report
- PDF pages: 246
- Final document chunks: 1,795
- Embedding dimensions: 384
- Embedding model: all-MiniLM-L6-v2
- Maximum chunk length: 256 model tokens
- Retrieval: semantic search + BM25 + RRF

Embeddings and processed document chunks are stored
locally.

## Technology Stack

- Python 3.11
- LangGraph
- LangChain Core
- LangChain OpenAI
- Groq API
- GPT-OSS-20B
- Pydantic
- PyPDF
- PyTorch
- Hugging Face Transformers
- Sentence Transformers
- NumPy
- Pandas
- BM25
- Reciprocal Rank Fusion
- Streamlit
- Pytest

## Evaluation

### Retrieval-Augmented Generation

Initial manual evaluation:

- Baseline RAG: 3/5 correct answers (60%).
- Improved RAG: 5/5 correct answers (100%).

Improvements included query rewriting, hybrid
retrieval, and refined generation instructions.

The same five questions were reused during development.
These results do not establish generalization to unseen
questions or isolate the effects of individual changes.

### Automated Unit Tests

Six automated unit tests passed:

- Normal profit margin calculation.
- Negative net income.
- Division-by-zero handling.
- Missing arguments.
- Invalid argument types.
- Unexpected arguments.

These tests validate calculator functionality and
argument validation without requiring LLM API calls.

### End-to-End Agent Evaluation

Six new questions were evaluated manually.

| Evaluation metric | Result |
|---|---:|
| Fully passed | 3/6 |
| Partially passed | 2/6 |
| Failed | 1/6 |
| Correct or broadly correct responses | 5/6 (83.3%) |
| Full behavioural success | 3/6 (50%) |

Evaluation considered answer correctness, tool
selection, citation preservation, and handling of
missing information.

### Key Findings

- Deterministic calculations can produce incorrect
  financial answers when supplied with inaccurate
  retrieved information.
- Successful schema validation does not guarantee
  factual correctness.
- Correct financial answers may contain incomplete
  or unsupported citations.
- Autonomous tool selection can introduce redundant
  operations and additional API consumption.
- External API rate limits can interrupt otherwise
  functional workflows.

These results were recorded before the final code cleanup and prompt refinements.

Results represent a small, manually assessed test set
rather than a comprehensive performance benchmark.
Not all source citations were independently verified.

## Installation

Clone this repository and create the Conda environment:

```bash
conda env create -f environment.yml
conda activate agentic_ai
```

The development environment was tested on an Intel
Mac with Python 3.11.

### API Configuration

Copy the example environment file:

```bash
cp .env.example .env
```

Configure the following variables in `.env`:

```env
LLM_API_KEY=your_api_key
LLM_BASE_URL=https://api.groq.com/openai/v1
LLM_MODEL=openai/gpt-oss-20b
```

A Groq API key is required for LLM-powered features.
Never commit API credentials.

### Prepare the Document

Download the
[RBC 2025 Annual Report](https://www.rbc.com/investor-relations/_assets-custom/pdf/ar_2025_e.pdf)
and save it as:

```text
data/rbc_2025_annual_report.pdf
```

Create the local data directory with `mkdir -p data` before saving the PDF.

Run the document processing pipeline from the
project root:

```bash
python src/document_ingestion.py
python src/text_preprocessing.py
python src/boundary_chunking.py
python src/token_chunking.py
python src/document_embeddings.py
```

The embedding model may require an initial download.
The source PDF and generated data are stored locally.

## Usage

### Interactive Dashboard

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

The dashboard provides three modules:

- Financial Q&A
- Structured Financial Report
- Testing & Evaluation

### Command-Line Agent

```bash
python src/autonomous_agent.py
```

### Standalone RAG Pipeline

```bash
python src/rag.py
```

### Structured Report Generation

```bash
python src/agent_report.py
```

### Automated Testing

```bash
python -m pytest -v
```

## Example Questions

- What was RBC's total revenue in 2025?
- Calculate RBC's net profit margin in 2025.
- What was RBC's Personal Banking net income in 2025?
- What is the profit margin of a company with
  revenue of 500,000 and net income of 75,000?

## Repository Structure

```text
.
├── app.py
├── .streamlit/
│   └── config.toml
├── src/
│   ├── document_ingestion.py
│   ├── text_preprocessing.py
│   ├── boundary_chunking.py
│   ├── token_chunking.py
│   ├── document_embeddings.py
│   ├── document_retrieval.py
│   ├── rag.py
│   ├── tool_calling.py
│   ├── agent_tools.py
│   ├── autonomous_agent.py
│   └── agent_report.py
├── experiments/
├── tests/
│   └── test_financial_tools.py
├── docs/
│   └── images/
├── data/
├── .env.example
├── .gitignore
├── environment.yml
├── README.md
└── DEVLOG.md
```

Earlier development experiments are retained in `experiments/` for technical reference. The application and preprocessing pipeline remain in `src/`.

## Current Limitations

- Financial table extraction may lose relationships
  between values, headings, and reporting periods.
- Retrieval errors can propagate through subsequent
  calculations and structured generation.
- Citation preservation and citation faithfulness
  are not guaranteed.
- Currency and other metadata may be omitted during
  structured generation.
- Autonomous tool selection remains probabilistic.
- API availability and rate limits constrain execution.
- Evaluation coverage is limited.
- The prototype is not designed for production
  financial decision-making.

## Future Improvements

- Structure-aware financial table extraction.
- Independent citation and factual verification.
- Financial unit and reporting-period consistency checks.
- Retrieval retry strategies and duplicate-call detection.
- Broader automated integration and end-to-end testing.
- Improved caching and API quota management.

## Development History

See [DEVLOG.md](DEVLOG.md) for development experiments,
engineering decisions, evaluation results, and
documented failure scenarios.

## Author

**Pegah Vaheb**

AI & Machine Learning Engineer

- [GitHub](https://github.com/pghvhb)

## License

The source code of this project is licensed under
the MIT License. See [LICENSE](LICENSE) for details.

Third-party libraries, models, and source documents
remain subject to their respective licenses and
copyright terms.

## Disclaimer

This is an independent AI engineering portfolio
project and is not affiliated with or endorsed by
Royal Bank of Canada.

Generated financial information and citations should
be independently verified before use.
