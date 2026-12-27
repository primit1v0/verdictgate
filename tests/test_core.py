import unittest

from agentgate import ActionRequest, Evidence, Policy, Verdict, evaluate


class EvaluateTests(unittest.TestCase):
    def test_low_risk_can_pass_without_evidence(self) -> None:
        decision = evaluate(ActionRequest(action="read.public_page", risk="low"))
        self.assertEqual(decision.verdict, Verdict.PASS)

    def test_medium_risk_requires_verified_evidence(self) -> None:
        decision = evaluate(ActionRequest(action="update.document", risk="medium"))
        self.assertEqual(decision.verdict, Verdict.FIX)

    def test_high_risk_escalates_without_human_approval(self) -> None:
        request = ActionRequest(
            action="deploy.release",
            risk="high",
            evidence=(Evidence("ci", "synthetic-run-123", True),),
        )
        self.assertEqual(evaluate(request).verdict, Verdict.ESCALATE)

    def test_high_risk_passes_with_evidence_and_approval(self) -> None:
        request = ActionRequest(
            action="deploy.release",
            risk="high",
            evidence=(Evidence("ci", "synthetic-run-123", True),),
            human_approved=True,
        )
        self.assertEqual(evaluate(request).verdict, Verdict.PASS)

    def test_empty_policy_cannot_remove_safety_floors(self) -> None:
        policy = Policy(frozenset(), frozenset())
        request = ActionRequest(action="transfer.funds", risk="critical")
        self.assertEqual(evaluate(request, policy).verdict, Verdict.FIX)
        approved = ActionRequest(
            action="transfer.funds", risk="critical", human_approved=True
        )
        self.assertEqual(evaluate(approved, policy).verdict, Verdict.FIX)

    def test_policy_risk_levels_are_normalized(self) -> None:
        policy = Policy(frozenset({"HIGH"}), frozenset({"HIGH"}))
        request = ActionRequest(
            action="deploy.release",
            risk="high",
            evidence=(Evidence("ci", "synthetic-run-123", True),),
        )
        self.assertEqual(evaluate(request, policy).verdict, Verdict.ESCALATE)

    def test_policy_rejects_unknown_risk_levels(self) -> None:
        with self.assertRaises(ValueError):
            Policy(frozenset({"hihg"}), frozenset())

    def test_invalid_request_requires_fix(self) -> None:
        decision = evaluate(ActionRequest(action="", risk="unknown"), Policy())
        self.assertEqual(decision.verdict, Verdict.FIX)
        self.assertEqual(len(decision.reasons), 2)


if __name__ == "__main__":
    unittest.main()
