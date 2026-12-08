# could not get the smarter math algorithm..implemented naive .



from math import isqrt

with open('input.txt') as reader:
  lines = [line.strip() for line in reader.readlines()]

part2 = True

seed = lines[0].split(' ')[1]
start = int(lines[1].split( )[-1])
length = int(lines[2].split( )[-1])

if part2:
    start += 100000000000000


# Naive
# step = 1
# seed = list(seed)
# ptr = 0
# while len(seed) < (start + 1 + length + 1):

#     added_chars = seed[ptr: ptr + step]
#     added_chars = added_chars[::-1]
    
#     seed.extend(added_chars)

#     ptr += 1
#     step +=1



# print("".join(seed[start - 1:start + length  -1 ]))

def get_char(index):
    n = len(seed)

    if n == 1:
        return seed[0]
    

    while index >= n:
        d = index - n 

        k = (1 + isqrt(8 * d + 1)) // 2

        offset  = d - k * (k - 1) // 2

        index = 2 * k - 2 - offset 
    
    return seed[index]


result = "".join(get_char(i) for i in range(start - 1, start + length - 1 ))

print(result)