import sys

# Input:
path = sys.argv[1]
with open(path) as f:
    data = f.read().splitlines()

# Variable Setup:
max_size = min(len(data), len(data[0]))
counter1 = 0
counter2 = 0

# Iterating over the grid:
for square_size in range(1, max_size):
    
    for line in range(len(data) - square_size):

        for column in range(len(data[line])):

            if data[line][column] == '#': # Checking for top left corner

                for slant in range(square_size): # Iterating over rotations

                    if column - slant >= 0 and column + (square_size - slant) < len(data[line]): # Preventing string overflow

                        if data[line + slant][column + (square_size - slant)] == '#' and data[line + (square_size - slant)][column - slant] == '#' and data[line + square_size][column + square_size - (2 * slant)] == '#': # Checking the other 3 corners

                            counter2 += 1
                            if slant == 0: # Counter1 only counts non-rotated squares
                                counter1 += 1

            


print(counter1)

print(counter2)

