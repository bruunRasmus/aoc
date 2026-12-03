from collections import defaultdict
lines = open("input.txt").read().strip().splitlines()

G = [list(l) for l in lines]
R,C = len(G),len(G[0])

active = [(r,c,0,0) for r in range(R) for c in range(C) if G[r][c]== "#"]

for round in range(6):
    new_active = []
    pot_active = defaultdict(int)
    for x,y,z,w in active:
        nbs = 0
        for dx in [-1,0,1]:
            for dy in [-1,0,1]:
                for dz in [-1,0,1]:
                    for dw in [-1,0,1]:
                        if (dx,dy,dz,dw) == (0,0,0,0):
                            continue
                        xx,yy,zz,ww = x+dx,y+dy,z+dz,w+dw

                        if (xx,yy,zz,ww) in active:
                            nbs += 1
                        else:
                            pot_active[(xx,yy,zz,ww)] += 1                    
        if  nbs in [2,3]:
                new_active.append((x,y,z,w))
    for p in pot_active:
         if pot_active[p] == 3 :
            new_active.append(p)
    active = new_active

print(len(active))