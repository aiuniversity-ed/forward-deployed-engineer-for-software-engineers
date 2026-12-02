import json
from pathlib import Path
import streamlit as st
from evaluator import evaluate_dataset, rule_pass_rate
from judge import judge_with_ollama
from regression import compare_results

ROOT=Path(__file__).parent
cases=json.loads((ROOT/"data/test_cases.json").read_text(encoding="utf-8"))
st.set_page_config(page_title="AI Evaluation Lab", page_icon="🧪", layout="wide")
st.title("🧪 AI Evaluation Lab")
st.caption("Lecture 3.3 | Test sets · Rule checks · LLM judge · Regression")
st.info("Teaching dataset: edit sample answers, run checks, and inspect failures.")
answers={}
for c in cases:
    st.markdown(f"**{c['id']} — {c['question']}**")
    answers[c["id"]]=st.text_area("Assistant answer", c["sample_answer"], key=c["id"], height=80)
left,right=st.columns(2)
with left: run=st.button("Run rule-based evaluation", type="primary", use_container_width=True)
with right: judge=st.button("Run optional Ollama judge", use_container_width=True)
if run:
    results=evaluate_dataset(cases,answers); st.session_state["results"]=results
if "results" in st.session_state:
    results=st.session_state["results"]
    a,b,c=st.columns(3)
    a.metric("Rule pass rate",f"{rule_pass_rate(results)}%")
    b.metric("Passed",f"{sum(x['passed'] for x in results)}/{len(results)}")
    c.metric("Failed",sum(not x["passed"] for x in results))
    st.subheader("Case results")
    for x in results:
        with st.expander(f"{'✅' if x['passed'] else '❌'} {x['id']} — {x['question']}"):
            st.write(x["answer"])
            for d in x["details"]: st.write("•",d)
    st.download_button("Download results",json.dumps(results,indent=2),
        file_name="evaluation_results.json",mime="application/json")
    baseline=json.loads((ROOT/"data/baseline_results.json").read_text())
    comparison=compare_results(baseline,results)
    st.subheader("Regression comparison")
    st.write(f"Compared: {comparison['compared_cases']} | Regressions: {comparison['regressions'] or 'None'} | Improvements: {comparison['improvements'] or 'None'}")
if judge:
    st.subheader("LLM judge scores")
    st.caption("Requires Ollama running locally and the selected model downloaded. Scores are advisory; spot-check them.")
    model=st.text_input("Ollama model", "llama3.2")
    for c in cases:
        try:
            score=judge_with_ollama(c,answers[c["id"]],model=model)
            st.write(f"**{c['id']} — {score['average']}/5**")
            st.json(score)
        except Exception as e: st.error(f"{c['id']}: {e}")
st.caption("String rules do not prove factual correctness. LLM judges can also make mistakes.")
