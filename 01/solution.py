import sys
from collections import Counter

# Read input
path = sys.argv[1]
with open(path) as f:
    data = f.read().splitlines()

# Part 1
ctr1 = Counter(data)

common = ctr1.most_common(3)

result1 = int(common[0][0]) * int(common[1][0]) * int(common[2][0])

# Part 2
uncommon = ctr1.most_common()

result2 = int(uncommon[uncommon.__len__() - 1][0]) * int(uncommon[uncommon.__len__() - 2][0]) * int(uncommon[uncommon.__len__() - 3][0])

# Print results
print(result1)
print(result2)
