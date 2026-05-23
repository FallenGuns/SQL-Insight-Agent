import unittest

from sql_insight_agent.agent import SQLInsightWorkflow
from sql_insight_agent.validator import SQLSafetyValidator


class SQLInsightAgentTest(unittest.TestCase):
    def test_monthly_revenue(self):
        workflow = SQLInsightWorkflow()
        result = workflow.run("What is monthly revenue by month?")
        self.assertTrue(result.validation["passed"])
        self.assertTrue(result.rows)
        self.assertIn("SQL Insight Report", result.report)

    def test_top_products(self):
        workflow = SQLInsightWorkflow()
        result = workflow.run("Which products have the highest revenue?")
        self.assertEqual(result.plan["intent"], "top_products")
        self.assertTrue(result.rows[0]["revenue"] >= result.rows[-1]["revenue"])

    def test_validator_blocks_mutation(self):
        validation = SQLSafetyValidator().run("DROP TABLE orders")
        self.assertFalse(validation.passed)
        self.assertTrue(validation.errors)


if __name__ == "__main__":
    unittest.main()
