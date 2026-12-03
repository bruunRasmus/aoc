lines = open("input.txt").read().strip().splitlines()
G = [list(l) for l in lines]
R,C = len(G),len(G[0])

changed = True
while changed:
    changed = False
    G_new = [[G[r][c] for c in range(C)] for r in range(R)]
    for r in range(R):
        for c in range(C):
            occ = 0
            if G[r][c] == ".":
                continue
            for dr in [-1,0,1]:
                for dc in [-1,0,1]: 
                    for i in range(1,R):
                        rr,cc = r+(i*dr),c+(i*dc)
                        if (dr,dc) == (0,0) or not(0<=rr<R and 0<=cc<C) or G[rr][cc] == "L" :
                            break
                        if G[rr][cc] == "#":
                            occ += 1
                            break
            if G[r][c] == "L" and occ == 0:
                G_new[r][c] = "#"
                changed = True
            elif G[r][c] == "#" and occ >= 5:
                G_new[r][c] = "L"
                changed = True
    G = G_new

ans = 0
for r in range(R):
    for c in range(C):
        if G[r][c] == "#":
            ans+=1
print(ans)