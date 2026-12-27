# PrajiGPT — Tiny GPT From Scratch

## What it does
PrajiGPT is a character-level GPT (Karpathy-style) built **from scratch in NumPy** — no PyTorch, no TensorFlow. It implements token + position embeddings, causal self-attention, MLP blocks, residual connections, hand-written backpropagation, the Adam optimiser, and autoregressive text generation. Train it on the included cybersecurity text (or your own text) and it learns to generate similar-looking text character by character.

## How to access this project
Clone the repo and go into this folder:
```bash
git clone https://github.com/prajwal-sharma-cyber/Praji69.git
cd Praji69/prajigpt
```

## Requirements
- Python 3.9+
- NumPy (the only dependency)

## Install
```bash
pip install numpy
```

## Train + generate
```bash
python3 prajigpt.py
```
This trains for 400 steps (a few seconds on CPU), prints the loss as it drops, then generates sample text.

## Sample output
```
step    0  loss 3.2549
step  100  loss 2.0138
step  200  loss 1.7941
step  300  loss 1.5037
step  399  loss 0.9829

--- generated ---
the soc ity analyst chente tcenalyst reag s, analwhunre, s agoocrets...

loss 3.255 -> 0.983
```
Generated text is rough because the model and dataset are tiny — the point is the full transformer training loop works end to end.

## Train on your own text
Replace the contents of `data.txt` with any plain text, then run `python3 prajigpt.py` again.

## Run the tests
```bash
python3 -m pytest test_prajigpt.py -v
```
Tests cover the causal mask, generation length, and that loss decreases during training.


## Demo video

▶️ [Watch the PrajiGPT demo](demo/index.html) — 32s vertical demo with real run output (download/open the HTML player, or view the MP4 in your_files copy).
