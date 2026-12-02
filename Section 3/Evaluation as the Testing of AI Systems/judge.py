import json
import requests

PROMPT = """Evaluate this customer-support answer. Score correctness, relevance,
groundedness, completeness from 1 to 5. Do not reward unsupported claims.
Return JSON only: {{ "correctness": 1, "relevance": 1, "groundedness": 1,
"completeness": 1, "explanation": "short reason" }}.
Question: {question}
Reference answer: {reference_answer}
Generated answer: {generated_answer}
Evidence: {evidence}
"""

def judge_with_ollama(case, answer, model="llama3.2", base_url="http://localhost:11434"):
    prompt = PROMPT.format(question=case["question"],
        reference_answer=case.get("reference_answer",""), generated_answer=answer,
        evidence=case.get("evidence",""))
    response = requests.post(base_url.rstrip("/") + "/api/generate",
        json={"model":model,"prompt":prompt,"stream":False,"format":"json"}, timeout=90)
    response.raise_for_status()
    scores = json.loads(response.json().get("response","{}"))
    keys = ["correctness","relevance","groundedness","completeness"]
    result = {k:max(1,min(5,int(scores[k]))) for k in keys}
    result["average"] = round(sum(result.values())/4, 2)
    result["explanation"] = str(scores.get("explanation",""))
    return result
