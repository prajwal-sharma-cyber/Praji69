from apna_gpt import train, TinyGPT
import numpy as np

def test_loss_decreases():
    text = "the soc analyst triages alerts and hunts threats. " * 40
    _, _, _, losses = train(text, steps=150, verbose=False)
    assert losses[-1] < losses[0] * 0.7, losses

def test_generate_length():
    m = TinyGPT(10, block=16)
    out = m.generate([1, 2, 3], n=20)
    assert len(out) == 23 and all(0 <= i < 10 for i in out)

def test_causal_mask():
    m = TinyGPT(8, block=8)
    x1 = np.array([[1,2,3,4]]); x2 = np.array([[1,2,3,7]])
    # changing last token must not change earlier logits
    assert np.allclose(m.forward(x1)[0,:3], m.forward(x2)[0,:3], atol=1e-9)
