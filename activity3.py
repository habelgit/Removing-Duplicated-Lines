# Remove duplicate lines from a file
# Set to store unique lines
lines_seen_so_far = set()

print("Eliminating duplicate lines....")

# Open input and output files

with open("Repeated.txt", "r") as inputFile, \
    open("UpdatedFile.txt", "w") as outputFile:
# Read each line from input file
    for line in inputFile:
# Write only if line has not appeared before
        if line not in lines_seen_so_far:
            outputFile.write(line)
            lines_seen_so_far.add(line)

print("Duplicate lines removed successfully.")