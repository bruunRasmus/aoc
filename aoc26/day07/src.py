from numpy.linalg import lstsq
lines = open("input.txt",'r').read().strip()
lines = lines.split("\n")

N = len(lines)
A = []
B = []
var2idx = {}
i = 0

def getidx(x):
    global i
    if x not in var2idx:
        var2idx[x] = i
        i+=1
    return var2idx[x]

for l in lines:
    u, rest = l.split(" is ")
    a = [0 for _ in range(3*N)]
    idx = getidx(u)

    if "at" in rest:
        b = tuple(map(int,rest.split("at ")[1].split(",")))
        a[idx] = 1
        
    elif "from" in rest:
        vals,v = rest.split(" from ")
        b = tuple(map(int,vals.split(",")))
        a[idx] = 1
        a[getidx(v)] = -1
       
    elif "between" in rest:
        x,y = rest.split("between ")[1].split(" and ")
        keyword,vals = "between",tuple(sorted((x,y)))
        a[getidx(x)] = 1
        a[getidx(y)] = 1
        a[idx] = -2
        b = (0,0)
    A.append(a)
    B.append(b)


x = lstsq(A,B) #approx solve sys of linear eq w. non-square A. Exact if rank(A) = B
print(x[2],len(B))
print(x[0][getidx("SHOVEL")])
print(x[0][getidx("X")]) 