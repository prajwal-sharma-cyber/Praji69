# RAG From Scratch

## What it does
Retrieval-Augmented Generation with **zero frameworks** (no LangChain): document chunking, hand-built TF-IDF embeddings, cosine-similarity retrieval, and extractive answers with citations. Corpus: 10 cybersecurity knowledge docs (phishing, MFA, SOC triage, incident response, IAM, GRC, etc.).

## How to access this project
```bash
git clone https://github.com/prajwal-sharma-cyber/Praji69.git
cd Praji69/rag-from-scratch
```

## Requirements
- Python 3.9+ (standard library only — nothing to install, no API keys)

## Ask a question
```bash
python3 rag.py "How do I stop phishing credential theft?"
```

## Sample output
```
Q: How do I stop phishing credential theft?
A: Number matching helps stop MFA fatigue.
Sources: ['mfa', 'soc-triage', 'phishing']
  [0.224] mfa: user approves. Number matching helps stop MFA fatigue....
  [0.201] soc-triage: ticket. Mean time to respond measures how fast the team acts....
  [0.198] phishing: an email link. Report phishing to the security team....
```
Each result shows its cosine-similarity score, source doc, and the retrieved chunk, so you can verify the answer against its citations.

## Run the tests
```bash
python3 -m pytest test_rag.py -v
```

## Measured quality
See the companion [rag-evals](../rag-evals/) project: 50 questions, 86% retrieval hit@1, 98% hit@3, 98% answer keyword accuracy.


## Demo video

▶️ [Watch the RAG From Scratch demo](demo/index.html) — 32s vertical demo with real run output (download/open the HTML player, or view the MP4 in your_files copy).
