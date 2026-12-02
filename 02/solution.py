import sys
from enum import Enum

path = sys.argv[1]
with open(path) as f:
    data = f.read().strip()

distance = 0

class waypoint(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5

for x in data:
    distance += (6 - ((distance - waypoint[x].value) % 6))

print(distance)

