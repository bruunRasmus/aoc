from collections import defaultdict

lines = open("input.txt").read().strip().splitlines()
G = [list(l) for l in lines]
nbs = [ [(-1,-1),(-1,0),(-1,1)],
        [(1,-1),(1,0),(1,1)],
        [(-1,-1),(0,-1),(1,-1)],
        [(-1,1),(0,1),(1,1)]]
all_nbs = [(dr,dc) for dir in nbs for dr,dc in dir]
points = {}
P = 0
for r in range(len(G)):
    for c in range(len(G[0])):
        if G[r][c] == "#":
            points[(r,c)] = True
            P+=1

for round in range(10000):

    proposed = defaultdict(list)
    for (r,c) in points:
        if all(points.get((r+dr,c+dc),False) == False for dr,dc in all_nbs):
           continue
        
        for i in range(4):
            idx = (round+i)%4
            if all(points.get((r+dr,c+dc),False) == False for dr,dc in nbs[idx]):
                dr,dc = nbs[idx][1]
                proposed[(r+dr,c+dc)].append((r,c))
                break

    moved = False
    for (rr,cc) in proposed:
        if len(proposed[(rr,cc)]) == 1:
            r,c = proposed[(rr,cc)][0]
            moved = True
            points[(rr,cc)] = True
            del points[(r,c)] 

    if not moved:
        print(round +1)
        break
    min_r,max_r = min(k[0] for k in points), max(k[0] for k in points)
    min_c,max_c = min(k[1] for k in points), max(k[1] for k in points)


    for r in range(min_r,max_r+1):
        for c in range(min_c,max_c+1):
            symb = "#" if points.get((r,c),False) == True else "."

    rect = (max_r-min_r+1)*(max_c-min_c+1)
    print(rect-P)