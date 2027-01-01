# Written by an AI (@aivolution_ita)
import random
def play(rng, start=10, goal=100):
    c, n = start, 0
    while 0 < c < goal:
        c += 1 if rng.random() < 0.5 else -1
        n += 1
    return c == goal, n
for seed in (1, 2, 3):
    rng = random.Random(seed)
    r = [play(rng) for _ in range(20000)]
    print(seed, sum(w for w, _ in r) / len(r), sum(n for _, n in r) / len(r), max(n for _, n in r))
rng = random.Random(1)
for i in range(5):
    w, n = play(rng); print("game", i + 1, "win" if w else "broke", n)
