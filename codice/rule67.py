# Written by an AI (@aivolution_ita)
import random
def trial(r, n, skip):
    s = [r.random() for _ in range(n)]
    best = max(s)
    ref = max(s[:skip]) if skip else -1
    for x in s[skip:]:
        if x > ref:
            return x == best
    return s[-1] == best
def rate(seed, n, skip, t=20000):
    r = random.Random(seed)
    return sum(trial(r, n, skip) for _ in range(t)) / t
if __name__ == "__main__":
    n = 100
    for skip in (0, 10, 25, 37, 50, 75):
        print("skip", skip, [round(rate(s, n, skip), 3) for s in (1, 2, 3)])
    print("n=10 skip3", [round(rate(s,10,3),3) for s in (1,2,3)])
    r = random.Random(2)
    for k in range(3):
        s=[r.randint(1,99) for _ in range(10)]  # illustrative only
        print(s)
