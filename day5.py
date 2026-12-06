from itertools import product 
from collections import deque

with open('input.txt') as reader:
  lines = [line.strip() for line in reader.readlines()]

lines = lines[0].split(' ')
inst = [x[1:len(x)-1] for x in lines] # instructions

combos = [
    combo
    for r in range(4)
    for combo in product(inst, repeat=r)
]
  
def solve1(inst):
  res = 0

  for i in inst:
    if i.isdigit():
      if res == 0:
        res = int(i)
      else:
        res = res * 10 + int(i)
    elif '*' in i:
      res *= int(i[1:])
    elif '/' in i:
      res /= int(i[1:])
      res = int(res)
    elif '->' in i:
      old, new = i.split('->')
      res = str(res).replace(old, new)
      res = int(res)
    elif 'oct' in i:
      res = int(oct(res)[2:])
    else:
      res = int(str(res)[0:len(str(res)) - 1]) if res >= 10 else 0
    # print(res)
  return int(res)

results1 = set()

for c in combos:
    results1.add(solve1(c))

print(sum(results1))

# -------------------

def solve2(curr, inst):
    res = curr

    if inst.isdigit():
        if res == 0:
            res = int(inst)
        else:
            old_res = res
            res = res * 10 + int(inst)
            if res > 9999:
                res = old_res

    elif '*' in inst:
        old_res = res
        res *= int(inst[1:])
        if res > 9999:
            res = old_res

    elif '/' in inst:
        res = int(res / int(inst[1:]))

    elif '->' in inst:
        old_res = res
        old, new = inst.split('->')
        res = int(str(res).replace(old, new))
        if res > 9999:
            res = old_res

    elif 'oct' in inst:
        old_res = res
        res = int(oct(res)[2:])
        if res > 9999:
            res = old_res

    else:  # bksp
        res = int(str(res)[:-1]) if res >= 10 else 0

    return res



# needed help with this DFS algorithm...

res2 = {0}
queue = deque([0])

while queue:
    current = queue.popleft()

    for instruction in inst:
        new = solve2(current, instruction)

        if new not in res2:
            res2.add(new)
            queue.append(new)

print(sum(res2))