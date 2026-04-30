# Read input and convert to ints
f = open('input.txt', 'r')
numbers = f.read().strip()

# Init solution vars
adjecent_matches = 0
opposite_matches = 0

# For every number
for i, n in enumerate(numbers):
    
    # Add number to adjecent total if applicable
    if n == numbers[(i+1) % len(numbers)]:
        adjecent_matches += int(n)
        
    # Add number to opposite total if applicable
    if n == numbers[(i + (len(numbers)//2)) % len(numbers)]:
        opposite_matches += int(n)
        
# Print the results
print(f'The sum of digits that match the adjacent digit is {adjecent_matches}')
print(f'The sum of digits that match the opposite digit is {opposite_matches}')