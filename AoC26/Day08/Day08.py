import math

# Parse the input into the three needed values
def parse(parameters):
    
    seed = parameters[0].split(' ')[1]
    start = int(parameters[1].split(' ')[-1])
    length = int(parameters[2].split(' ')[-1])
    
    return seed, start, length

# Implementation of a function for A002024. Gets how many times we need to
# expand the seed to get to the needed value
def get_expansion(n):
    
    return math.floor((1/2) + math.sqrt(2*n))

# Implementation of a function for A002262. Gets the place in the expansion for
# a given index
def get_place_in_expansion(n):
    
    t = math.floor(math.sqrt(2*(n+1)) + (1/2))

    return ((2*n) - (t**2) + t)//2

# Function for getting a letter at position. Works by finding out which
# earlier index expanded to get to the the current one. Recursion stops when
# we are within the seed string
def get_letter_at_position(seed, position):
    
    # If we are within the seed string, return the character at the position
    if position < len(seed):
        return seed[position]
    
    # Discoutn the length of the seed from the position
    n = position - len(seed)
        
    # Get with expansion it is a part of. (add 1 because f(0) = 0, which we dont
    # want)
    expansion = get_expansion(n + 1)

    # Get the place in the expansion
    place_in_expansion = get_place_in_expansion(n)
    
    # We reverse the string when expanding, so get the place in the reversed string
    place_in_reverse = expansion - (place_in_expansion + 1)
    
    # Calculate the earlier corresponding position
    corresponding_earlier_pos = (expansion + place_in_reverse) - 1
    
    # Recurse
    return get_letter_at_position(seed, corresponding_earlier_pos)

    
# Open file and read as lines
file = open('input.txt', 'r')
parameters = [line.strip() for line in file.readlines()]

# Parse the input
seed, start, length = parse(parameters)

# Init vars
password = ''
long_password = ''

# For each needed letter, get it and append
for i in range(start, start + length):
    
    password += get_letter_at_position(seed, i-1)

# Add a big number to the start
start += 100000000000000

# Repeat above process
for i in range(start, start + length):
    
    long_password += get_letter_at_position(seed, i-1)

# Print the results
print(f'The password is {password}')
print(f'The password when adding a big number to start is {long_password}')