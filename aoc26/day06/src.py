from collections import defaultdict,deque
lines = open("input.txt",'r').read().strip()
lines = lines.split("\n")

E = defaultdict(list)

for l  in lines:
    u,vs = l.split("-")
    for v in vs.split(","):
        E[u].append(v)
        E[v].append(u)

dist = {}
Q = deque()
N = len(E)

for u in E:
    if len(E[u]) == 2:
        dist[u] = 0
        for v in E[u]:
            Q.append(v)
            dist[v] = 1

while Q:
    u = Q.popleft()
    for v in E[u]:
        if v in dist:
            dist[u] = min(dist[u],dist[v]+1)
        else:
            Q.append(v)
            dist[v] = dist[u]+1

ans1 = "1"
for u in dist:
    if dist[u]>dist[ans1]:
        ans1 = u


start = "2026"
Q = deque([(start,0)])

coords = {"1":(47,30),
          "2":(29,59),
          "3":(56,35),
          "58":(51, 59)}

D = {}
seen = set([start])

corners = []
while Q:
    u,d = Q.popleft()
    D[u] = d
    if len(E[u]) == 2:
        corners.append(u)
    for v in E[u]:
        if v not in seen:
            seen.add(v)
            Q.append((v,d+1))
print(D[start])


possible = defaultdict(int)

for u in coords:

    d = D[u]
    x,y = coords[u]
    
    for i in range(-d,d+1):
        j = d-abs(i)
        possible[(x+i,y+j)] += 1
        if j != 0:
            possible[(x+i,y-j)] += 1


for i in range(100):
    for j in range(100):
        if (i,j) in possible:
            print("#",end = "")
        else:
            print(".",end = "")
    print()


for u in possible:
    if possible[u] == 4:
        print(u)