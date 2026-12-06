import numpy as np
import heapq
from collections import Counter

data = np.loadtxt("inputs/day-1.txt", dtype="int")
ids = data.tolist()
counter = Counter(ids)

# part 1
top3 = heapq.nlargest(3, counter.values()) 

# part 2
# top3 = heapq.nsmallest(3, counter.values())

res = 1 
for k, v in counter.items():
    if v in top3: res *= k

print(res)
