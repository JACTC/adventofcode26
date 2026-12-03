
with open('day2/input.txt') as f:
    lines = f.readlines()
    
instructions = lines[0]
ordered_instructions:str

rnum=instructions.count("r")
vnum=instructions.count("v")
bnum=instructions.count("b")
gnum=instructions.count("g")
ynum=instructions.count("y")
onum=instructions.count("o")

ordered_instructions = "r"*rnum + "v"*vnum + "b"*bnum + "g"*gnum + "y"*ynum + "o"*onum
instructions = ordered_instructions

letters = {
    "r":1,
    "o":2,
    "y":3,
    "g":4,
    "b":5,
    "v":6,
    
}
location = 1
distance = 0

for i in instructions:
    difference = location - letters[i]
    if difference < 0:
        distance += abs(difference)
        location += abs(difference)
        location = location % 6
        
    else:
        distance += 6-difference
        location += 6-difference
        location = location % 6

print(distance)
