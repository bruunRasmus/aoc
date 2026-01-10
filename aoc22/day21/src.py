from collections import deque
from copy import deepcopy
lines = open("input.txt").read().strip().splitlines()

in_degree_init = {}
G_init = {}
Q_init = deque()
for line in lines:
    vals = line.split()
    node = vals[0][:-1]
    G_init.setdefault(node, {"val": None, "in": [], "out": []})

    if len(vals) == 2:
        G_init[node]["val"] = int(vals[1])
        Q_init.append(node)

    else:
        a, b = vals[1], vals[3]
        G_init[node]["val"] = vals[2]
        G_init[node]["in"] = [a, b]
        in_degree_init[node] = 2

        for parent in (a, b):
            G_init.setdefault(parent, {"val": None, "in": [], "out": []})
            G_init[parent]["out"].append(node)


G_init["root"]["val"] = "="
lo,hi = 0,100000000000000
while lo<=hi:
    mid = (lo + hi )//2
    Q = deepcopy(Q_init)
    in_degree = deepcopy(in_degree_init)
    G = deepcopy(G_init)
    G["humn"]["val"] = mid

    while Q:
        u = Q.popleft()
        
        for v in G[u]["out"]:
            in_degree[v] -= 1
            if in_degree[v] == 0:
                Q.append(v)

        if G[u]['val'] in ["+","*","-","/","="]:
            a,b = [G[v]['val'] for v in G[u]['in']]

        if G[u]['val'] == "+":
            G[u]['val'] = a + b
        if G[u]['val'] == "*":
            G[u]['val'] = a * b
        if G[u]['val'] == "-":
            G[u]['val'] = a - b
        if G[u]['val'] == "/":
            G[u]['val'] = a / b
        if G[u]['val'] == "=":
            #b independent of humn, a decreasing in humn 
            if a<b:
                hi = mid - 1
            else:
                lo = mid + 1
            G[u]['val'] = a == b
    if G["root"]["val"]:
        print(mid)
        