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
