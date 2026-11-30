# TalentLens AI — grounded knowledge assistant

A runnable AI-engineering portfolio project demonstrating document ingestion from a curated local corpus, BM25 retrieval, evidence extraction, source citations, confidence labels, API validation, and automated tests. It intentionally does **not** pretend to be an LLM: answers are assembled from retrieved source text, so the demo works without paid API keys and does not invent model capabilities.

## Features
- FastAPI service with `/health`, `/documents`, and `/ask` endpoints
- BM25 ranked retrieval over a small, editable JSON knowledge base
- Source IDs and relevance scores returned with every grounded answer
- Low-confidence / no-match fallback rather than fabricated answers
- Input validation and tests for retrieval, citations, and unknown questions

## Run locally
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs for interactive API docs. Check http://127.0.0.1:8000/health.

## Run tests
```bash
pytest -q
```

## Example request
```bash
curl -X POST http://127.0.0.1:8000/ask -H "Content-Type: application/json" -d '{"question":"How should API tokens be stored?","top_k":3}'
```

## Architecture
`Question → validation → BM25 retrieval → evidence sentence selection → cited response`

## Evaluation
The included tests check service health, a known retrieval query with a source citation, and a no-match query that must not return invented sources. Run `pytest -q` and `python evaluate.py` for a small Recall@3 smoke set. The score is calculated at runtime from the bundled sample corpus; it is not a general-purpose benchmark.

## Scope and next steps
The bundled corpus is synthetic sample documentation, not real company data. For a production extension: add PDF/HTML ingestion, hybrid lexical + embedding retrieval, reranking, user authentication, rate limits, observability, and a separately evaluated LLM generation layer with prompt-injection defenses.

## Resume-safe description
Built a FastAPI knowledge assistant using BM25 retrieval, evidence extraction, confidence-based fallback, source citations, request validation, and automated API tests. Designed it to run locally without paid API credentials.
