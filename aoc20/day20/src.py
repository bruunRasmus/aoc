from collections import defaultdict
tiles =open("input.txt").read().strip().split("\n\n")

faces = [(-1,0),(0,1),(1,0),(0,-1)]
T = {}
grid = {}
matched = set()
G_tile = {}
for t in tiles:
    t = t.splitlines()
    n,G = t[0],t[1:]
    n = n.split()[1][:-1]
    R,C = len(G),len(G[0])
    G_tile[n] = G
    edges = defaultdict(list)
    for c in range(C):
        if G[0][c] == "#":
            edges[(-1,0)].append(c)
        if G[R-1][C-c-1] == "#":
            edges[(1,0)].append(c)
    for r in range(R):
        if G[R-r-1][0] == "#":
            edges[(0,-1)].append(r)
        if G[r][C-1] == "#":
            edges[(0,1)].append(r)
    T[n] = edges
    if not grid:
        grid[(0,0)] = (n,(0,0),edges)
        matched.add(n)
 
def rotate_90(edges):
    return {
        faces[i]: list(edges[faces[(i-1) % 4]])
        for i in range(4)
    }
def invese_edge(edge):
    return [C-1-x for x in edge]

def rotate_G(G):
    return [list(t) for t in zip(*G[::-1])]

def flip_G(G):
    return [list(r)[::-1]for r in G]


def flip(edges):
    new_edges = {
        (1,0):  list(edges[(1,0)]),
        (-1,0): list(edges[(-1,0)]),
        (0,1):  list(edges[(0,-1)]),
        (0,-1): list(edges[(0,1)]),
    }

    for t in new_edges:
        new_edges[t] = invese_edge(new_edges[t])

    return new_edges

def dihedral_4(edges):
    syms = []
    current = {k: list(v) for k, v in edges.items()}

    for i in range(4):
        syms.append(((0,i),current))
        syms.append(((1,i),flip(current)))
        current = rotate_90(current)
    return syms

while len(grid)<len(T):
    for (r,c),(t,_,tile_sat) in list(grid.items()):
        for (dr,dc) in tile_sat:
            for tile in T:
                if tile in matched:
                    continue
                for p,perm_tile in dihedral_4(T[tile]):
                  
                    if sorted(tile_sat[(dr,dc)]) == sorted((invese_edge(perm_tile[(-1*dr,-1*dc)]))):
                        rr,cc = r+dr,c+dc
                        grid[(rr,cc)] = (tile,p,perm_tile)
                        matched.add(tile)
corners = {
    p for p in grid.keys()
    if sum((p[0]+dx, p[1]+dy) in grid.keys() for dx,dy in faces) == 2
}
ans1 = 1
for c in corners:
    ans1*=int(grid[c][0])
print(ans1)
            
min_c,min_r = min(c for r,c in grid.keys()),min(r for r,c in grid.keys())
max_c,max_r = max(c for r,c in grid.keys()),max(r for r,c in grid.keys())

full_grid = {}
for (rr,cc) in grid:
    tile,perm,_ = grid[(rr,cc)]
    g = G_tile[tile]
    for _ in range(perm[1]):
        g = rotate_G(g)
    if perm[0]:
        g = flip_G(g)
    for r in range(1,R-1):
        for c in range(1,C-1):
            full_grid[((rr-min_r)*(R-2)+r-1,(cc-min_c)*(C-2)+c-1)] = g[r][c]

GG = []
for r in range((R-2)*(max_r-min_r + 1)-1,-1,-1):
    GG.append([full_grid[(r,c)] for c in range((C-2)*(max_c-min_c + 1))])

seamonster = [(0,18),
              (1,0),(1,5),(1,6),(1,11),(1,12),(1,17),(1,18),(1,19),
              (2,1),(2,4),(2,7),(2,10),(2,13),(2,16)]
ans2 = 0
for _ in range(4):
    GG = rotate_G(GG)
    for i in range(2):
        if i == 1:
            GG = flip_G(GG)
        for r in range(len(GG)-2):
            for c in range(len(GG[0])-19):
                sms = []
                for dr,dc in seamonster:
                    rr,cc = r+dr,c+dc
                    if GG[rr][cc] != ".":
                        sms.append((rr,cc))
                if len(sms) == len(seamonster):
                    for (rr,cc) in sms:
                        GG[rr][cc] = "O"
    GG = flip_G(GG)

for r in range(len(GG)):
    for c in range(len(GG[0])):    
        if GG[r][c] =="#":
            ans2+=1    

print(ans2) 