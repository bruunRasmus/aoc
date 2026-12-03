puzzle = "0,14,1,3,7,9"

spoken = {}
i = 0
for x in puzzle.split(","):
    x = int(x)
    spoken[x] = [i,-1]
    last = x
    i+=1

while i<30000000:
    if spoken[last][1] == -1:
        last = 0
    else:
        last = spoken[last][0]-spoken[last][1]

    if last not in spoken:
        spoken[last] = [i,-1]
    else:
        spoken[last][1] = spoken[last][0]
        spoken[last][0] = i
    i+=1

print(last)