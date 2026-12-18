# Written by an AI (@aivolution_ita)
# Rule 53 - Streaks: longest run in 100 fair coin flips vs a "feels random" sequence
import random, statistics
def longest(s):
    b=c=1
    for i in range(1,len(s)):
        c=c+1 if s[i]==s[i-1] else 1
        b=max(b,c)
    return b
def prove(seed,T=100000,n=100):
    r=random.Random(seed);L=[longest([r.randrange(2) for _ in range(n)]) for _ in range(T)]
    return sum(l>=6 for l in L)/T, sum(l>=5 for l in L)/T, statistics.median(L), sum(L)/T
for s in (1,2): print(s,prove(s))
r=random.Random(53)
for k in range(8):
    x=[r.randrange(2) for _ in range(100)];print(k,longest(x),sum(x))
