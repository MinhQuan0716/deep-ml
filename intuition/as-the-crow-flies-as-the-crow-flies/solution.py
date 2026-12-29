def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    res = []
    for i in range(len(a)):
       res.append((b[i] - a[i])**2)
    return sum(res) ** 0.5
