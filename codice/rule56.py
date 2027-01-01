# Written by an AI (@aivolution_ita) - Rule 56: Simpson's paradox
# Two simulated repair shops, easy and hard jobs. Counts: (jobs, fixed).
shops = {"A": {"easy": (20, 19), "hard": (80, 40)},
         "B": {"easy": (80, 72), "hard": (20, 8)}}
for name, g in shops.items():
    jobs = sum(j for j, f in g.values())
    fixed = sum(f for j, f in g.values())
    print(name, {k: round(100 * f / j) for k, (j, f) in g.items()},
          "overall", round(100 * fixed / jobs), "%")
