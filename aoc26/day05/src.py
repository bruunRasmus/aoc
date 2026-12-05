from collections import deque
lines = open("test.txt",'r').read().strip()
lines = lines.split("\n")

B = [x.strip()[:-1] for x in lines[0].split("[")[1:]]

#Assumes no state reaches 5 chars in 3 steps, safe for 1 digit ops
def press(state,button):
    if len(button) == 1:        new_state = state*10 + int(button)
    if button[0] == "*":        new_state = state*int(button[1])
    if button[0] == "/":        new_state = state//int(button[1])
    if button == "bksp":        new_state = state//10
    if button == "oct":         new_state = int(oct(state)[2:])
    if button[1:3] == "->":     new_state = int(str(state).replace(button[0],button[-1]))
    if len(str(new_state))>=5:  new_state = state
    
    return new_state

Q = deque([(0,0)])
seen =  set()
ans1 = ans2 = 0
while Q:
    state,i = Q.popleft()
    for b in B:
        new_state = press(state,b)
        if new_state not in seen:
            Q.append((new_state,i+1))
            seen.add(new_state)
            if i <3:
                ans1 += int(new_state)
            ans2+=int(new_state)

print(ans1,ans2)