def maxmin(integers):
    max_and_min = []
    integers.sort()
    max_and_min.append(integers[0])
    max_and_min.append(integers[-1])
    return max_and_min


# print(maxmin([10, 5, 3, 2, 17, 6, 0, -4]))
