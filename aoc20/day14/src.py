lines = open("input.txt").read().strip().splitlines()

mem = {}
for l in lines:
    ins,val = l.split(" = ")
    if ins == "mask":
        mask = list(val)
    else:
        add = ins[4:-1]
        val = bin(int(val))[2:]
        val = list("0"*(36-len(val)) + val)
        for i in range(len(mask)):
            if mask[i] != "X":
                val[i] = mask[i]
        val = "".join(val)
        mem[add] = int(val,2)

ans1 = sum(mem.values())
print(ans1)

mem = {}
def set_value(add,val):
    if "X" not in add:
        add = int(add,2)
        mem[add] = val
    else:
        set_value(add.replace("X","1",1),val)
        set_value(add.replace("X","0",1),val)

for l in lines:
    ins,val = l.split(" = ")
    if ins == "mask":
        mask = list(val)
    else:
        add = ins[4:-1]
        val = int(val)
        add = bin(int(add))[2:]
        add = list("0"*(36-len(add)) + add)
        for i in range(len(mask)):
            if mask[i] != "0":
                add[i] = mask[i]
        add = "".join(add)
        set_value(add,val)

ans2 = sum(mem.values())
print(ans2)