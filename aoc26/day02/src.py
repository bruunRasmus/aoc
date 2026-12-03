lines = open("input.txt",'r').read().strip()
program = lines.split("\n")[0]

waypoints = "roygbv"
L = len(waypoints)
indicies = {waypoints[i]: i for i in range(L)}

def run_program(program):
    i = 0
    for c in program:
        pos = i%L
        if c == waypoints[pos]:
            i+=L
        else:
            i+=(indicies[c]-pos)%L
    return i

longest_program = sorted(program,key=lambda x: L-indicies[x] if x != "r" else 0)

ans1 = run_program(program)
ans2 = run_program(longest_program)
print(ans1,ans2)