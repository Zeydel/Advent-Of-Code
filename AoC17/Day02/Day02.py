# Parse the input into list of lists of numbers
def parse(lines):
    
    number_lines = []
    
    for line in lines:
        
        number_lines.append([int(n) for n in line.split()])
        
    return number_lines

# Get the difference between the highest and lowest number
def get_max_difference(line):
    return max(line) - min(line)

# Get the result of the division between the only two numbers
# that are divisible without a remainder
def get_division(line):
    
    # For every pair of numbers
    for n1 in line:
        for n2 in line:
            
            if n1 == n2:
                continue
            
            # If the modulo remainder is zero
            if n1 % n2 == 0:
                
                # Return the division result
                return n1 // n2
    
    # If not possible, return infinity
    return float('inf')

# Read input and convert to ints
f = open('input.txt', 'r')
lines = [line for line in f.read().strip().split('\n')]

# Pase the input
lines = parse(lines)

# Init solution vars
total_difference = 0
total_division = 0

# For every line
for line in lines:
    
    # Add the values to the results 
    total_difference += get_max_difference(line)
    
    total_division += get_division(line)
    
# Print the results
print(f'The sum of diffences between the biggest and smallest values is {total_difference}')
print(f'The sum of divisions between the only possible values is {total_division}')