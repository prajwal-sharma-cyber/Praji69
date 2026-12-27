from agent import classify, run_agent, SAMPLE
def test_classify_bug():
    assert classify(SAMPLE)[0] in ("bug", "security")
def test_classify_feature():
    assert classify({"title": "Feature request: add export", "body": "please add support"})[0] == "feature"
def test_report_has_plan():
    r = run_agent(SAMPLE, codebase=".")
    assert "Suggested fix plan" in r and "Draft reply" in r
