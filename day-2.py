from collections import Counter
file = open("inputs/day-2.txt", "r")
content = file.read()

char_to_int = { 
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5,
}

def calculate_distance(content):
    res = 0
    start = 'r'

    for c in content:
        if c not in char_to_int: continue
        steps = char_to_int[c] - char_to_int[start]
        res += steps if steps > 0 else steps + 6
        start = c
    return res

# part 1
print(calculate_distance(content))

cnt = Counter(list(content))
order = ['r', 'v', 'b', 'g', 'y', 'o']
sorted_program = ""
for c in order:
    sorted_program += cnt[c] * c 

# part 2
print(calculate_distance(sorted_program))


# optimal solution for pt. 2
#
# cnt = Counter(list(content))
# new_distance = 0
# order = ['r', 'v', 'b', 'g', 'y', 'o']
# i = 6

# for c in order:
#     new_distance += i * cnt[c]
#     i -= 1

# part 2
# print(new_distance)

