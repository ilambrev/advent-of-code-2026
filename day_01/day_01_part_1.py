from collections import Counter
from math import prod


file_path = "day_01_sample_data.txt"

file = open(file_path, "r")
ids = [int(id) for id in file.read().split()]
file.close()

three_most_common_ids = [k for k, _ in sorted(Counter(ids).items(), key=lambda id: id[1], reverse=True)][:3]

print(prod(three_most_common_ids))
