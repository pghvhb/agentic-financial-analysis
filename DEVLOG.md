# Development Log

## November 30 – December 1, 2026

### Development Environment
- Configured an isolated Conda environment with Python 3.11.
- Established secure GitHub SSH authentication.
- Configured dependency management and credential protection.

### LLM Integration
- Integrated Groq API using the OpenAI-compatible SDK.
- Successfully executed inference using GPT-OSS-20B.
- Implemented provider-independent configuration.
- Experimented with temperature and token usage.

### Structured Financial Information Extraction
- Implemented JSON Schema-based constrained decoding.
- Implemented strict Pydantic validation.
- Disabled unwanted type coercion.
- Rejected unexpected fields and non-finite financial values.
- Introduced nullable fields and semantic constraints.

### Evaluation Findings
- Successfully handled missing financial figures.
- Successfully handled ambiguous currency symbols.
- Identified semantic errors that passed schema validation.
- Improved schema design and extraction instructions.
- Improved field-level accuracy from 50% to 100%
  on one synthetic incomplete-document test.

### Limitations
- Evaluation dataset is currently small and synthetic.
- Schema compliance does not guarantee factual accuracy.
- Financial amounts currently use floating-point representation.
- The individual effects of schema and prompt changes
  have not been isolated.


## December 1–3, 2026

### Tool Calling
- Implemented a deterministic financial calculation tool.
- Defined function schemas using JSON Schema.
- Implemented automatic LLM tool selection.
- Validated tool arguments using strict Pydantic models.
- Restricted execution to explicitly authorized functions.
- Implemented tool execution and error propagation.
- Completed the two-stage tool-calling workflow.

### Behavioural Evaluation
- Verified correct net profit margin calculations.
- Verified that conceptual questions do not require tools.
- Verified appropriate handling of missing financial inputs.
- Tested division-by-zero error handling.
- Verified correct interpretation of negative net income.

### Findings and Limitations
- Correct tool execution does not guarantee accurate
  final response generation.
- Improved system instructions reduced misleading
  mathematical interpretations in the observed test.
- Prompt engineering alone cannot guarantee reliability.
- Architectural safeguards are needed for critical errors.
- Current implementation supports a fixed two-stage
  workflow rather than iterative autonomous execution.
- Behavioural tests are currently manual and limited.

### Phase 1 Status
Completed LLM fundamentals, structured information
extraction, strict validation, and basic tool calling.

## December 11, 2026

- The saved extraction and cleaning outputs each contain 246 report pages. Boundary-based chunking produced 1,595 chunks, and token-aware chunking produced 1,795.
- Recounted tokens offline using the cached all-MiniLM-L6-v2 tokenizer, including special tokens. Every saved chunk has a unique ID and a source page number, and lengths range from 15 to 256 tokens.
- The embedding experiment uses three sample sentences to explore cosine similarity. No full-report embedding artifact was found in the checkout.
- Chunk boundaries can split financial table rows. Check citations and numerical values against the source during retrieval and answer evaluation.

## December 11, 2026 — RAG Implementation and Evaluation

### Document Embeddings

- Generated embeddings for all 1,795 validated document chunks.
- Used the pretrained all-MiniLM-L6-v2 embedding model.
- Generated a normalized embedding matrix with shape (1795, 384).
- Executed embedding inference locally using CPU-based processing.
- Persisted embeddings using NumPy's binary file format.
- Eliminated the need to regenerate document embeddings for every query.

### Semantic Retrieval

- Implemented query embedding generation.
- Implemented cosine similarity-based document retrieval.
- Ranked document chunks by relevance.
- Preserved source page numbers and chunk metadata.
- Investigated query sensitivity and semantic retrieval failures.

### RAG Integration

- Connected document retrieval to the generative LLM.
- Constructed prompts using retrieved financial evidence.
- Implemented PDF page citation generation.
- Instructed the model to acknowledge insufficient information.
- Configured tokenizer parallelism to avoid multiprocessing warnings.

### Baseline Evaluation

Evaluated five financial questions:

- 2025 net income: correct rounded figure.
- 2025 total revenue: incorrect segment-level figure.
- 2024–2025 net income comparison: incorrect segment-level figure.
- 2025 CET1 ratio: correct.
- 2030 net income: correctly acknowledged unavailable information.

Baseline answer accuracy: 3/5 (60%).

### Retrieval Failure Analysis

- Identified failures in distinguishing consolidated financial results from individual business segment results.
- Inspected retrieved context to distinguish retrieval failures from generation failures.
- Identified missing section headings and fragmented financial tables as contributing limitations.
- Confirmed that correct similarity calculations do not guarantee relevant retrieval.

### Query Rewriting

- Implemented automatic LLM-based query rewriting.
- Incorporated financial terminology into search queries.
- Preserved the original question for final answer generation.
- Improved retrieval of consolidated financial statements.
- Identified limitations of prompt-based improvements alone.

### Hybrid Retrieval

- Integrated BM25 keyword search.
- Combined semantic and keyword rankings using Reciprocal Rank Fusion.
- Used an initial RRF constant of 60.
- Reused existing document embeddings without regeneration.
- Successfully resolved previously observed financial retrieval failures.

### Final Regression Testing

All five manual answer tests passed:

- 2025 total revenue: CAD 66.605 billion.
- 2025 net income: CAD 20.369 billion.
- 2024–2025 net income increase: CAD 4.129 billion, approximately 25.4%.
- 2025 CET1 ratio: 13.5%.
- 2030 net income: correctly acknowledged unavailable information.

Final observed answer accuracy: 5/5 (100%).

### Findings and Limitations

- Hybrid retrieval improved the observed results on the manual test set.
- Query rewriting helped locate relevant financial statements.
- Similarity scores should not be interpreted as probabilities of correctness.
- Grounded generation depends on retrieving sufficient and relevant evidence.
- The evaluation dataset is small and was reused during development.
- The individual effects of retrieval and prompt improvements have not been fully isolated.
- Not all generated citations have been independently verified.
- Financial table structure and numerical context remain areas for future improvement.

### Phase 2 Status

Completed a functional end-to-end RAG prototype with hybrid retrieval, financial question answering, and source citation generation.

Next phase: autonomous AI agent development using LangGraph.

## December 14–15, 2026 — Autonomous AI Agent Development

### LangGraph Integration

- Configured LangGraph within the existing Conda environment.
- Implemented stateful graph execution using nodes, edges, and conditional edges.
- Integrated the existing RAG pipeline into a graph node.
- Implemented LLM-based routing between general financial questions and document-specific questions.

### Financial Tool Integration

- Refactored the existing financial calculator to support reusable imports.
- Registered financial document search and profit margin calculation tools.
- Reused strict Pydantic argument validation.
- Integrated the Groq-hosted LLM through LangChain's OpenAI-compatible interface.

### Autonomous Tool Execution

- Implemented iterative tool execution using LangGraph.
- Maintained conversation and tool execution history using MessagesState.
- Enabled autonomous tool selection and sequential execution.
- Configured recursion limits to constrain graph execution.
- Successfully demonstrated document retrieval followed by financial calculation.

### Financial Accuracy and Error Propagation

- Identified an incorrect profit margin caused by the retrieval component using gross interest income instead of reported total revenue.
- Confirmed that correct deterministic calculations can still produce incorrect financial answers when supplied with inaccurate inputs.
- Refined financial extraction instructions to prioritize explicitly reported metrics.
- Improved source citation preservation across tool calls.

### Error Handling

- Identified an unhandled division-by-zero exception during tool execution.
- Implemented exception handling within the calculator tool.
- Successfully returned calculation errors to the agent without terminating the application.
- Verified that the agent communicated the calculation failure without inventing a result.

### Structured Financial Reports

- Integrated structured output generation with autonomous agent execution.
- Implemented strict Pydantic schema validation.
- Standardized currency and financial units using Literal constraints.
- Preserved financial figures and source page references.
- Successfully generated machine-readable JSON financial reports.

### Manual Evaluation Results

- Multi-tool financial analysis: successfully calculated RBC's 2025 net profit margin of 30.58%.
- Calculator-only execution: successfully calculated a 15% profit margin.
- Invalid calculation: correctly handled zero revenue without crashing following error-handling improvements.
- Missing financial information: correctly declined to provide unavailable 2030 financial figures without inventing values.
- Structured report generation: successfully produced schema-compliant financial data.

### Findings and Limitations

- Autonomous tool execution does not guarantee factual accuracy.
- Retrieval errors can propagate through subsequent tool calls.
- Deterministic calculation and schema validation improve reliability but do not independently verify source information.
- Tool selection remains probabilistic.
- Prompt-based improvements were evaluated on a limited set of repeated questions.
- Not all source citations have been independently verified.
- Broader automated evaluation and exception handling remain future improvements.

### Phase 3 Status

Completed a functional autonomous financial analysis agent using LangGraph, hybrid document retrieval, iterative tool execution, deterministic calculations, and structured financial report generation.

Next phase: final evaluation, automated testing, documentation, and portfolio preparation.