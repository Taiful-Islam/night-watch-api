from fastapi.testclient import TestClient
from app.main import app
from app.main import evaluate_condition


def test_health():
    r = TestClient(app).get("/health")
    assert r.status_code == 200 and r.json() == {"status": "ok"}


def test_missing_neq_is_false_and_not_makes_true():
    assert not evaluate_condition({"fact": "missing", "op": "neq", "value": 1}, {})
    assert evaluate_condition({"not": {"fact": "missing", "op": "neq", "value": 1}}, {})


def test_contains_any_normalizes_case():
    condition = {"fact": "event.memo", "op": "contains_any", "value": [" bonus "]}
    assert evaluate_condition(condition, {"event.memo": "INVEST BONUS"}) is False
    assert evaluate_condition({"fact": "event.memo", "op": "contains_any", "value": ["bonus"]},
                             {"event.memo": "INVEST BONUS"})
