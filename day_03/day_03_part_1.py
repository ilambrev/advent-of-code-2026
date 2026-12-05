def read_file_data():
    file_path = "day_03_sample_data.txt"

    file = open(file_path, "r")
    file_data = file.read().split()
    file.close()

    return file_data


def count_squares(map, rows, cols, size):
    tree = "#"
    ground = "."
    counter = 0

    x1, x2, y1, y2 = 0, 1 + size, 0, 1 + size

    while y2 < rows:
        while x2 < cols:
            if map[x1][y1] == tree and map[x1][y2] == tree and map[x2][y1] == tree and map[x2][y2] == tree:
                counter += 1

            x1, x2 = x1 + 1, x2 + 1

        x1, x2, y1, y2 = 0, 1 + size, y1 + 1, y2 + 1

    return counter


map = read_file_data()
rows = len(map)
cols = len(map[0])
squares = 0

sizes = min(rows, cols) - 1

for i in range(sizes):
    squares += count_squares(map, rows, cols, i)

print(squares)
