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
