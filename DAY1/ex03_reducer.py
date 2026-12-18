import sys

current_word = None
current_count = 0

# The mapper output must be sorted by word before reaching this reducer.

for line in sys.stdin:
    parts = line.strip().split("\t")
    if len(parts) != 2:
        continue
    word, count = parts

    if current_word == word:
        current_count += int(count)
    else:
        if current_word is not None:
            print(f"{current_word}\t{current_count}")
        current_word = word
        current_count = int(count)

# Emit the final word after the input is exhausted.
if current_word is not None:
    print(f"{current_word}\t{current_count}")
