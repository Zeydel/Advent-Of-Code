# Given a series of waypoints, assumed to be infinitely repeating,
# return the distance between two points moving forward.
# Could be memoized to speed up for really long programs
def get_distance(waypoints, current, target):
    
    current_index = waypoints.index(current)
    next_index = waypoints.index(target)
    
    if next_index > current_index:
        return (next_index - current_index)
    elif next_index == current_index:
        return len(waypoints)
    else:
        return (len(waypoints)-current_index)+next_index

# Given a series of waypoints, a program, and a starting points,
# get the total distance moved
def get_total_distance(waypoints, program, start):
    
    current = start

    total_move = 0

    for t in program:
        
        total_move += get_distance(waypoints, current, t)
        
        current = t
        
    return total_move

# Given a series of waypoints, a program, and a starting point,
# return the permutation of the program that results in the
# longest travelling.
# Works on the logic that for each point, the maximum move is to move to the
# next similar point. That means that we only need to find the best order of
# distinct characters in the program, and then repeat each character as necessary
def get_furthest_arrangement(waypoints, program, start):
    
    # Count the number of occurences of each target in the program
    occurences = dict()
    
    for t in program:
        if t not in occurences:
            occurences[t] = 0
        
        occurences[t] += 1

    # Init starting point
    current = start

    # Init set of used targets
    used = set()
    
    # Init new program
    new_program = ''
    
    # While we havent used all distinct characters in the program
    while len(occurences) != len(used):
    
        # Start search for next target
        next_target = ''
        best_dist = -1    
    
        for t in occurences:
            
            # Skip if used
            if t in used:
                continue
            
            # Get distance, save if better
            distance = get_distance(waypoints, current, t)
            
            if distance > best_dist:
                best_dist = distance
                next_target = t
                
        # Add new target to program, as many times as observed in the program
        new_program += next_target * occurences[next_target]
        used.add(next_target)
                
    # Return the new program
    return new_program
        

# Open file and read as single line
file = open('input.txt', 'r')
program = file.readline()

# Init waypoints, these are infinitely repeating in practise
waypoints = 'roygbv'

# Init start point
start = 'r'

# Get the total distance moved, given the program
total_move = get_total_distance(waypoints, program, start)
    
# Get the rearrengement of the program that results in the furthest distance moved
furthest_arrangement = get_furthest_arrangement(waypoints, program, start)

# Get the total distance moved, given the maximal rearrengement
furthest_move = get_total_distance(waypoints, furthest_arrangement, start)

# Print the results
print(f'The total distance moved given the program is {total_move}')
print(f'The total distance mvoed given the maximal rearrengement is {furthest_move}')

