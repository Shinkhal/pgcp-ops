import sys

# Read one line at a time and emit (word, 1) pairs.
# Sorting is performed between the mapper and reducer.
for line in sys.stdin:
    for word in line.strip().lower().split():
        print(f"{word}\t1")
