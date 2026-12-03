cypher = open('input.txt').read().strip().splitlines()
cypher = [int(x) for x in cypher]

for i in range(25,len(cypher)):
    ans = cypher[i]
    found = False
    for j in range(i-25,i-1):
        for k in range(j,i):
            if cypher[j] + cypher[k] == ans:
                found = True
    if not found:
       ans1 = ans
       break
print(ans1)

for i in range(len(cypher)):
    cont = [cypher[i]]
    j = i+1
    while sum(cont)< ans1:
        cont.append(cypher[j])
        j+=1
    if sum(cont) == ans1:
        scont = sorted(cont)
        ans2 = scont[0] + scont[-1]
        print(ans2)
        break
