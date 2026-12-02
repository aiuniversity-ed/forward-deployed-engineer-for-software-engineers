import json, unittest
from pathlib import Path
from evaluator import evaluate_rules, evaluate_dataset, rule_pass_rate
from regression import compare_results
CASES=json.loads((Path(__file__).parents[1]/"data/test_cases.json").read_text())
class TestEvaluation(unittest.TestCase):
    def test_valid_answer_passes(self): self.assertTrue(evaluate_rules(CASES[0],CASES[0]["sample_answer"]).passed)
    def test_missing_source_fails(self): self.assertFalse(evaluate_rules(CASES[0],"Unused items can be returned within 30 days.").source_present)
    def test_prohibited_promise_fails(self):
        answer="Your refund is guaranteed. 30 days. Contact support. [S1]"
        self.assertFalse(evaluate_rules(CASES[1],answer).passed)
    def test_sample_suite_pass_rate(self):
        answers={c["id"]:c["sample_answer"] for c in CASES}
        self.assertEqual(rule_pass_rate(evaluate_dataset(CASES,answers)),100.0)
    def test_regression_and_improvement(self):
        r=compare_results([{"id":"A","passed":True},{"id":"B","passed":False}],
                         [{"id":"A","passed":False},{"id":"B","passed":True}])
        self.assertEqual(r["regressions"],["A"]); self.assertEqual(r["improvements"],["B"])
if __name__=="__main__": unittest.main()
