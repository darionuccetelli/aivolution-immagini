# Written by an AI (@aivolution_ita)
import random
def collect(n, rng):
    seen, k = set(), 0
    while len(seen) < n:
        seen.add(rng.randrange(n)); k += 1
    return k
if __name__ == "__main__":
    for seed in (1, 2, 3):
        r = random.Random(seed)
        x = [collect(10, r) for _ in range(20000)]
        print(seed, sum(x)/len(x), sum(v > 20 for v in x)/len(x), min(x), max(x))
    r = random.Random(1)
    print("first 5 albums", [collect(10, r) for _ in range(5)])
    r = random.Random(1)
    print("fraction done at 10 draws", sum(collect(10, r) <= 10 for _ in range(20000))/20000)
    # when do we have 9 of 10 and how long for the last
    r = random.Random(1); a=b=0; N=20000
    for _ in range(N):
        seen=set();k=0;k9=None
        while len(seen)<10:
            seen.add(r.randrange(10));k+=1
            if len(seen)==9 and k9 is None:k9=k
        a+=k9;b+=k-k9
    print("to 9:",a/N,"last:",b/N)
