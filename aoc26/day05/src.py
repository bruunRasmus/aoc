lines = open("input.txt",'r').read().strip()
lines = lines.split("\n")

B = [x.strip()[:-1] for x in lines[0].split("[")[1:]]

def press(state,button,part = 1):
    if len(button) == 1:
        new_state = state + button
    if button[0] == "*":
        new_state = str(int(state)*int(button[1]))
    if button[0] == "/":
        new_state = str(int(state)//int(button[1]))
    if button[1:3] == "->":
        if state == "0":
            new_state = state.replace(button[0],button[-1])
        else:
            new_state = state[1:].replace(button[0],button[-1])

    if button == "bksp":
        new_state = state[:-1]
    if button == "oct":
        new_state = oct(int(state))[2:]
        
    if new_state == "" or new_state[0] != "0":
        new_state = "0"+new_state

    if part == 2 and len(new_state)>5:
        new_state = state

    return new_state


seen1 = set()
def solve1(state,i):
    if i > 3:
        return
    else:
        seen1.add(int(state))
        for b in B:
            solve1(press(state,b),i+1)
    return sum(seen1)

print(solve1("0",0))
new = set(["0"])
seen2 =  set()
while new:
    new_new = set()
    for state in new:
        for b in B:
            new_state = press(state,b,part=2)
            if new_state not in seen2:
                new_new.add(new_state)
                seen2.add(new_state)
    new = new_new
print(sum(map(int,seen2)))



