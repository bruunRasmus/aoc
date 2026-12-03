from math import cos,sin,radians
lines = open("input.txt").read().strip().splitlines()
move = {"W":(0,-1),"E":(0,1),"N":(-1,0),"S":(1,0)}

def turn(dir,angle,theta):
    theta = -theta if angle == "R" else theta 
    theta = radians(theta)
    r,c = dir
    cc = c*cos(theta)+r*sin(theta)
    rr = -c*sin(theta)+r*(cos(theta))
    return [rr,cc]

pos = [0,0]
dir = [0,1]
wp = [-1,10]

for l in lines:
    action,value = l[0],l[1:]
    value = int(value)
    if action in move:
        dr,dc = move[action]
        dr,dc = dr*value,dc*value
        wp[0]+=dr
        wp[1]+=dc
    elif action in ["L","R"]:
        wp = turn(wp,action,value)
    elif action == "F":
        dr,dc = value*wp[0],value*wp[1]
        pos[0]+=dr
        pos[1]+=dc

print(abs(pos[0])+ abs(pos[1]))