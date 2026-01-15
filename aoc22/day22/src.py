from collections import defaultdict,deque

G,path = open("input.txt").read().split("\n\n")
path = path.strip()
G = [list(l) for l in G.splitlines()]
R,C = len(G),max([len(l) for l in G])
G = [l + (list(" "*(C-len(l)))) for l in G]

cube_size = 50
facing = {(0,1):0,(1,0):1,(0,-1):2,(-1,0):3}

def turn_dir(turn,current_dir):
    if turn == "L":
        return (current_dir[0]*0 + current_dir[1]*-1,current_dir[0]*1+current_dir[1]*0)
    elif turn == "R":
         return (current_dir[0]*0 + current_dir[1]*1,current_dir[0]*-1+current_dir[1]*0)
    else:
        return current_dir

def new_pos(r,c,dr,dc):
    curr_face = r//cube_size,c//cube_size
    rr,cc = r+dr,c+dc
    next_face = rr//cube_size,cc//cube_size
    ddr,ddc = dr,dc
    if curr_face != next_face:
        next_face,(ddr,ddc)= cube_edge[curr_face][(dr*cube_size,dc*cube_size)]
        ddr,ddc = int(ddr/cube_size),int(ddc/cube_size)
        edge_val = c%cube_size if dc == 0 else r%cube_size
        
        inv = False
        if dr != 0:
            if ddr == -1*dr or ddc == dr:
                inv = True
        elif ddc == -1*dc or ddr == dc:
            inv = True
        if inv:
            edge_val = cube_size-1-edge_val

        if (ddr,ddc) == (1,0):
            rr,cc = next_face[0]*cube_size,(next_face[1]*cube_size)+edge_val
        elif (ddr,ddc) == (-1,0):
            rr,cc = (next_face[0]+1)*cube_size-1,(next_face[1]*cube_size)+edge_val
        elif (ddr,ddc) == (0,1):
            rr,cc = (next_face[0]*cube_size)+edge_val,next_face[1]*cube_size
        elif (ddr,ddc) == (0,-1):
            rr,cc = (next_face[0]*cube_size)+edge_val,(next_face[1]+1)*cube_size-1
    
    return (rr,cc,ddr,ddc) if G[rr][cc] != "#" else (r,c,dr,dc)

adj = defaultdict(list)
cube_edge = defaultdict(dict)
Q = deque()

for r in [i*cube_size for i in range(R//cube_size)]:
    for c in [i*cube_size for i in range(C//cube_size)]:
        if G[r][c] == " ":
            continue
        for dr,dc in [(0,cube_size),(0,-cube_size),(cube_size,0),(-cube_size,0)]:
            rr,cc = r+dr,c+dc
            face_a =  (r//cube_size,c//cube_size)
            if 0<=rr<R and 0<=cc<C and G[rr][cc] != " ":
                face_b = (rr//cube_size,cc//cube_size)
                cube_edge[face_a][(dr,dc)] = (face_b,(dr,dc))
                cube_edge[face_b][(-1*dr,-1*dc)] = (face_a,(-1*dr,-1*dc))
                adj[face_a].append(face_b)
                adj[face_b].append(face_a)
            else:
                key = (face_a,(dr,dc),(rr,cc),(dr,dc))
                Q.append(key)
              
while Q:
    orig_face,orig_dir,(r,c),dir = Q.popleft()
    face_b = (r//cube_size,c//cube_size)
    if orig_dir in cube_edge[orig_face] or face_b in adj[orig_face]:
        continue
    if 0<=r<R and 0<=c<C and G[r][c] != " ":
        dr,dc = dir
        o_dr,o_dc = orig_dir
        if face_b != orig_face  and  (-1*dr,-1*dc) not in cube_edge[face_b]:
            cube_edge[orig_face][orig_dir] = (face_b,dir)
            cube_edge[face_b][(-1*dr,-1*dc)] = (orig_face,(-1*o_dr,-1*o_dc))
    else:
        for dr,dc in [(0,cube_size),(0,-cube_size),(cube_size,0),(-cube_size,0)]:
                rr,cc = (r+dr),(c+dc)
                key = (orig_face,orig_dir,(rr,cc),(dr,dc))
                if  -cube_size<=rr<R+cube_size and -cube_size<=cc<C+cube_size:
                    Q.append(key)
                 
r,c= [(0,c) for c in range(C) if G[0][c] == "."][0]
dr,dc = (0,1)

curr_path = ""
for char in path + " ":
    if char.isdigit():
        curr_path+=char
    else:
        for _ in range(int(curr_path)):
            r,c,dr,dc = new_pos(r,c,dr,dc)
        dr,dc = turn_dir(char,(dr,dc))
        curr_path = ""

print(1000*(r+1)+4*(c+1) + facing[(dr,dc)])