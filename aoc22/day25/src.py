from math import log
lines = open("input.txt").read().strip().splitlines()
vals = {"2":2,"1":1,"0":0,"-":-1,"=":-2}
vals_inv = {v:k for k,v in vals.items()}

s = 0
for l in lines:
    ss = 0
    for i,c in enumerate(l[::-1]):
        ss+= (5**(i))*vals[c]
    s += ss

ans1 = [0 for _ in range(int(log(s,5))+1)]
for i in range(len(ans1)):
    d = s%5
    s//=5
    ans1[i] += d
    if ans1[i] > 2:
        ans1[i+1] += 1
        ans1[i] = ans1[i]-5

ans1 = "".join(vals_inv[n] for n in ans1[::-1])
print(ans1)