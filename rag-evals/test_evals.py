import json
from run_evals import run
def test_fifty_questions():
    assert len(json.load(open("questions.json"))) == 50
def test_eval_score():
    s = run()
    assert s["hit_at_3"] >= 0.8 and s["keyword_accuracy"] >= 0.8
