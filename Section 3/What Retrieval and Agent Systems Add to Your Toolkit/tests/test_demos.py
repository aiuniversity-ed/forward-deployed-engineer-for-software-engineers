import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from demos.retrieval_demo import DOCUMENTS, retrieve
from demos.tool_calling_demo import dispatch_tool
from demos.agent_loop_demo import run_agent
from demos.production_controls_demo import execute_with_controls, PermissionDenied

class DemoTests(unittest.TestCase):
    def test_retrieval_finds_refund_document(self):
        self.assertTrue(any("Refunds" in x for x in retrieve("How long does a refund take?", DOCUMENTS)))
    def test_unrelated_query_returns_empty(self):
        self.assertEqual(retrieve("weather forecast", DOCUMENTS), [])
    def test_tool_dispatch(self):
        self.assertEqual(dispatch_tool("get_order_status", {"order_id": "12345"}), "Shipped")
    def test_unknown_tool_rejected(self):
        with self.assertRaises(ValueError):
            dispatch_tool("unknown", {})
    def test_agent_loop(self):
        self.assertEqual(run_agent(3), "Your order has been shipped.")
    def test_agent_step_limit(self):
        self.assertIn("maximum steps reached", run_agent(1))
    def test_authorized_production_mock(self):
        self.assertEqual(execute_with_controls("get_order_status", {"order_id": "12345", "user_id": "user-1"})["status"], "Shipped")
    def test_unauthorized_order_blocked(self):
        with self.assertRaises(PermissionDenied):
            execute_with_controls("get_order_status", {"order_id": "12345", "user_id": "user-2"})

if __name__ == "__main__":
    unittest.main()
