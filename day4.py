from collections import Counter 
with open('input.txt') as reader:
  lines = [line.strip() for line in reader.readlines()]

part2 = True # make False for part 1 

if part2:
    lines = "".join(lines)
    lines = [lines]
    print(lines)

res = 0
# needed help with the algorithm..
for inst in lines:
    for k in range(1, len(inst) + 1): 
        slots = [None] * k 
        good = True
        for i in range(len(inst)):
            curr = inst[i]
            if curr == '?':
                continue 
            
            slot = i % k 

            if slots[slot] is None:
                slots[slot] = curr 
            elif slots[slot] != curr:
                good = False 
                break 
        if good:
            res += k
            break

print(res) 
            


