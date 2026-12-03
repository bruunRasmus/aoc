cups = "476138259"

class node:
    def __init__(self,value):
        self.value = value
        self.next = None
        self.cons = None
    def __str__(self):
        return str(self.value) 
nodes = [node(int(c)) for c in cups]

for i in range(len(nodes)):
    nodes[i].next = nodes[(i+1)%len(nodes)]
    for j in range(len(nodes)):
        if nodes[j].value == (nodes[i].value - 2 ) % len(nodes) + 1 :
            nodes[i].cons = nodes[j]

prev = nodes[-1]
for i in range(10,1000001):
    N = node(i)
    prev.next = N
    N.cons = prev
    prev = N

for n in nodes:
    if n.value == 1:
        n.cons = prev

prev.next = nodes[0]

current = nodes[0]

def move(cur):
    stack_start = cur.next
    cur.next = stack_start.next.next.next
    dest = cur.cons
    while True:
        s = stack_start
        for _ in range(3):
            if s == dest:
                dest = dest.cons
                break
            s = s.next
        else:
            break

    stack_start.next.next.next = dest.next
    dest.next =stack_start
    return cur.next

for i in range(10000000):
    current = move(current)
    c = current

for n in nodes:
    if n.value == 1:
        print(n.next.value*n.next.next.value)
        for _ in range(8):
            print(n.next,end = " ")
            n =n.next
