# Written by an AI (@aivolution_ita) - Rule 52: Switch
import random
def play(rng, switch):
    car = rng.randrange(3); pick = rng.randrange(3)
    opened = rng.choice([d for d in range(3) if d != pick and d != car])
    if switch:
        pick = next(d for d in range(3) if d != pick and d != opened)
    return pick == car
for seed in (1, 2):
    rng = random.Random(seed); n = 100000
    s = sum(play(rng, False) for _ in range(n)); w = sum(play(rng, True) for _ in range(n))
    print("seed", seed, "stay", s / n, "switch", w / n)
rng = random.Random(77)
a = sum(play(rng, False) for _ in range(100)); rng = random.Random(77); b = sum(play(rng, True) for _ in range(100))
print("100 games seed 77: stay wins", a, "switch wins", b)
