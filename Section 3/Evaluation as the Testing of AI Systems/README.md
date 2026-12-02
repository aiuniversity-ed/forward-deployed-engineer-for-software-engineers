# Lecture 3.3 — Evaluation as the Testing of AI Systems

A hands-on e-commerce support assistant evaluation lab.

## Included
- `data/test_cases.json`: labelled test set with expected behaviour, evidence, required terms and sample answers.
- `evaluator.py`: rule-based checks and pass-rate metric.
- `judge.py`: optional LLM-as-judge using a local Ollama model.
- `regression.py`: compares current results with a baseline.
- `app.py`: Streamlit UI to edit answers, run checks, inspect failures and call the optional judge.
- `tests/`: automated unit tests.

## Windows setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Optional judge
Install/start Ollama, then run `ollama pull llama3.2`. Keep Ollama running, select `llama3.2` in the app, and click **Run optional Ollama judge**. Rule-based evaluation works without Ollama or an API key.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Teaching limitations
This is a small deterministic teaching project, not a production evaluation platform. String matching is not proof of correctness. LLM judge scores are advisory and can be wrong. The baseline is illustrative, not a measured production baseline. No real store, order database, or production AI assistant is connected.
