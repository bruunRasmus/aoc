lines = open("input.txt").read().strip().splitlines()

for l in lines:
    floor = 0
    i = 1
    for c in l:
        if c == "(":
            floor+= 1
        else:
            floor -= 1
        if floor < 0:
            print(i)
            break
            
        i+=1
    print(floor)