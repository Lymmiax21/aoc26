import sys

path = sys.argv[1]
with open(path) as f:
    data = f.read().splitlines()

max_size = min(len(data), len(data[0]))
counter = 0

for square_size in range(1, max_size):
    for line in range(len(data) - square_size):
        for column in range(len(data[line]) - square_size):
            if data[line][column] == '#':
                if data[line][column + square_size] == '#' and data[line + square_size][column] == '#' and data[line + square_size][column + square_size] == '#':

                    counter += 1

print(counter)

