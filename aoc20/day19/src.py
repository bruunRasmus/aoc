from functools import cache
rules_input,messages = open("input.txt").read().strip().split("\n\n")

grammar = {}

for r in rules_input.splitlines():
    name,subrule = r.split(": ")
    grammar[name] = []
    if "\"" in subrule:
        grammar[name].append((subrule[1]))
    else:
        for chain in subrule.split(" | "):
            grammar[name].append(tuple(chain.split()))


@cache
def derives(start, w):
    if not w:
        return False
    for production in grammar[start]:
        if production[0].islower():
            if len(w) == 1 and w == production:
                return True
        elif len(production) == 3:
            pa,pb,pc = production
            for p1 in range(1,len(w)):
                for p2 in range(p1,len(w)):
                    if derives(pa,w[:p1]) and derives(pb,w[p1:p2]) and derives(pc,w[p2:]):
                        return True
        elif len(production) == 2:
            pa, pb = production
            if any(derives(pa, w[:p]) and derives(pb, w[p:]) for p in range(1, len(w))):
                return True
        elif len(production) == 1:
            if derives(production[0], w):
                return True
                
    return False

ans1 = 0
for m in messages.splitlines():
    print(m)
    ans1 += derives("0",m)
print(ans1)

            

