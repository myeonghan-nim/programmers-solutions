def solution(matrix_sizes):
    # 구간 DP: cost[i][j]는 i번부터 j번 행렬까지 곱하는 최소 횟수이고, 마지막으로 곱하는 경계 k를 모두 시도해 짧은 구간부터 채운다.
    # 시간 복잡도: O(n^3)
    n = len(matrix_sizes)
    # i번 행렬의 크기는 dims[i] x dims[i + 1]이다.
    dims = [r for r, _ in matrix_sizes] + [matrix_sizes[-1][1]]
    cost = [[0] * n for _ in range(n)]
    for length in range(1, n):
        for i in range(n - length):
            j = i + length
            cost[i][j] = min(cost[i][k] + cost[k + 1][j] + dims[i] * dims[k + 1] * dims[j + 1] for k in range(i, j))
    return cost[0][n - 1]
