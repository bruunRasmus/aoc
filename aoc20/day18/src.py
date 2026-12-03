lines = open("input.txt").read().strip().splitlines()

def parse_p(lst):
    simp = []
    i = 0
    while i < len(lst):
        c = lst[i]
        if c != "(":
            simp.append(c)
            i+=1
        else:
            o = j = 1
            while o>0:
                if lst[i+j] == "(":
                    o+=1
                elif lst[i+j] == ")":
                    o-=1
                j+=1
            simp.append(parse_p(lst[i+1:i+j]))
            i+=j
    
    return eval(eval_pres(simp))

def eval(lst):
    a = lst[0]
    for i in range(1,len(lst)-1,2):
        op,b = lst[i],lst[i+1]
        if op == "+":
            a = int(a)+int(b)
        elif op == "*":
            a = int(a)*int(b)
    return a

def eval_pres(lst):
    add = [lst[0]]
    for i in range(1,len(lst)-1,2):
        a = add[-1]
        op,b = lst[i],lst[i+1]
        if op == "+":
            add[-1] = (int(a)+int(b))
        else:
           add.append(op)
           add.append(b)
    return add

ans1 = 0
for l in lines:
    l = l.replace(" ","")
    ans1+=parse_p(list(l))

print(ans1)