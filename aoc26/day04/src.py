from collections import defaultdict
lines = open("input.txt",'r').read().strip()

lines_part1 = lines.split("\n")
lines_part2 = ["".join(lines_part1)]

for l in [lines_part1,lines_part2]:
    ans = 0
    for barcode in l:
        pos = defaultdict(list)
        for i in range(len(barcode)):
            pos[barcode[i]].append(i)
            
        for x in range(1,len(barcode)+1):
            occ = set()
            flag = False
            for c in pos:
                if c == "?":
                    continue
                if flag:
                    break
                rems = set(a%x for a in pos[c])
                for r in rems:
                    if r in occ:
                        flag = True
                        break
                    else:
                        occ.add(r)
            if not flag:
                ans += x
                break
    print(ans)

