# Parse input into set of coordinates for trees
def parse(lines):
    trees = set()
    
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == '#':
                trees.add((x, y))
                
    return trees

# Function to count squares. Works by finding two coordinates in the same ro
# and checking whether the remaining coordinates are in the set
def count_squares(trees):
    
    # Init square count as zero
    squares = 0
    
    # For every pair of trees
    for (x1, y1) in trees:
        for (x2, y2) in trees:
            
            # Skip if they are the same coordinate
            if (x1, y1) == (x2, y2):
                continue
            # Skip if they are in different rows
            if y1 != y2:
                continue
            # Skip if x1 is further along the row than x2
            if x1 >= x2:
                continue
                    
            # Calculate the side length of the square
            x_dif = x2 - x1
            
            # Calculate coordinates for remaining coordinates
            x3, y3 = x1, y1 + x_dif
            x4, y4 = x2, y2 + x_dif
            
            # Skip if they are not in the set
            if (x3, y3) not in trees:
                continue
            if (x4, y4) not in trees:
                continue
            
            # Increment nunmber of squares
            squares += 1
    
    # Return number of squares
    return squares

# Function to count squares, including rotated ones, slightly modified from 
# the above
def count_rotated_squares(trees):
    
    squares = 0
    
    for (x1, y1) in trees:
        for (x2, y2) in trees:
            
            if (x1, y1) == (x2, y2):
                continue
            
            # Skip if y1 is on a higher row than y2
            if y1 > y2:
                continue
            if x1 >= x2:
                continue
            
            # New formula for calculating remaining coordinates
            x_dif = x2 - x1
            y_dif = y2 - y1
            
            x3, y3 = x1 - y_dif, y1 + x_dif
            x4, y4 = x2 - y_dif, y2 + x_dif
            
            if (x3, y3) not in trees:
                continue
            if (x4, y4) not in trees:
                continue
            
            squares += 1
    
    return squares

# Open file and read as lines
file = open('input.txt', 'r')
lines = [line.strip() for line in file.readlines()]

# Parse the list of trees
trees = parse(lines)

# Count the squares
squares = count_squares(trees)
rotated_squares = count_rotated_squares(trees)

print(f'The number of squares is {squares}')
print(f'The number of squares, including rotated ones, is {rotated_squares}')