"""Apna GPT - a tiny character-level GPT built from scratch in NumPy.
Karpathy-style architecture: token+position embeddings, causal self-attention,
MLP block, residual connections, Adam training, autoregressive generation.
No PyTorch - forward AND backward passes are written by hand.
"""
import numpy as np

class TinyGPT:
    def __init__(self, vocab_size, d=32, block=32, hidden=64, seed=42):
        rng = np.random.default_rng(seed)
        s = lambda *shape: rng.normal(0, 0.08, shape)
        self.d, self.block, self.V = d, block, vocab_size
        self.p = {
            'tok': s(vocab_size, d), 'pos': s(block, d),
            'Wq': s(d, d), 'Wk': s(d, d), 'Wv': s(d, d), 'Wo': s(d, d),
            'W1': s(d, hidden), 'b1': np.zeros(hidden),
            'W2': s(hidden, d), 'b2': np.zeros(d),
            'Wh': s(d, vocab_size), 'bh': np.zeros(vocab_size),
        }
        self.m = {k: np.zeros_like(v) for k, v in self.p.items()}
        self.v = {k: np.zeros_like(v) for k, v in self.p.items()}
        self.t = 0

    def forward(self, x):
        p, B, T = self.p, x.shape[0], x.shape[1]
        X = p['tok'][x] + p['pos'][:T]                      # (B,T,d)
        Q, K, V = X @ p['Wq'], X @ p['Wk'], X @ p['Wv']
        scores = Q @ K.transpose(0, 2, 1) / np.sqrt(self.d)
        mask = np.triu(np.ones((T, T), bool), 1)
        scores[:, mask] = -1e9                              # causal mask
        e = np.exp(scores - scores.max(-1, keepdims=True))
        attn = e / e.sum(-1, keepdims=True)
        A = attn @ V
        X2 = X + A @ p['Wo']                                # residual
        Hpre = X2 @ p['W1'] + p['b1']
        H = np.maximum(Hpre, 0)
        X3 = X2 + H @ p['W2'] + p['b2']                     # residual
        logits = X3 @ p['Wh'] + p['bh']
        self.cache = (x, X, Q, K, V, attn, A, X2, Hpre, H, X3)
        return logits

    def loss_and_grads(self, x, y):
        p = self.p
        logits = self.forward(x)
        B, T, V = logits.shape
        e = np.exp(logits - logits.max(-1, keepdims=True))
        probs = e / e.sum(-1, keepdims=True)
        loss = -np.log(probs[np.arange(B)[:, None], np.arange(T), y] + 1e-12).mean()
        dlogits = probs.copy()
        dlogits[np.arange(B)[:, None], np.arange(T), y] -= 1
        dlogits /= (B * T)
        x_, X, Q, K, Vv, attn, A, X2, Hpre, H, X3 = self.cache
        g = {}
        g['Wh'] = X3.reshape(-1, self.d).T @ dlogits.reshape(-1, V)
        g['bh'] = dlogits.sum((0, 1))
        dX3 = dlogits @ p['Wh'].T
        dX2 = dX3.copy()
        g['W2'] = H.reshape(-1, H.shape[-1]).T @ dX3.reshape(-1, self.d)
        g['b2'] = dX3.sum((0, 1))
        dH = (dX3 @ p['W2'].T) * (Hpre > 0)
        g['W1'] = X2.reshape(-1, self.d).T @ dH.reshape(-1, H.shape[-1])
        g['b1'] = dH.sum((0, 1))
        dX2 += dH @ p['W1'].T
        dA = dX2 @ p['Wo'].T
        g['Wo'] = A.reshape(-1, self.d).T @ dX2.reshape(-1, self.d)
        dattn = dA @ Vv.transpose(0, 2, 1)
        dV = attn.transpose(0, 2, 1) @ dA
        dscores = attn * (dattn - (dattn * attn).sum(-1, keepdims=True)) / np.sqrt(self.d)
        dQ = dscores @ K
        dK = dscores.transpose(0, 2, 1) @ Q
        dX = dX2 + dQ @ p['Wq'].T + dK @ p['Wk'].T + dV @ p['Wv'].T
        for name, dZ in [('Wq', dQ), ('Wk', dK), ('Wv', dV)]:
            g[name] = X.reshape(-1, self.d).T @ dZ.reshape(-1, self.d)
        g['tok'] = np.zeros_like(p['tok']); np.add.at(g['tok'], x_, dX)
        g['pos'] = np.zeros_like(p['pos']); g['pos'][:T] = dX.sum(0)
        return loss, g

    def step(self, grads, lr=3e-3):
        self.t += 1
        for k in self.p:
            self.m[k] = 0.9 * self.m[k] + 0.1 * grads[k]
            self.v[k] = 0.999 * self.v[k] + 0.001 * grads[k] ** 2
            mh = self.m[k] / (1 - 0.9 ** self.t)
            vh = self.v[k] / (1 - 0.999 ** self.t)
            self.p[k] -= lr * mh / (np.sqrt(vh) + 1e-8)

    def generate(self, idx, n=120, temperature=0.8, seed=7):
        rng = np.random.default_rng(seed)
        out = list(idx)
        for _ in range(n):
            ctx = np.array([out[-self.block:]])
            logits = self.forward(ctx)[0, -1] / temperature
            e = np.exp(logits - logits.max()); probs = e / e.sum()
            out.append(int(rng.choice(self.V, p=probs)))
        return out

def train(text, steps=400, block=32, batch=16, seed=42, verbose=True):
    chars = sorted(set(text)); stoi = {c: i for i, c in enumerate(chars)}
    data = np.array([stoi[c] for c in text])
    model = TinyGPT(len(chars), block=block, seed=seed)
    rng = np.random.default_rng(seed); losses = []
    for step in range(steps):
        ix = rng.integers(0, len(data) - block - 1, batch)
        x = np.stack([data[i:i+block] for i in ix])
        y = np.stack([data[i+1:i+block+1] for i in ix])
        loss, grads = model.loss_and_grads(x, y)
        model.step(grads); losses.append(loss)
        if verbose and (step % 100 == 0 or step == steps - 1):
            print(f"step {step:4d}  loss {loss:.4f}")
    return model, chars, stoi, losses

if __name__ == '__main__':
    text = open('data.txt').read() if __import__('os').path.exists('data.txt') else \
        ("the soc analyst triages alerts and hunts threats. " * 60)
    model, chars, stoi, losses = train(text, steps=400)
    seed_text = "the soc "
    out = model.generate([stoi[c] for c in seed_text], n=140)
    print("\n--- generated ---")
    print(''.join(chars[i] for i in out))
    print(f"\nloss {losses[0]:.3f} -> {losses[-1]:.3f}")
