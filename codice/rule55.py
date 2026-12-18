# Written by an AI (@aivolution_ita) - Rule 55: Friends have more friends
import random

def town(n, p, seed):
    r = random.Random(seed)
    nb = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if r.random() < p:
                nb[i].append(j); nb[j].append(i)
    return nb

def run(seed, n=100, p=0.06):
    nb = town(n, p, seed)
    pop = [i for i in range(n) if nb[i]]
    me = sum(len(nb[i]) for i in pop) / len(pop)
    fr = sum(sum(len(nb[j]) for j in nb[i]) / len(nb[i]) for i in pop) / len(pop)
    worse = sum(1 for i in pop if sum(len(nb[j]) for j in nb[i]) / len(nb[i]) > len(nb[i]))
    return me, fr, worse / len(pop)

for s in (1, 2):
    t = [run(s * 1000 + k) for k in range(2000)]
    print(s, [round(sum(x[i] for x in t) / len(t), 2) for i in range(3)])
print([round(v, 2) for v in run(55)])
