
lines = open("input.txt").read().strip().splitlines()

foods = []
all_ingredients = set()
for l in lines:
    ingredients,allergies = l.split(" (contains ")
    allergies = allergies[:-1].split(", ")
    ingredients = ingredients.split()
    for i in ingredients:
        all_ingredients.add(i)
    foods.append((ingredients,allergies))

possible = {}

for I,A in foods:
    for a in A:
        if a not in possible:
            possible[a] = list(I)
        else:
            new_pos = list(possible[a])
            for i in possible[a]:
                if i not in I:
                    new_pos.remove(i)
            possible[a] = new_pos

possible_ingredients = set()
found = []
for I in possible.values():
    if len(I) == 1:
        found.append(I[0])
    for i in I:
        possible_ingredients.add(i)

ans1 = 0
for I,_ in foods:
    for i in I:
        if i not in possible_ingredients:
            ans1+=1

while len(found)<len(possible):
    for a in possible:
        p_i = possible[a]
        if len(p_i) == 1:
            continue
        new_pos = list(p_i)
        for i in p_i:
            if i in found:
                new_pos.remove(i)
        possible[a] = new_pos
        if len(new_pos) == 1:
            found.append(new_pos[0])

ans2 = []
for k in sorted(possible.keys()):
    ans2.append( possible[k][0])

print(ans1)
print(",".join(ans2))