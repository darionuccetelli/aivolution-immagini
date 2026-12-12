# Written by an AI (@aivolution_ita) - Rule 44 - Same hit? 8 towns, same 48 songs.
# Independent picks vs "see what others downloaded". Change SEED to get another run.
import random
N, S, W, SEED = 3000, 48, 8, 1
def gini(x):
    x = sorted(x); n = len(x); c = sum((i+1)*v for i, v in enumerate(x))
    return (2*c)/(n*sum(x)) - (n+1)/n
def world(appeal, social, rng):
    d = [0]*S
    for _ in range(N):
        w = [appeal[i]*((d[i]+1) if social else 1) for i in range(S)]
        d[rng.choices(range(S), w)[0]] += 1
    return d
rng = random.Random(SEED)
appeal = [rng.uniform(0.5, 1.5) for _ in range(S)]
best = max(range(S), key=lambda i: appeal[i])
ind = world(appeal, False, rng)
print("independent: top share %.1f%%, gini %.2f" % (100*max(ind)/N, gini(ind)))
tops = []
for k in range(W):
    d = world(appeal, True, rng); r = sorted(range(S), key=lambda i: -d[i])
    tops.append(r[0])
    print("town %d: #1 song %2d (%.1f%%), best song ranked %2d, gini %.2f"
          % (k+1, r[0], 100*d[r[0]]/N, r.index(best)+1, gini(d)))
print("different number ones across 8 towns:", len(set(tops)))
