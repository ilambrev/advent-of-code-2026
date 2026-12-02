from collections import Counter

file_path = "day_02_sample_data_part_2.txt"

file = open(file_path, "r")
paths = file.read().split()
file.close()

pattern = "roygbv"
length = len(pattern)

for path in paths:
    colors = Counter(path)
    index = 0
    total_distance = 0

    while colors:
        for i in range(length):
            longest_path = length - i
            color_index = (index+longest_path) % length
            color = pattern[color_index]

            if color in colors:
                total_distance += longest_path
                colors[color] -= 1
                index = color_index

                if colors[color] == 0:
                    del colors[color]

                break

    print(total_distance)
