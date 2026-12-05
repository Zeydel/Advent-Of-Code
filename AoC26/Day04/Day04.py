# Function to find the length of the shortest instruction
def get_shortest_instruction(barcode):
    
    # Start by guessing that there exists an instruction of length 1
    length = 1
    
    while True:
                
        # Assume current instruction length is valid
        valid = True
        
        # For every integer up to the length of the current instruction
        for i in range(length):
            
            # Find all characters that would necessarily be printed by
            # this placce in the instruction. Remove '?'
            segment = set(barcode[i::length]) - set('?')
            
            # If there is more than one character, validity is broken. Break loop
            if len(segment) > 1:
                valid = False
                break
            
        # If valid, return current length
        if valid:
            return length
        
        # Increment length
        length += 1
        
        

# Open file and read as lines
file = open('input.txt', 'r')
barcodes = [line.strip() for line in file.readlines()]

# Init total length as zero
total_length = 0

# For every barcode in barcodes, add the length of the shortest instruction
for barcode in barcodes:
    total_length += get_shortest_instruction(barcode)
    
# Join all barcodes together
long_barcode = ''.join(barcodes)

# Get the length of the shortest instruction for the long barcode
long_barcode_instruction_length = get_shortest_instruction(long_barcode)
    
# Print the results
print(f'The total length of all instructions is {total_length}')
print(f'The length of the instruction for the long barcode is {long_barcode_instruction_length}')