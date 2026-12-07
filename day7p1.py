# I needed help for part 2 so I used Jonathan Paulson's solution.

from collections import deque

with open('input.txt') as reader:
  lines = [line.strip() for line in reader.readlines()]

queue = deque([]) # instruction if not evaluated 

coords = {}

for l in lines:
  inst = l.split(' ')

  queue.append(inst)

while queue: 
    progress = False
    for _ in range(len(queue)):
       
        inst = queue.popleft()
        if 'at' in inst:
        # coord
            coords[inst[0]] = inst[-1].split(',')
            progress = True
        elif 'from' in inst:
            # from a point
            if inst[-1] not in coords:
                queue.append(inst)
                continue
            x,y = list(map(int, coords[inst[-1]]))
            dx,dy = list(map(int, inst[2].split(',')))

            coords[inst[0]] = [x+dx,y+dy]
            progress = True 
        else:
            # btwn 
            if not (inst[-3] in coords and inst[-1] in coords):
                queue.append(inst)
                continue
            coords[inst[0]] = [(int(coords[inst[-1]][0]) + int(coords[inst[-3]][0])) / 2, ((int(coords[inst[-1]][1]) + int(coords[inst[-3]][1])) / 2)]
            progress = True
    if not progress:
         break
        # part 1
    if 'SHOVEL' in coords:
        print(coords['SHOVEL'])
        
    


    