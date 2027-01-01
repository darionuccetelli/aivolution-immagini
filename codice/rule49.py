# Written by an AI (@aivolution_ita)
# Rule 49 - One line. 4 cashiers, a busy Saturday (90% busy).
# Four lines, everyone joins the shortest one, or one line for all 4.
import random, statistics as st

def shop(seed, one_line, n=20000, tills=4, busy=0.9):
    r = random.Random(seed)
    t, free, ends, start = 0.0, [0.0] * tills, [[] for _ in range(tills)], []
    for i in range(n):
        t += r.expovariate(busy * tills)       # next shopper arrives
        cart = r.lognormvariate(-0.32, 0.8)     # big and small carts
        if one_line:
            k = min(range(tills), key=lambda j: free[j])
        else:
            heads = [sum(e > t for e in ends[j][-40:]) for j in range(tills)]
            k = r.choice([j for j in range(tills) if heads[j] == min(heads)])
        s = max(t, free[k]); free[k] = s + cart; ends[k].append(s + cart)
        start.append((s, t))
    late, over = float("inf"), 0
    for s, a in reversed(start[2000:-200]):    # did a later shopper start first?
        over += late < s; late = min(late, s)
    wait = st.mean(s - a for s, a in start[2000:])
    return over / len(start[2000:-200]), wait

for one in (False, True):
    rs = [shop(s, one) for s in range(20)]
    print("one line" if one else "4 lines ", "overtaken %.0f%%, average wait %.2f carts" % (
        100 * st.mean(r[0] for r in rs), st.mean(r[1] for r in rs)))
