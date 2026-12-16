def read_file_data():
    file_path = "day_08_sample_data.txt"

    file = open(file_path, "r")
    file_data = file.read().split("\n")
    file.close()

    return file_data


seed, password_start, password_length = (p.split(": ")[1] for p in read_file_data())
password_start = int(password_start)
password_length = int(password_length)

min_target_length = password_start + password_length

i = 0

while len(seed) < min_target_length:
    seed = f"{seed}{seed[i:2*i+1][::-1]}"
    i += 1

password = seed[password_start-1:password_start-1+password_length]

print(password)
