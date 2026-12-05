# Parse list of buttons into functions that correspond to their actions.
# Actions that reqiore paramters are placed in a tuple with the parameters.
def parse(buttons):
    
    split_buttons = buttons.split(' ')
    
    options = []
    
    for button in split_buttons:
        if len(button) == 3:
            options.append((append, int(button[1])))
        elif '*' in button:
            options.append((multiply, int(button[2])))
        elif '/' in button:
            options.append((divide, int(button[2])))
        elif '->' in button:
            options.append((replace, int(button[1]), int(button[4])))
        elif 'oct' in button:
            options.append((to_octal))
        elif 'bksp' in button:
            options.append((backspace))
            
    return options
        
# Simple function for each possible button on the microwave
def append(val, A):
    return (val * 10) + A

def multiply(val, A):
    return val * A

def divide(val, A):
    return val // A

def replace(val, A, B):
    val_str = str(val)
    
    return int(val_str.replace(str(A), str(B)))

def to_octal(val):
    return int(oct(val)[2:])

def backspace(val):
    
    new_str = str(val)[:-1]
    
    if len(new_str) == 0:
        new_str = '0'
    
    return int(new_str)

# Function to get possible numbers given a maximum number of presses
def get_possible_numbers(options, max_presses):
    
    # Init empty possible numbers
    possible_numbers = set()
    
    # Init queue with zero value and zero depth
    queue = {(0, 0)}
    
    # Init set of already searche numbers
    searched = set()
    
    while len(queue) > 0:
        
        # Get the next value and depth from the queue
        val, depth = queue.pop()
        
        # Add it to list of possible numbers
        possible_numbers.add(val)
        
        # If we have already searched this, continue
        if (val, depth) in searched:
            continue
        
        # Add pair to searched set
        searched.add((val, depth))
        
        # If we have used the maximal number of presses continue
        if depth == max_presses:
            continue
        
        # Go through every action, and append its result to the queue
        for option in options:
            
            if callable(option):
                queue.add((option(val), depth+1))

            elif len(option) == 3:
                
                func, A, B = option
                
                queue.add((func(val, A, B), depth+1))
                
            elif len(option) == 2:
                
                func, A = option
                
                queue.add((func(val, A), depth+1))
                                
    # Return the possible numbers
    return possible_numbers

# Slightly modified from above. Only change is check if we are over
# the maximum alloted digits, and that we no longer care about search depth
def get_possible_numbers_infinite_presses(options, max_digits):
    
    possible_numbers = set()
    
    queue = {0}
    
    searched = set()
    
    max_val = int('9' * max_digits)
    
    while len(queue) > 0:
        
        val = queue.pop()
        
        if val > max_val:
            continue
        
        possible_numbers.add(val)
        
        if val in searched:
            continue
        
        searched.add(val)
        
        for option in options:
            
            if callable(option):
                queue.add(option(val))

            elif len(option) == 3:
                
                func, A, B = option
                
                queue.add(func(val, A, B))
                
            elif len(option) == 2:
                
                func, A = option
                
                queue.add(func(val, A))
                                
    return possible_numbers
    

# Open file and read as lines
file = open('input.txt', 'r')
buttons = file.readline()

# Parse the input
options = parse(buttons)

# Calculate the results
possible_numbers = get_possible_numbers(options, 3)
possible_numbers_infinite_presses = get_possible_numbers_infinite_presses(options, 4)

# Print the results
print(f'The sum of reachable numbers i {sum(possible_numbers)}')
print(f'The sum of possible numbers using infinite presses is {sum(possible_numbers_infinite_presses)}')
