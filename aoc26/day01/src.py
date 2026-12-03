from collections import defaultdict

lines = open("input.txt",'r').read().strip()
lines = lines.split("\n")

freq = defaultdict(int)
for l in lines:
    freq[int(l)]+=1

sorted_freq = (sorted(freq,key=lambda x: freq[x]))

ans1 = 1
for x in sorted_freq[-3:]:
    ans1 *= x
print (ans1) 

ans2 = 1
for x in sorted_freq[:3]:
    ans2 *= x
print (ans2) 
