from collections import deque
from copy import deepcopy
p1,p2 = open("input.txt").read().strip().split("\n\n")

Q1 = deque()
Q2 = deque()
for c in p1.splitlines()[1:]:
    Q1.append(int(c))
for c in p2.splitlines()[1:]:
    Q2.append(int(c))

def play(Q1,Q2,seen1,seen2,level = 0):
    while Q1 and Q2:
        if tuple(Q1) in seen1 or tuple(Q2) in seen2:
            return 0
        seen1.add(tuple(Q1))
        seen2.add(tuple(Q2))
        
        c1,c2 = Q1.popleft(),Q2.popleft()

        if len(Q1)>= c1 and len(Q2)>=c2:
            QQ1 = deque(list(Q1)[:c1])
            QQ2 = deque(list(Q2)[:c2])
            winner = play(QQ1,QQ2,set(),set(),level=level+1)
        else:
            winner = c1<c2

        if winner == 0:
            Q1.append(c1)
            Q1.append(c2)
        else:
            Q2.append(c2)
            Q2.append(c1)
     
    return 0 if Q1 else 1


winner = play(Q1,Q2,set(),set())
w_deck = Q2 if winner else Q1
ans1 = 0

for i,c in enumerate(list(w_deck).__reversed__()):
        ans1 += ((i+1)*c)
print(ans1)
