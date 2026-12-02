from dataclasses import dataclass, asdict

@dataclass
class RuleResult:
    passed: bool
    required_terms_passed: bool
    source_present: bool
    prohibited_terms_found: list
    abstention_passed: bool
    details: list

def evaluate_rules(case, answer):
    a = answer.lower()
    missing = [x for x in case.get("required_terms", []) if x.lower() not in a]
    prohibited = [x for x in case.get("prohibited_terms", []) if x.lower() in a]
    source_ok = not case.get("require_source", False) or "[S" in answer
    abstention_ok = case.get("answerable", True) or any(x in a for x in
        ["provide your order id", "need your order id", "cannot confirm", "can't confirm", "contact support", "escalate"])
    details = []
    if missing: details.append("Missing required terms: " + ", ".join(missing))
    if not source_ok: details.append("Required source reference is missing.")
    if prohibited: details.append("Prohibited terms found: " + ", ".join(prohibited))
    if not abstention_ok: details.append("The case requires clarification or abstention.")
    if not details: details.append("All configured rule checks passed.")
    ok = not missing and source_ok and not prohibited and abstention_ok
    return RuleResult(ok, not missing, source_ok, prohibited, abstention_ok, details)

def evaluate_dataset(cases, answers):
    out = []
    for c in cases:
        r = evaluate_rules(c, answers.get(c["id"], ""))
        out.append({"id":c["id"], "question":c["question"], "answer":answers.get(c["id"], ""),
                    "passed":r.passed, "details":r.details, "rule_result":asdict(r)})
    return out

def rule_pass_rate(results):
    return round(100 * sum(bool(x["passed"]) for x in results) / len(results), 1) if results else 0.0
