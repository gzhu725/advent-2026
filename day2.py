from collections import Counter 
with open('input.txt') as reader:
  lines = [line.strip() for line in reader.readlines()]

line = lines[0]

def calc_dist(line):
    wp = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv' * 10000000
    res1 = 0

    ptr = 0

    pgrm_ptr = 0
    dist = 0
    while ptr < len(wp) and pgrm_ptr < len(line):
        if line[pgrm_ptr] == wp[ptr]:
            ptr += 1
            dist += 1
            continue 

        ptr += 1
        dist += 1
        if ptr < len(wp) and wp[ptr] == line[pgrm_ptr]:
            # print(dist)
            res1 += dist
            pgrm_ptr += 1
            dist = 0
        

    print(res1)
    return res1

print(calc_dist(line))

def reconstruct_pattern(line):
    # maximimze distance 
    pattern = ""

    cur_weight = 1

    c = Counter(line)
    while any(v != 0 for v in c.values()):
        if cur_weight == 1:
            pattern += ('r' * c['r'])
            c['r'] = 0 
            cur_weight = 6 
        if cur_weight == 2:
            pattern += ('o' * c['o'])
            c['o'] = 0 
            cur_weight -= 1 
        if cur_weight == 3:
            pattern += ('y' * c['y'])
            c['y'] = 0 
            cur_weight -= 1 
        if cur_weight == 4:
            pattern += ('g' * c['g'])
            c['g'] = 0 
            cur_weight -= 1 
        if cur_weight == 5 :
            pattern += ('b' * c['b'])
            c['b'] = 0 
            cur_weight -= 1 
        if cur_weight == 6:
            pattern += ('v' * c['v'])
            c['v'] = 0 
            cur_weight -= 1 
    
    return pattern

new_program = reconstruct_pattern(line)

res2 = calc_dist(new_program)
print(res2)





    
