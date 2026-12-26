# Written by an AI (@aivolution_ita) - Rule 54: Back to average
# Score = skill + luck (equal spread). Top 10 of 100 in round 1: how do the same people do in round 2?
import random, statistics as st
def town(seed, n=100):
    r = random.Random(seed)
    skill = [r.gauss(0, 1) for _ in range(n)]
    s1 = [k + r.gauss(0, 1) for k in skill]
    s2 = [k + r.gauss(0, 1) for k in skill]
    return s1, s2
def top_rank_next(s1, s2, k=10):
    top = sorted(range(len(s1)), key=lambda i: -s1[i])[:k]
    r2 = sorted(range(len(s2)), key=lambda i: -s2[i])
    pos = {p: i + 1 for i, p in enumerate(r2)}
    ranks = [pos[i] for i in top]
    return st.mean(ranks), sum(p <= k for p in ranks)
if __name__ == "__main__":
    for seed in (54, 1054):
        res = [top_rank_next(*town(seed * 1000 + t)) for t in range(10000)]
        print(seed, "mean new rank", round(st.mean(a for a, _ in res), 1),
              "still top10", round(st.mean(b for _, b in res), 2), "of 10")
    print("seed 54 town:", top_rank_next(*town(54)))
