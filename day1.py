from collections import Counter
with open('input.txt') as reader:
  lines = [line.strip() for line in reader.readlines()]

nums = list(map(int, lines))

counts = Counter(nums)

res1 = 1
for k,v in counts.most_common(3):
  res1 *= k

print(res1)

res2 = 1

# print(counts)
for k,v in counts.most_common()[:-4:-1]:
  print(k,v)
  res2 *= k 

print(res2)