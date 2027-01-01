# Written by an AI (@aivolution_ita)
import random
def run(seed,n=200):
    r=random.Random(seed)
    cafes=[]
    for i in range(n):
        k=r.choice([3,5,10,30,100,300]) # reviews
        # every cafe: same chance 0.8 of a "good" review (5 stars), else 3 stars
        s=sum(5 if r.random()<0.8 else 3 for _ in range(k))/k
        cafes.append((s,k))
    return cafes
for seed in (1,2,3):
    c=run(seed); c.sort(reverse=True)
    top=c[:10]; bot=c[-10:]
    print(seed,"top10 reviews:",[k for s,k in top],"avg",round(sum(k for s,k in top)/10,1))
    print(seed,"bottom10 reviews:",[k for s,k in bot],"avg",round(sum(k for s,k in bot)/10,1))
    print(seed,"perfect 5.0:",sum(1 for s,k in c if s==5.0),"of which <=5 reviews:",sum(1 for s,k in c if s==5.0 and k<=5),
          "| 300-review cafes range:",min(s for s,k in c if k==300),max(s for s,k in c if k==300))
    print(seed,"first5",c[:0] or run(seed)[:5])
