# RAG Evals — 50-Question Benchmark

## What it does
An evaluation harness for the [RAG-from-scratch](../rag-from-scratch/) system: 50 questions across 10 cybersecurity docs, scoring retrieval hit@1, hit@3, and answer keyword accuracy, with a failure report showing exactly which questions missed and why.

## How to access this project
```bash
git clone https://github.com/prajwal-sharma-cyber/Praji69.git
cd Praji69/rag-evals
```

## Requirements
- Python 3.9+ (standard library only — nothing to install, no API keys)

## Run the evals
```bash
python3 run_evals.py
```
This prints the scores and writes `EVAL_REPORT.md` + `eval_report.json`.

## Sample output / current scores
```
# RAG Eval Report (50 questions)

- Retrieval hit@1: **86%** (43/50)
- Retrieval hit@3: **98%** (49/50)
- Answer keyword accuracy: **98%** (49/50)
```
Failures are listed in `EVAL_REPORT.md`, e.g. "What does containment do?" retrieving `iam` ahead of the expected `incident-response` doc.

## Run the tests
```bash
python3 -m pytest test_evals.py -v
```


## Demo video

▶️ [Watch the RAG Evals demo](demo/index.html) — 32s vertical demo with real run output (download/open the HTML player, or view the MP4 in your_files copy).
