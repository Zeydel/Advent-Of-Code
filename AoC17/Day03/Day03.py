import math

def layer(n):
    return math.ceil((0.5*(math.sqrt(n))) - 0.5)

def steps(n):
    return layer(n) + abs((n-1) % (2*layer(n)) - layer(n))

def get_neighbor_sum(values, x, y):
    
    neighbor_sum = 0
    
    for cx in range(x-1, x+2):
        for cy in range(y-1, y+2):
            
            if cx == x and cy == y:
                continue
        
            if (cx, cy) not in values:
                continue
            
            neighbor_sum += values[(cx, cy)]
            
    return neighbor_sum
    

# Read input and convert to ints
f = open('input.txt', 'r')
number = int(f.read().strip())

print(steps(number))
