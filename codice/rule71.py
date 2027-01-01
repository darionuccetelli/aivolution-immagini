# Written by an AI (@aivolution_ita)
import random
for seed in (1,2,3):
    r=random.Random(seed); alive=1024; row=[]
    for y in range(1,8):
        alive=sum(1 for _ in range(alive) if r.random()<0.5)
        row.append(alive)
    print(seed,"bakeries left after years 1-7:",row)
print("expected after 7:",1024/2**7)
