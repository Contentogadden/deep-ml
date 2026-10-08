def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    if len(a) != len(b):
        return [-1]
    else:
        c = []
        for i in range(len(a)):
            meta = []
            for j in range(len(a[i])):
                meta.append(a[i][j] * b[j])
            c.append(sum(meta))
        return c

a = [[1, 2], [2, 4]]
b = [1, 2]

print(matrix_dot_vector(a, b))
