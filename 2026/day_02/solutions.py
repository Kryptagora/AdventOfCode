def part_1(input_data: str):
    """Return first solution of puzzle."""
    if input_data == "": return ""

    sequence = "roygbv"

    total_count = 0
    raster_position = 0

    for instruction in input_data:
        steps_count = 1
        while True:
            if instruction == sequence[(raster_position+steps_count) % len(sequence)]:
                break

            steps_count += 1

        raster_position += steps_count
            
        total_count += steps_count
    
    return total_count









def part_2(input_data: str):
    """Return second solution of puzzle."""
    if input_data == "": return ""

    sequence = "roygbv"

    letter_count = dict()
    for instruction in input_data:
        letter_count[instruction] = letter_count.get(instruction, 0) + 1

    raster_position = 0
    total_count = 0

    while sum(letter_count.values()) > 0:
        best_letter = None
        best_steps = -1

        for letter, count in letter_count.items():
            if count == 0:
                continue

            steps_count = 1
            while True:
                if letter == sequence[(raster_position + steps_count) % len(sequence)]:
                    break
                steps_count += 1

            if steps_count > best_steps:
                best_steps = steps_count
                best_letter = letter

        letter_count[best_letter] -= 1
        raster_position += best_steps
        total_count += best_steps

    return total_count

