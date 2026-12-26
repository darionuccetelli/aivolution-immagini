# Written by an AI (@aivolution_ita) - Rule 63 - The quiet bar: 100 people, go if the guess for this week is 60 or fewer.
import random, statistics as st
N, T = 100, 60
P = [lambda h: h[-1], lambda h: N-h[-1], lambda h: h[-2], lambda h: sum(h[-4:])/4,
     lambda h: sum(h[-8:])/8, lambda h: 2*h[-1]-h[-2], lambda h: (h[-1]+h[-2])/2,
     lambda h: N-h[-2], lambda h: min(N, max(0, h[-1]+h[-2]-h[-3])), lambda h: 60]
def run(seed, weeks=400, mixed=True):
    r = random.Random(seed)
    h = [r.randint(30, 70) for _ in range(8)]
    mine = [r.sample(range(len(P)), 4) if mixed else [0] for _ in range(N)]
    score = [[0.0]*len(P) for _ in range(N)]
    att = []
    for w in range(weeks):
        go = sum(P[max(mine[i], key=lambda k: score[i][k])](h) <= T for i in range(N))
        for i in range(N):
            for k in mine[i]:
                score[i][k] -= abs(P[k](h)-go)/N
        h.append(go); att.append(go)
    return att
a = run(1, 400, False); print("same rule:", a[:8])
ms = [st.mean(run(s)[50:]) for s in range(1, 201)]
print("mixed mean over 200 towns:", round(st.mean(ms), 1), round(min(ms), 1), round(max(ms), 1))
print("seed1 first 12:", run(1)[:12])
