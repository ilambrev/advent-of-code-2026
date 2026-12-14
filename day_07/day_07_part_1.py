def read_file_data():
    file_path = "day_07_sample_data.txt"

    file = open(file_path, "r")
    file_data = file.read().split("\n")
    file.close()

    return file_data


def find_showel_instruction_index(instructions):
    for index, instruction in enumerate(instructions):
        if "SHOVEL" in instruction:
            return index

    return -1


def find_locations_with_coordinates(instructions):
    locations_with_coordinates = {}
    unprocessed_instructions = []

    for instruction in instructions:
        if "is at" in instruction:
            location, coordinates = instruction.split(" is at ")
            locations_with_coordinates[location] = [int(c) for c in coordinates.split(",")]
        else:
            unprocessed_instructions.append(instruction)

    instructions.clear()
    instructions.extend(unprocessed_instructions)

    return locations_with_coordinates


def find_depending_locations(instructions, locations_with_coordinates, shovel_locations):
    unprocessed_instructions = []

    while True:
        for instruction in instructions:
            if "from" in instruction:
                location, data = instruction.split(" is ")
                diff, parent_location = data.split(" from ")

                if parent_location in locations_with_coordinates:
                    parent_coordinates = locations_with_coordinates[parent_location]
                    diff = [int(c) for c in diff.split(",")]
                    locations_with_coordinates[location] = [parent_coordinates[0] + diff[0], parent_coordinates[1] + diff[1]]
                else:
                    unprocessed_instructions.append(instruction)
            elif "between" in instruction:
                location, data = instruction.split(" is between ")
                parent_locations = data.split(" and ")

                if parent_locations[0] in locations_with_coordinates and parent_locations[1] in locations_with_coordinates:
                    parent_location_1_coordinates = locations_with_coordinates[parent_locations[0]]
                    parent_location_2_coordinates = locations_with_coordinates[parent_locations[1]]
                    coordinate_1 = (parent_location_1_coordinates[0] + parent_location_2_coordinates[0]) // 2
                    coordinate_2 = (parent_location_1_coordinates[1] + parent_location_2_coordinates[1]) // 2
                    locations_with_coordinates[location] = [coordinate_1, coordinate_2]
                else:
                    unprocessed_instructions.append(instruction)

        instructions.clear()
        instructions.extend(unprocessed_instructions)
        unprocessed_instructions.clear()

        if len(shovel_locations) == 2:
            if shovel_locations[0] in locations_with_coordinates and shovel_locations[1] in locations_with_coordinates:
                break
        else:
            if shovel_locations[0] in locations_with_coordinates:
                break


instructions = read_file_data()

shovel_index = find_showel_instruction_index(instructions)
shovel_instruction = instructions.pop(shovel_index)

shovel_locations = []

if "is between" in shovel_instruction:
    shovel_locations = shovel_instruction.split(" is between ")[1].split(" and ")
else:
    shovel_locations.append(shovel_instruction.split(" from ")[1])

locations_with_coordinates = find_locations_with_coordinates(instructions)
find_depending_locations(instructions, locations_with_coordinates, shovel_locations)

shovel_coordinates = []

if len(shovel_locations) > 1:
    parent_1_coordinates = locations_with_coordinates[shovel_locations[0]]
    parent_2_coordinates = locations_with_coordinates[shovel_locations[1]]
    shovel_coordinate_1 = (parent_1_coordinates[0] + parent_2_coordinates[0]) // 2
    shovel_coordinate_2 = (parent_1_coordinates[1] + parent_2_coordinates[1]) // 2
else:
    parent_coordinates = locations_with_coordinates[shovel_locations[0]]
    data = shovel_instruction.split(" is ")[1]
    diff = [int(c) for c in data.split(" from ")[0].split(",")]
    shovel_coordinate_1 = parent_coordinates[0] + diff[0]
    shovel_coordinate_2 = parent_coordinates[1] + diff[1]

print(f"{shovel_coordinate_1},{shovel_coordinate_2}")
