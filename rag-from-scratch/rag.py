"""RAG from scratch: chunking -> TF-IDF embeddings (hand-built) -> cosine
retrieval -> extractive answer with citations. No LangChain, no vector DB."""
import math, re
from collections import Counter

STOP = set("the a an and or of to in is are for on with as by at from".split())
def tokens(text): return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP]

DOCS = {
 "soc-triage": "SOC triage means reviewing alerts, checking severity, enriching with context, and escalating true positives. Analysts document every step in the ticket. Mean time to respond measures how fast the team acts.",
 "phishing": "Phishing emails impersonate trusted senders to steal credentials. Check the sender domain, hover over links, and never enter passwords from an email link. Report phishing to the security team.",
 "mfa": "Multi factor authentication adds a second proof of identity beyond a password. MFA fatigue attacks spam push notifications until a user approves. Number matching helps stop MFA fatigue.",
 "passwords": "Strong passwords are long, unique, and stored in a password manager. Password spraying tries common passwords against many accounts. Lockout policies slow brute force attacks.",
 "incident-response": "Incident response follows prepare, detect, contain, eradicate, recover, and lessons learned. Containment isolates affected hosts before eradication. Evidence should be preserved before rebuilding systems.",
 "siem": "A SIEM collects logs from endpoints, servers, and cloud services. Detection rules alert on suspicious patterns like impossible travel. Tuning rules reduces false positives for analysts.",
 "vuln-management": "Vulnerability management scans systems, prioritises by severity and exposure, and tracks patching. Critical vulnerabilities on internet facing systems are patched first. Rescans verify remediation.",
 "iam": "Identity and access management controls who can access what. Least privilege gives users only the access they need. Access reviews remove stale permissions regularly.",
 "network-security": "Network segmentation limits lateral movement between systems. Firewalls filter traffic by rules, ports, and protocols. Wireshark captures packets for traffic analysis.",
 "grc": "Governance risk and compliance aligns security with business goals. Risk registers track threats, likelihood, and impact. Policies define expected behaviour and controls.",
}

def chunk(text, size=40, overlap=10):
    words = text.split(); out = []
    step = max(size - overlap, 1)
    for i in range(0, len(words), step):
        out.append(" ".join(words[i:i+size]))
        if i + size >= len(words): break
    return out

class RAG:
    def __init__(self, docs=DOCS):
        self.chunks = []  # (doc_id, text)
        for doc_id, text in docs.items():
            for c in chunk(text, size=25, overlap=5):
                self.chunks.append((doc_id, c))
        df = Counter()
        self.tf = []
        for _, c in self.chunks:
            counts = Counter(tokens(c)); self.tf.append(counts)
            df.update(counts.keys())
        n = len(self.chunks)
        self.idf = {t: math.log((n + 1) / (df[t] + 1)) + 1 for t in df}
        self.vecs = [self._vec(c) for c in self.tf]

    def _vec(self, counts):
        v = {t: (1 + math.log(c)) * self.idf.get(t, 1.0) for t, c in counts.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {t: x / norm for t, x in v.items()}

    def retrieve(self, query, k=3):
        qv = self._vec(Counter(tokens(query)))
        scored = []
        for (doc_id, text), vec in zip(self.chunks, self.vecs):
            score = sum(qv.get(t, 0) * w for t, w in vec.items())
            scored.append((score, doc_id, text))
        return sorted(scored, reverse=True)[:k]

    def answer(self, query, k=3):
        hits = [h for h in self.retrieve(query, k) if h[0] > 0]
        if not hits:
            return {"answer": "No relevant context found.", "citations": [], "hits": []}
        # extractive answer: best sentence from top hit, with citation
        sentences = re.split(r"(?<=[.!?])\s+", hits[0][2])
        qt = set(tokens(query))
        best = max(sentences, key=lambda s: len(qt & set(tokens(s))))
        return {"answer": best, "citations": [h[1] for h in hits], "hits": hits}

if __name__ == "__main__":
    import sys
    rag = RAG()
    q = " ".join(sys.argv[1:]) or "How do I stop phishing credential theft?"
    r = rag.answer(q)
    print("Q:", q); print("A:", r["answer"]); print("Sources:", r["citations"])
    for score, doc, text in r["hits"]:
        print(f"  [{score:.3f}] {doc}: {text[:90]}...")
