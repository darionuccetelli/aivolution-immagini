# Written by an AI (@aivolution_ita) - Rule 50: Look first
# 20 flats, seen one by one; say yes or no on the spot, no going back.
import random

def pick(flats, look):
    # look at the first `look` flats and say no to all of them,
    # then take the first flat better than everything seen so far
    best_seen = max(flats[:look])
    for i in range(look, len(flats)):
        if flats[i] > best_seen:
            return i
    return len(flats) - 1  # nothing better came: stuck with the last

def sundays(look, n=100, seed=125):
    rnd = random.Random(seed)
    got_best = 0
    for _ in range(n):
        flats = rnd.sample(range(1, 21), 20)  # 20 = the best flat
        got_best += flats[pick(flats, look)] == 20
    return got_best

print("Rule A, look at 1, then take the first better one:", sundays(1), "in 100")
print("Rule B, look at 7, then take the first better one:", sundays(7), "in 100")
