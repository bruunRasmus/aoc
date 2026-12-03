from copy import deepcopy
instructions_ =  open("input.txt").read().strip().splitlines()
instructions_ = [[x for x in l.split()] for l in instructions_ ]


for ins in range(len(instructions_)):
    if instructions_[ins] == "acc":
        continue
    instructions = deepcopy(instructions_)
    instructions[ins][0] = "jmp" if instructions[ins][0] == "nop" else "nop"
    
    value = i = 0
    seen = set()

    while True:
        if i in seen:
            break
        if i >=len(instructions):
            print("ANS2:",value)
            break
        seen.add(i)

        ins,v = instructions[i]
        v = int(v)

        if ins == "acc":
            value += v
            i+=1
        if ins == "jmp":
            i+= v
        if ins == "nop":
            i+= 1