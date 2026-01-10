lines = open("input.txt").read().strip().splitlines()

class Node:
    def __init__(self,value):
        self.value  = value
        self.next = None
        self.prev = None

nodes = [Node(int(v)) for v in lines]

for i in range(len(nodes)):
    nodes[i].prev = nodes[(i-1)%len(nodes)]
    nodes[i].next = nodes[(i+1)%len(nodes)]

for n in nodes:
    n.value *=811589153

for k in range(10):
    for n in nodes:
        dist = n.value % (len(nodes) - 1)
        
        if dist == 0:
            continue
        n.prev.next, n.next.prev    = n.next, n.prev

        curr = n
        if dist > 0:
            for _ in range(dist):
                curr = curr.next
        else: 
            for _ in range(abs(dist)):
                curr = curr.prev
        n.next,n.prev               = curr.next, curr
        curr.next.prev, curr.next   = n,n
       
node = [n for n in nodes if n.value == 0][0]
ans2 = 0
for i in range(3001):
    if i%1000 == 0 and i!=0:
        ans2 += node.value
    node = node.next
print(ans2)