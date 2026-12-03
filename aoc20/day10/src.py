from functools import cache

jolts = open('input.txt').read().strip().splitlines()
jolts = [0] + sorted([int(x) for x in jolts]) + [3+max(int(j) for j in jolts)]

diffs = [0 for _ in range(4)]
diffs_list = []
for i in range(len(jolts)-1):
    d = jolts[i+1]-jolts[i]
    diffs[d] += 1
    diffs_list.append(d)

@cache
def solve(lst):
    if len(lst) == 1:
        return 1
    if lst[0] + lst[1] <=3:
        c_lst = list(lst[1:])
        c_lst[0] += lst[0]
        return solve(tuple(c_lst)) + solve(lst[1:])
    else:
        return solve(lst[1:])
    
print(diffs[1]*(diffs[3]))
print(solve(tuple(diffs_list)))