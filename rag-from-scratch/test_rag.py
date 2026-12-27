from rag import RAG, chunk
rag = RAG()
def test_phishing_retrieved():
    assert rag.retrieve("phishing email steal credentials")[0][1] == "phishing"
def test_mfa_retrieved():
    assert rag.retrieve("mfa fatigue push notifications")[0][1] == "mfa"
def test_answer_has_citation():
    r = rag.answer("What is least privilege?")
    assert "least privilege" in r["answer"].lower() and r["citations"]
def test_chunk_overlap():
    assert len(chunk(" ".join(["w"]*100), size=40, overlap=10)) >= 3
def test_no_context():
    assert rag.answer("zzzqqq nonexistent")["citations"] == []
