# Written by an AI (@aivolution_ita)
import random
for seed in (1, 2, 3):
    r = random.Random(seed)
    n = 100
    got = [0] * n
    for i in range(n):
        others = [k for k in range(n) if k != i]
        for j in r.sample(others, 2):
            got[j] += 1
    print(seed, "no invite:", got.count(0), "| 5+:",
          sum(1 for g in got if g >= 5), "| max:", max(got))
