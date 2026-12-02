# Lecture 3.1 — Retrieval, Tool Calling, and Agent Loops

Beginner-friendly Python examples for the FDE Interview Prep lecture.

## Files
- `demos/retrieval_demo.py`: keyword retrieval over a tiny in-memory document set.
- `demos/tool_calling_demo.py`: local tool registry and order-status lookup.
- `demos/agent_loop_demo.py`: deterministic, bounded agent-loop simulation.
- `demos/production_controls_demo.py`: allowlisting, argument validation, permission checks, timeout/retry patterns, and JSONL event logging.
- `tests/test_demos.py`: automated tests.

## Requirements
Python 3.10+; standard library only. No API key, model, database, or internet required.

## Run on Windows (VS Code terminal)
```bash
python -m venv .venv
.venv\Scripts\activate
python demos/retrieval_demo.py
python demos/tool_calling_demo.py
python demos/agent_loop_demo.py
python demos/production_controls_demo.py
```

Run tests:
```bash
python -m unittest discover -s tests -v
```

## Teaching limitations
- Retrieval is keyword matching, not semantic search or full RAG. No embeddings, vector database, chunking, or LLM.
- Tool calling demonstrates application-side dispatch. The tool is selected explicitly; no LLM selects it.
- The agent loop is deterministic. Its planner is hardcoded, not an LLM-powered agent.
- Production controls use a local mock service, not a real customer API. The timeout example checks elapsed time after a synchronous call; production network clients should enforce timeouts at the HTTP-client level.
