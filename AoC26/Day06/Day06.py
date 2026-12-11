import math

# Parse instructions into a complete list of neighbor mappings
# for each id
def parse(instructions):
    
    mappings = dict()
    
    # For every line in the instructions
    for line in instructions:
        
        # Get the start and ends of each line
        start, ends = line.split('-')
        
        # Map into a start and a set of ends
        start = int(start)
        ends = {int(end) for end in ends.split(',')}
        
        # Add start to dictionary if it isn't there
        if start not in mappings:
            mappings[start] = set()
            
        # Add the ends
        mappings[start] |= ends
        
        # For each end
        for end in ends:
            
            # Add to dictionary if it isn't there
            if end not in mappings:
                mappings[end] = set()
                
            # Add the start to the ends set of neighbors
            mappings[end] |= {start}
            
    # Retyrb the mappings
    return mappings

# Construct a 2d array to the specifications of the mappings
def consturct_grid(mappings):
    
    # Calculate the needed side length of the grid
    grid_size = int(math.sqrt(len(mappings)))
    
    # Start by finding an element with only two neighbors
    # that will be the upper left corner
    current = -1
    
    for m in mappings:
        
        if len(mappings[m]) == 2:
            current = m
            break
        
    # Keep a list of elements placed
    used = {current}
    
    # Stat constructing the first row
    first_row = [current]
        
    # For every remaining item in the row
    for i in range(grid_size - 1):
        
        # Find an element that has not been used, and has degree less than
        # 4. That must be on the edge
        next_id = -1
        
        for c in mappings[current]:
                        
            if c in used:
                continue
            
            if len(mappings[c]) < 4:
                next_id = c
                break
            
        # Add this new element to the row
        first_row.append(next_id)
        
        # Track the newly added element
        used.add(next_id)
        
        current = next_id
        
    # Add the first row to the grid
    grid = [first_row]
    
    # For every remaining row
    for r in range(1, grid_size):
        
        # Make an empty row
        row = []
        
        # For every element in the row
        for c in range(grid_size):
            
            # Get the element directly above it
            upper = grid[r-1][c]
            
            # Get the set of neighors for the above element. Remove elements
            # already added. That set should only contain one element
            current = list(mappings[upper] - used)[0]
            
            # Add that element to the row
            row.append(current)
            
            # Track the element
            used.add(current)
            
        # Add the row to the grid
        grid.append(row)
        
    # Return the grid
    return grid

# Util function for rotating a grid
def rotate_grid(grid):
    return list(zip(*grid[::-1]))
    
# Util function for flipping a grid
def flip_grid(grid):
    return grid[::-1]
    
# Get a grid representing the coordinates of the grid. Also return a correctly
# aligned grid
def get_coordinate_grid_alignment(grid):
        
    # Make a dictionary of the given id coordinates
    id_coords = dict()
    id_coords[1] = (47,30)
    id_coords[2] = (29,59)
    id_coords[3] = (56,35)
    
    # Construct a grid with the same size as the original grid to store
    # the coordinates
    coord_grid = []
    
    for i in range(len(grid)):
        coord_grid.append([-1] * len(grid))
    
    # We will be rotating the grid, we need to keep track of how many times
    # we have done so
    
    rotations = 0
    
    
    while True:
    
        # Find the row and column of the element with id 1
    
        id1_coords = -1    
    
        for r in range(len(grid)):
            for c in range(len(grid)):
                if grid[r][c] == 1:
                    coord_grid[r][c] = id_coords[1]
                    id1_coords = (r, c)
                
        # Start a search queue with the row ans column,
        # and its given coordinates
        queue = {(id_coords[1], id1_coords)}
        seen = set()
        
        # Assume that the arrangement is valid
        valid = True
        
        # While there are elements in the queue
        while len(queue) > 0:
            
            # Get the row-column and coordinate data
            xy, rc = queue.pop()
            x, y = xy
            r, c = rc
                        
            # If we have seen it already, skip it
            if (r, c) in seen:
                continue
            
            # If we are outside the bounds of the grid, skip it
            if r < 0 or c < 0:
                continue
            if r >= len(grid) or c >= len(grid):
                continue
                        
            # If the points is given, check if they match. If they don't, we
            # have broken validity and break the loop
            if grid[r][c] in id_coords and id_coords[grid[r][c]] != (x, y):
                valid = False
                break
            
            # Put the coordinates into the corresponding row and column
            coord_grid[r][c] = (x, y)
            
            # Add it to seen set
            seen.add((r, c))
            
            # Add the neighbors to the queue
            queue.add(((x+1, y), (r+1, c)))
            queue.add(((x-1, y), (r-1, c)))
            queue.add(((x, y+1), (r, c+1)))
            queue.add(((x, y-1), (r, c-1)))

        # If it is valid, return the grid, along with the corresponding
        # coordinate grid
        if valid:
                        
            return grid, coord_grid
        
        # Rotate the grid 90 degrees
        grid = rotate_grid(grid)
        rotations += 1
        
        # If we have done a full rotation, flip the grid. The combination
        # of these two creates eveyr possible grid alignment
        if rotations % 4 == 0:
            grid = flip_grid(grid)
        
# Get the xy coordinates of a element with a given id
def get_point_coordinates(grid, coord_grid, target_id):
    
    for r in range(len(grid)):
        for c in range(len(grid)):
            
            if grid[r][c] == target_id:
                return coord_grid[r][c]
            
# Open file and read as lines
file = open('input.txt', 'r')
instructions = [line.strip() for line in file.readlines()]

# Parse the instructions
mappings = parse(instructions)

# Construct the grid
grid = consturct_grid(mappings)

# Find the id of the element with the same grid
center_id = grid[len(grid)//2][len(grid)//2]

# Get the coordinate grid, and the newly aligned grid
grid, coord_grid = get_coordinate_grid_alignment(grid)

# Define target point
taget_point = 2026

# Get the xy coordinate of the target point
target_point_coordinates = get_point_coordinates(grid, coord_grid, taget_point)

# Print the results
print(f'The id of the light in the center is {center_id}')
print(f'The point with id {taget_point} has coordinates {target_point_coordinates[0]},{target_point_coordinates[1]}')