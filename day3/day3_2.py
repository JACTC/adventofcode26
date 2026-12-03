# with open('day3/input copy.txt') as f:
  #  lines = [line.strip() for line in f]
with open('day3/input.txt') as f:
    lines = f.readlines()

# Store all '#' coordinates in a set for O(1) instant lookup
trees = set()
for r, line in enumerate(lines):
    for c, char in enumerate(line):
        if char == '#':
            trees.add((r, c))

total = 0
tree_list = sorted(trees)

# Loop through all pairs of trees (O(T^2) instead of O(T^4))
for i in range(len(tree_list)):
    r1, c1 = tree_list[i]
    for j in range(i + 1, len(tree_list)):
        r2, c2 = tree_list[j]
        
        dr = r2 - r1
        dc = c2 - c1
        
        # Rotate the side vector 90 degrees to find the other two corners
        # Corner 3 = Point 1 + rotated vector (-dc, dr)
        # Corner 4 = Point 2 + rotated vector (-dc, dr)
        for pr, pc in ((-dc, dr), (dc, -dr)):
            c3 = (r1 + pr, c1 + pc)
            c4 = (r2 + pr, c2 + pc)
            
            if c3 in trees and c4 in trees and (r1, c1) < c3 and (r1, c1) < c4:
                total += 1

print(total//2)