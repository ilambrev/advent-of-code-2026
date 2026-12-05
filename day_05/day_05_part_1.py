from itertools import product


def read_file_data():
    file_path = "day_05_sample_data.txt"

    file = open(file_path, "r")
    file_data = file.read().split()
    file.close()

    return file_data


def calculate_combination(combination):
    result = 0

    for button in combination:
        if "*" in button:
            result *= int(button[2:-1])
        elif "/" in button:
            result //= int(button[2:-1])
        elif "->" in button:
            index = button.find(">")
            num1 = button[1:2]
            num2 = button[index+1:-1]

            result = int(str(result).replace(num1, num2))
        elif "oct" in button:
            result = int(f"{result:o}")
        elif "bksp" in button:
            result = 0 if len(str(result)) == 1 else int(str(result)[:-1])
        else:
            result = int(button[1:-1]) if result == 0 else int(f"{result}{button[1:-1]}")

    return result


buttons = read_file_data()

buttons_combinations = []

for i in range(1, 4):
    combinations = product(buttons, repeat=i)
    buttons_combinations.extend([c for c in combinations])

numbers = set(calculate_combination(combination) for combination in buttons_combinations)

print(sum(numbers))
