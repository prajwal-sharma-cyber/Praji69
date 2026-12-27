# Apna GPT — Tiny GPT From Scratch
A character-level GPT (Karpathy-style) built from scratch in NumPy: token + position embeddings, causal self-attention, MLP, residual connections, hand-written backprop, Adam optimiser, autoregressive generation. No PyTorch.
## How to access this project
```bash
pip install numpy
python3 apna_gpt.py        # trains 400 steps, prints loss + generated text
python3 -m pytest test_apna_gpt.py -v
```
Edit `data.txt` with your own text to train on it.
