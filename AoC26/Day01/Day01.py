# Make a dictionary with all numbers in a list, along with
# the amount of times they appear
def count_numbers(numbers):
    
    number_count = dict()
    
    for n in numbers:
        
        if n not in number_count:
            number_count[n] = 0
            
        number_count[n] += 1
        
    return number_count
        
# Given a sorted list of tuples of type (count, number), multiply the top three
# most frequent numbers
def get_most_common_product(sorted_number_count, n):
    
    product = 1
    
    for i in range(n):
        
        product *= sorted_number_count[i][1]
        
    return product

# Given a sorted list of tuples of type (count, number), multiply the top three
# least frequent numbers
def get_least_common_product(sorted_number_count, n):
    
    product = 1
    
    for i in range(n):
        
        product *= sorted_number_count[::-1][i][1]
        
    return product

# Open file and read as numbers
file = open('input.txt', 'r')
numbers = [int(line.strip()) for line in file.readlines()]

# Count the numbers
number_count = count_numbers(numbers)

# Create a list of tuples, sorted in reverse order according to count
sorted_number_count = sorted([(number_count[n], n) for n in number_count], reverse=True)

# Get the products of the most and least frequent ids
most_common_product = get_most_common_product(sorted_number_count, 3)
least_common_product = get_least_common_product(sorted_number_count, 3)

# Print the results
print(f'The product of the most common IDs are {most_common_product}')
print(f'The product of the least common IDs are {least_common_product}')