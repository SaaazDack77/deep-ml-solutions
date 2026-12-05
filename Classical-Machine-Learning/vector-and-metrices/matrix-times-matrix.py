def matrixmul(a, b):
    
    if len(a[0]) != len(b):
        return -1

    rows = len(a)
    cols = len(b[0])

    result = [[0 for _ in range(cols)] for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            for k in range(len(b)):
                result[i][j] += a[i][k] * b[k][j]

    return result

