"""Evals: run a 50-question benchmark against the RAG-from-scratch system.
Metrics: retrieval hit@1, hit@3, answer keyword accuracy. Writes report."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "rag-from-scratch"))
from rag import RAG

def run():
    rag = RAG()
    questions = json.load(open(os.path.join(os.path.dirname(__file__), "questions.json")))
    rows, hit1, hit3, kw_ok = [], 0, 0, 0
    for q in questions:
        r = rag.answer(q["question"], k=3)
        docs = r["citations"]
        h1 = bool(docs and docs[0] == q["expected_doc"])
        h3 = q["expected_doc"] in docs
        context = " ".join(h[2] for h in r["hits"]).lower()
        kw = q["expected_keyword"] in (r["answer"] + " " + context).lower()
        hit1 += h1; hit3 += h3; kw_ok += kw
        rows.append({**q, "retrieved": docs, "answer": r["answer"],
                     "hit_at_1": h1, "hit_at_3": h3, "keyword_ok": kw})
    n = len(questions)
    summary = {"total": n, "hit_at_1": round(hit1 / n, 3),
               "hit_at_3": round(hit3 / n, 3), "keyword_accuracy": round(kw_ok / n, 3)}
    report = {"summary": summary, "results": rows}
    with open(os.path.join(os.path.dirname(__file__), "eval_report.json"), "w") as f:
        json.dump(report, f, indent=1)
    lines = ["# RAG Eval Report (50 questions)", "",
             f"- Retrieval hit@1: **{summary['hit_at_1']:.0%}** ({hit1}/{n})",
             f"- Retrieval hit@3: **{summary['hit_at_3']:.0%}** ({hit3}/{n})",
             f"- Answer keyword accuracy: **{summary['keyword_accuracy']:.0%}** ({kw_ok}/{n})", "",
             "## Failures (hit@1 miss)"]
    fails = [r for r in rows if not r["hit_at_1"]]
    lines += [f"- {r['question']} -> got {r['retrieved']}, expected {r['expected_doc']}" for r in fails] or ["- none"]
    with open(os.path.join(os.path.dirname(__file__), "EVAL_REPORT.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print(json.dumps(summary, indent=1))
    return summary

if __name__ == "__main__":
    run()
