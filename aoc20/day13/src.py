lines = open("input.txt").read().strip().splitlines()
start,departures =lines

start = int(start)
departures = [(i,int(x)) for i,x in enumerate(departures.split(",")) if x != "x"]

best = start
ans1 = 0
for i,d in departures:
    wait = d-start%d
    if wait<=best:
        best = wait
        ans1 = wait*d
print(ans1)

departures = sorted(departures,key= lambda x: x[1],reverse= True)

n = departures[0][1]
a = (n-departures[0][0])%n
for i in range(1,len(departures)):
    n_i = departures[i][1]
    a_i = (n_i-departures[i][0])%n_i
    j = 0
    while True:
        x = j*n + a
        if x%n_i  == a_i:
            a = x
            n*=n_i
            break
        j+=1
print(a%n)