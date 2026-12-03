lines = open("input.txt",'r').read().strip()
G = lines.split("\n")
R, C = len(G), len(G[0])

ans1 = 0
ans2 = 0
for i in range(R):
    for j in range(C):
        if G[i][j] == "#": #top left corner of square
            for l in range(R-i):
                for k in range(1,C-j):
                    if G[i+l][j+k] == "#": #rightmost corner of square
                        if i+k<R and j-l>=0 and j+k-l>=0 and i+k+l<R and j+k-l<C:
                            is_square = (G[i+k][j-l]=="#" and G[i+k+l][j+k-l]=="#")
                            ans2 += is_square
                            ans1 += is_square and (l==0)
print(ans1)
print(ans2)