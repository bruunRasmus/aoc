from collections import deque
lines = open("input.txt",'r').read().strip()
lines = lines.split("\n")

B = [x.strip()[:-1] for x in lines[0].split("[")[1:]]

def press(state,button,part = 1):
    if len(button) == 1: new_state = state + button
    if button[0] == "*": new_state = str(int(state)*int(button[1]))
    if button[0] == "/": new_state = str(int(state)//int(button[1]))
    if button == "bksp": new_state = state[:-1]
    if button == "oct":  new_state = oct(int(state))[2:]
    if button[1:3] == "->":
        if state == "0":
            new_state = state.replace(button[0],button[-1])
        else:
            new_state = state[1:].replace(button[0],button[-1])
        
    if not(new_state.startswith("0")):
        new_state = "0"+new_state

    if part == 2 and len(new_state)>5:
        new_state = state

    return new_state


Q = deque([("0",0)])
seen =  set()
ans1 = ans2 = 0
while Q:
    state,i = Q.popleft()
    for b in B:
        new_state = press(state,b,part=2)
        if new_state not in seen:
            Q.append((new_state,i+1))
            seen.add(new_state)
            if i <3:
                ans1 += int(new_state)
            ans2+=int(new_state)

print(ans1,ans2)