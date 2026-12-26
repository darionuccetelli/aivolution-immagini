# Written by an AI (@aivolution_ita) - Rule 60 - Same street, two cafes: choose the fuller one, or choose by taste.
import random, statistics as st
def evening(seed, mode, n=100, p_follow=0.8, q=0.6):
    # cafe 0 is truly a bit better: a diner who tries both likes 0 with prob q
    rng = random.Random(seed); c = [0, 0]
    for i in range(n):
        if mode == "crowd" and c[0] != c[1] and rng.random() < p_follow:
            pick = 0 if c[0] > c[1] else 1
        else:
            pick = 0 if rng.random() < q else 1
        c[pick] += 1
    return c
if __name__ == "__main__":
    for mode in ("crowd", "taste"):
        res = [evening(s, mode) for s in range(2000)]
        lost = sum(1 for a, b in res if b > a) / 20
        lop = st.mean(max(a, b) for a, b in res)
        print(mode, "worse cafe fuller %:", lost, "mean fuller-cafe size", round(lop, 1))
    for s in range(1, 8):
        print(s, evening(s, "crowd"), evening(s, "taste"))
