file_path = "day_02_sample_data_part_1.txt"

file = open(file_path, "r")
paths = file.read().split()
file.close()

pattern = "roygbv"

for path in paths:
    index = 0
    total_distance = 0

    for color in path:
        color_index = pattern.index(color)
        if color_index <= index:
            distance = len(pattern) - abs(color_index - index)
        else:
            distance = color_index - index

        total_distance += distance

        index = color_index

    print(total_distance)
