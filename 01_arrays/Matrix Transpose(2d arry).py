g = [[1, 2, 3], [4, 5, 6]]

def transpose_matrix(g):

    R = len(g)
    C = len(g[0])

    ans = [[0] * R for _ in range(C)]
    for r in range(R):
        for c in range(C):
            ans[c][r] = g[r][c]

    return ans

print(transpose_matrix(g))
