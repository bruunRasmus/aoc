from collections import defaultdict,deque
lines = open("test.txt").read().strip().splitlines()
G = [list(l)[1:-1] for l in lines[1:-1]]
R,C = len(G),len(G[0])

dirs = {"v":(1,0),"^":(-1,0),"<":(0,-1),">":(0,1)}
blizzards = defaultdict(list)
B = [blizzards]

for r in range(R):
    for c in range(C):
        if G[r][c] in dirs:
            blizzards[(r,c)].append(G[r][c])

def new_blizzard(blizzard):
    nb = defaultdict(list)
    for (r,c) in blizzard:
        for snowflake in blizzard[(r,c)]:
            dr,dc = dirs[snowflake]
            rr,cc = (r+dr)%R,(c+dc)%C
            nb[(rr,cc)].append(snowflake)
    return nb

sr,sc = -1,0
er,ec = R,C-1

seen = set()
Q = deque([(1,0,sr,sc)])
targets = [(er,ec),(sr,sc),(er,ec)]

while Q:
    t,i,r,c = Q.popleft()
    if i>=len(targets):
        print(t-1)
        break
    tt = t%(R*C)
    if (tt,i,r,c) in seen:
        continue
    seen.add((tt,i,r,c))
    
    if len(B)<tt+1:
        B.append(new_blizzard(B[-1]))
    curr_blizz =B[tt]
   
    for dr,dc in [(-1,0),(1,0),(0,-1),(0,1),(0,0)]:
        rr,cc = r+dr,c+dc
        if ((0<=rr<R and 0<=cc<C)  or (rr,cc) in [(sr,sc),(er,ec)])and len(curr_blizz[(rr,cc)]) == 0:
            Q.append((t+1,i+((rr,cc) == targets[i]),rr,cc))