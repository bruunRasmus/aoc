from collections import defaultdict
lines = open("input.txt").read().strip().splitlines()

def simplify_moves(moves):
    changed = True
    while changed:
        changed = False
        while moves["nw"] >=1 and moves["sw"]>=1:
            moves["nw"]-=1
            moves["sw"]-=1
            moves["w"] +=1
            changed = True
        while moves["ne"] >=1 and moves["se"]>=1:
            moves["ne"]-=1
            moves["se"]-=1
            moves["e"] +=1
            changed = True
        while moves["e"] >=1 and moves["sw"]>=1:
            moves["e"]-=1
            moves["sw"]-=1
            moves["se"] +=1
            changed = True
        while moves["e"] >=1 and moves["nw"]>=1:
            moves["e"]-=1
            moves["nw"]-=1
            moves["ne"] +=1
            changed = True

        while moves["w"] >=1 and moves["se"]>=1:
            moves["w"]-=1
            moves["se"]-=1
            moves["sw"] +=1
            changed = True
        while moves["w"] >=1 and moves["ne"]>=1:
            moves["w"]-=1
            moves["ne"]-=1
            moves["nw"] +=1
            changed = True

        while moves["e"] >=1 and moves["w"]>=1:
            moves["e"]-=1
            moves["w"]-=1
            changed = True

        while moves["nw"] >=1 and moves["se"]>=1:
            moves["nw"]-=1
            moves["se"]-=1
            changed = True
        while moves["ne"] >=1 and moves["sw"]>=1:
            moves["ne"]-=1
            moves["sw"]-=1
            changed = True
    
    return moves
    
tiles = set()
for l in lines:
    moves = defaultdict(int)
    i = 0
    while i < len(l):
        if l[i] == "w":
            moves["w"] += 1
            i+=1
        elif l[i] == "e":
            moves["e"]+=1
            i+=1
        elif l[i:i+2] == "se":
            moves["se"] += 1
            i+=2
        elif l[i:i+2] == "sw":
            moves["sw"] += 1
            i+=2
        elif l[i:i+2] == "ne":
            moves["ne"] += 1
            i+=2
        elif l[i:i+2] == "nw":
            moves["nw"] += 1
            i+=2
        else:
            print(l[i:i+1])
    t = simplify_moves(moves)
    t_ = tuple(sorted(t.items()))
    if t_ in tiles:
        tiles.remove(t_)
    else:
        tiles.add(t_)
ans1 = len(tiles)
print(ans1)

for i in range(100):
    new_tiles = set()
    touching = defaultdict(int)
    for t in tiles:
        nbs = 0
        for dir in ["e","w","nw","ne","se","sw"]:
            tt = dict(t)
            tt[dir]+=1
            tt = simplify_moves(tt)
            touching[tuple(sorted(tt.items()))] +=1
            if tuple(sorted(tt.items())) in tiles:
                nbs+=1
        if nbs == 1:
            new_tiles.add(t)
    for t in touching:
        if touching[t] == 2:
            new_tiles.add(t)
    tiles = new_tiles
ans2 = len(tiles)
print(ans2)

