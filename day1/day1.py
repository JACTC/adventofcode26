

with open('day1/input.txt') as f:
    lines = f.readlines()
    
nums = [int(line.strip()) for line in lines]

ids = []
count = []

for num in nums:
    if num in ids:
        count[ids.index(num)] +=1
    else:
        ids.append(num)
        count.append(1)

total = 1

# for i in range(0,3):
#     index = count.index(max(count))
#     total *= ids.pop(index)
#     count.pop(index)
    
for i in range(0,3):
    index = count.index(min(count))
    total *= ids.pop(index)
    count.pop(index)

print(total)
