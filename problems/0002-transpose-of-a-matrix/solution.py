def transpose_matrix(a: list[list[int | float]]) -> list[list[int | float]]:
    meta = []
    for i in range(len(a[0])):
        var = []
        for j in range(len(a)):
            var.append(a[j][i])
        meta.append(var)
    return meta
