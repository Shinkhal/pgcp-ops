import sys
# read one line at a time from standard input
# sort the input by word and count the occurrences of each word
for line in sys.stdin:
    for word in line.strip().lower().split():

        print(f"{word}\t1")