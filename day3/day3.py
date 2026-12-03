import math

with open('day3/input.txt') as f:
    lines = f.readlines()

tree_map = []
for line in lines:
    tree_map.append([True if char == "#" else False for char in line.strip()])

total = 0
for x in range(len(tree_map)):
    row = tree_map[x]
    i1s= [i for i, x in enumerate(row) if x == True]
    set_vals = [(i,j) for i in i1s for j in i1s if j > i]
    
    for val in set_vals:
        difference = val[1] - val[0]
        
        try:
            if tree_map[x+difference][val[0]] and tree_map[x+difference][val[1]]:
                total += 1
        except:
            continue

print(total)


trees = [(j,i) for j in range(len(tree_map)) for i, x in enumerate(tree_map[j]) if x == True]
vectors = [[vec2,vec,(vec[0]-vec2[0],vec[1]-vec2[1])] for vec in trees for vec2 in trees if vec[0]-vec2[0] >0  and vec[1]-vec2[1] > 0]
print(len(vectors))
for j, vector1 in enumerate(vectors):
    print(j/len(vectors)*100, "%")
    for h in range(j,len(vectors)):
        vector2 = vectors[h]
        if vector1[2] == vector2[2]:
            
            disty = vector1[0][1]-vector2[0][1]
            distx = vector1[0][0]-vector2[0][0]
            if disty == 0 or distx == 0:
                continue
            if (disty/distx)*vector1[1][0] == vector1[1][1]:
                continue
            if vector1[1][0] == vector2[0][0] and vector1[1][1] == vector2[0][1]:
                continue
            side_dr, side_dc = vector1[2]
            if distx * side_dr + disty * side_dc != 0:
                continue
            if distx**2 + disty**2 != side_dr**2 + side_dc**2:
                continue
            
            # if vector1[0][0] == vector2[1][0] or vector1[0][1] == vector2[1][1]:
            #     continue
            distance = math.sqrt((vector1[2][0]**2)+(vector1[2][1]**2))
            if distance == math.sqrt(((vector1[0][0]-vector2[0][0])**2)+((vector1[0][1]-vector2[0][1])**2)):
                total +=1
print(total)
