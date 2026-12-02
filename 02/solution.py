import sys
from enum import Enum
from collections import Counter

# Input:
path = sys.argv[1]
with open(path) as f:
    data = f.read().strip()

# Part 1:
class waypoint(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5

def getDistance(data):
    distance = 0
    for x in data:
        distance += (6 - ((distance - waypoint[x].value) % 6))
    return distance

# Part 2:
ctr = Counter(data)

data_rearranged = ""

for x in range(ctr['r']):
    data_rearranged += 'r'
for x in reversed(range(1,6)):
    for y in range(ctr[waypoint(x).name]):
        data_rearranged += waypoint(x).name

# Results: 
print(getDistance(data))

print(getDistance(data_rearranged))

