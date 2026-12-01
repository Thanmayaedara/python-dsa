import heapq

def num_parking_spots(entries):
    sorted_entries = sorted(entries, key=lambda x: x[0])
    ends = []

    for start, end in sorted_entries:
        if ends and ends[0] <= start:
            heapq.heappop(ends)
        heapq.heappush(ends, end)

    return len(ends)


def max_overlapping_count(n, entries):
    if n == 0 or not entries:
        return 0
    
    diff = [[0] * (n+1) for _ in range(n+1)]
    print(diff)
    max_count = 0

    for start_row, start_col, end_row, end_col in entries:
        diff[start_row][start_col] += 1
        diff[start_row][end_col + 1] -= 1
        diff[end_row + 1][start_col] -= 1
        diff[end_row + 1][end_col + 1] += 1

    #diff array is done, prefix sun on rows\
    
    for i in range(n):
        psum = 0
        for j in range(n+2):
            psum += diff[i][j]
            diff[i][j] = psum

    for i in range(n+2):
        psum = 0
        for j in range(n):
            psum += diff[j][i]
            diff[j][i] = psum
            max_count = max(max_count, psum)

    return max_count







