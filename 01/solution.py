import sys
from collections import Counter

path = sys.argv[1]
with open(path) as f:
    data = f.read().splitlines()

ctr1 = Counter(data)

common = ctr1.most_common(3)

result1 = int(common[0][0]) * int(common[1][0]) * int(common[2][0])





print(result1)
