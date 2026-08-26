import unittest

from agent_loop import calculate, run


class AgentLoopTests(unittest.TestCase):
    def test_calculation(self):
        self.assertEqual(calculate("2 + 3"), "5")

    def test_rejects_code(self):
        with self.assertRaises(ValueError):
            calculate("__import__('os').system('whoami')")

    def test_tool_failure_is_bounded(self):
        answer, state = run("计算 2 / 0", {"calculate": calculate})
        self.assertIn("失败", answer)
        self.assertLessEqual(state.steps, 4)

    def test_unknown_task_does_not_call_tools(self):
        answer, state = run("讲个故事", {"calculate": calculate})
        self.assertIn("无法", answer)
        self.assertEqual(state.events, ["decision:final"])


if __name__ == "__main__":
    unittest.main()
