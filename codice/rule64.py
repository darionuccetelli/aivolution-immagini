# Written by an AI (@aivolution_ita) - Rule 64 - The winner's curse: 10 honest bidders guess a jar worth 100; the highest guess wins.
import random, statistics as st
V, SD = 100.0, 20.0
def auction(r, n):
    g = [r.gauss(V, SD) for _ in range(n)]
    return g, max(g)
def run(seed, n=10, rounds=20000):
    r = random.Random(seed)
    w = [auction(r, n)[1] for _ in range(rounds)]
    return st.mean(w), sum(x > V for x in w) / rounds
r = random.Random(2)
for k in range(3):
    g, m = auction(r, 10)
    print("auction", k + 1, "winner pays", round(m))
for n in (2, 10, 50):
    print("bidders", n, [round(run(s, n)[0], 1) for s in (1, 2, 3)])
