ranges,your,nearby = open("input.txt").read().split("\n\n")

valid_ranges = {}
for r in ranges.splitlines():
    field,r = r.split(": ")
    valid_ranges[field] = []
    for sr in r.split(" or "):
        lo,hi = sr.split("-")
        valid_ranges[field].append((int(lo),int(hi)))

your = [int(x) for x in your.splitlines()[1].split(",")]
nearby = [[int(x) for x in r.split(",")] for r in nearby.splitlines()[1:]]

ans1 = 0
found = []
valid = {j:list(valid_ranges.keys()) for j in range(len(your))}

N = len(nearby)
for ticket in nearby:
    for j in range(len(ticket)):
        val = ticket[j]
        invalid_fields = [f for f, rs in valid_ranges.items() if not any(lo <= val <= hi for lo, hi in rs)]
                    
        if len(invalid_fields) == len(valid_ranges):
            ans1+= val
        else:
            for field in invalid_fields:
                if field in valid[j]:
                    valid[j].remove(field)
                    if len(valid[j]) == 1:
                        found.append(valid[j][0])
print(ans1)

solved = False
while not solved:
    solved = True
    for j in valid:
        if len(valid[j]) > 1:
            solved = False
            valid[j] = [field for field in valid[j] if field not in found]
            if len(valid[j]) == 1:
                found.append(valid[j][0])

ans2 = 1
for v in valid:
    if 'departure' in valid[v][0]:
        ans2*= your[v]
print(ans2)