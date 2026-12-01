def part_1(input_data: str, part1: bool=True):
    """Return first solution of puzzle."""
    if input_data == "": return ""
    
    input_data = input_data.splitlines()
    id_count = dict()
    for id in input_data:
        id_count[id] = id_count.get(id, 0) + 1
        
    sorted_id_count = sorted(id_count.items(), key=lambda item: (-item[1], item[0]))
    
    if part1:
        return int(sorted_id_count[0][0]) * int(sorted_id_count[1][0]) * int(sorted_id_count[2][0])
    else:
        return int(sorted_id_count[-1][0]) * int(sorted_id_count[-2][0]) * int(sorted_id_count[-3][0])

def part_2(input_data: str):
    """Return second solution of puzzle."""
    if input_data == "": return ""
    
    return part_1(input_data, part1=False)
