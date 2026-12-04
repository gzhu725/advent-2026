from collections import Counter 
with open('input.txt') as reader:
  lines = [line.strip() for line in reader.readlines()]


lines = [list(l) for l in lines]


res1 = 0
for r in range(len(lines)):
  for c in range(len(lines[0])):
    curr = lines[r][c]
    for i in range(1, len(lines[0])):
      if r + i < len(lines) and c + i < len(lines[0]):
            ri = lines[r][c + i]
            dw = lines[r+i][c]
            diag = lines[r+i][c+i]

            # print(ri,dw,diag,curr)
            if curr == '#' and len(set([ri,dw,diag,curr])) == 1:
              res1 += 1

print(res1)

trees = set()

for r in range(len(lines)):
    for c in range(len(lines[0])):
        if lines[r][c] == '#':
            trees.add((r, c))


squares = set()
# NEEDED HELP FOR PART TWO :( 
for r1, c1 in trees:
    for r2, c2 in trees:

        if (r1, c1) == (r2, c2):
            continue

        # Vector from point 1 to point 2
        dr = r2 - r1
        dc = c2 - c1

        
        perp_r = -dc
        perp_c = dr

        # Other two corners
        p3 = (r1 + perp_r, c1 + perp_c)
        p4 = (r2 + perp_r, c2 + perp_c)

        if p3 in trees and p4 in trees:
            # Store all four corners in canonical order
            # so the same square isn't counted multiple times
            square = tuple(sorted([
                (r1, c1),
                (r2, c2),
                p3,
                p4
            ]))

            squares.add(square)


res2 = len(squares)
print(res2)