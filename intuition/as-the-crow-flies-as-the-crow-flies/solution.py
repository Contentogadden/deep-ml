def distance(a, b):
    meta = [(b[i] - a[i]) ** 2 for i in range(len(a))]
    return int(sum(meta) ** 0.5)