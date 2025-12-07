with open("05_data.txt") as file:
    data = file.read()

ranges, ids = data.split("\n\n")
ranges = ranges.split("\n")
ids = ids.split("\n")

def merge_ranges(ranges):
    if not ranges:
        return []
    
    tuples = []
    for rng in ranges:
        start, end = map(int, rng.split("-"))
        tuples.append((start, end))
    
    tuples.sort()
    
    merged = [tuples[0]]
    for current in tuples[1:]:
        last = merged[-1]
        if current[0] <= last[1] + 1:
            merged[-1] = (last[0], max(last[1], current[1]))
        else:
            merged.append(current)
    
    return merged

merged_ranges = merge_ranges(ranges)
print(merged_ranges)

print(sum([end-start+1 for start, end in merged_ranges]))
