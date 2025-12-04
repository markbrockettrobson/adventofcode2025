class input_row:
    def __init__(self, string):
        direction = string[0] == "R"
        magnitude = int(string[1:])
        self.direction = direction
        self.magnitude = magnitude

    def __repr__(self):
        return f"input_row(direction={'R' if self.direction else 'L'}, magnitude={self.magnitude})"


def input_data():
    with open("Day 1/input.txt", "r") as file:
        data = file.read().strip()

    for line in data.splitlines():
        yield input_row(line)


def move(dial_position, input_row):

    zeros_passed = 0
    if input_row.direction:
        # print(f"Moving right {input_row.magnitude} steps from {dial_position}")

        for step in range(1, input_row.magnitude + 1):
            dial_position += 1
            if dial_position > 99:
                dial_position = 0

            if dial_position == 0:
                zeros_passed += 1

    else:
        # print(f"Moving left {input_row.magnitude} steps from {dial_position}")

        for step in range(1, input_row.magnitude + 1):
            # print(f"  Step {step} of {input_row.magnitude}: ")
            dial_position -= 1
            if dial_position < 0:
                dial_position = 99

            if dial_position == 0:
                # print(" - passed zero!")
                zeros_passed += 1
            # print(f"Dial position now {dial_position}")


    return dial_position, zeros_passed


def main():

    count_of_zeros = 0
    dial_position = 50
    print (f"Starting dial position: {dial_position}")

    for line in input_data().__iter__():
        print(line)
        dial_position, number_of_zeros = move(dial_position, line)
        print(f"Dial position: {dial_position}, passed or landed on {number_of_zeros} zeros")

        count_of_zeros += number_of_zeros


    print(f"Final dial position: {dial_position}")
    print(f"Count of zeros reached: {count_of_zeros}")

if __name__ == "__main__":
    main()