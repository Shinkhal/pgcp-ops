import sys

current_word = None
current_count = 0

# assumption : output of the follwing is fed through stdin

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