# Agentic AI for Financial Document Analysis

A portfolio project building an LLM agent that answers questions about the RBC annual report, cites source pages, and uses a calculator for financial metrics.

## Current progress

- LLM integration, structured financial extraction, and validated calculator tool calling are implemented.
- The RBC 2025 annual report was extracted and cleaned. The saved chunking run produced 1,795 chunks with source page references. All fit the embedding model's 256-token limit.
- Embeddings and cosine similarity were explored on sample sentences. Full-report embeddings remain pending.

## Remaining roadmap

1. **Full-report embeddings.** Generate and save one vector per chunk with its ID and source page.
2. **Retrieval.** Return the most relevant chunks for a question using cosine similarity.
3. **Grounded RAG.** Answer from the retrieved text, cite report pages, and say when the evidence is insufficient.
4. **Agent workflow.** Connect retrieval and the existing validated calculator in a small LangGraph workflow.
5. **Minimal evaluation.** Check a small set of questions for correct answers, citations, calculations, and handling of missing evidence.
6. **Publish.** Add a short demo, setup instructions, and evaluation results to the GitHub repository.

## Reproduce the document processing

Create the environment with `conda env create -f environment.yml` and activate it with `conda activate agentic_ai`. Place the RBC 2025 annual report PDF at `data/rbc_2025_annual_report.pdf`. From the repository root, run:

```sh
python src/document_ingestion.py
python src/text_preprocessing.py
python src/boundary_chunking.py
python src/token_chunking.py
```

The first token-chunking run uses the all-MiniLM-L6-v2 model and may need to download it. The report PDF and generated data are kept locally. For the LLM examples, copy `.env.example` to `.env` and fill in your own credentials.

See [DEVLOG.md](DEVLOG.md) for development notes.
