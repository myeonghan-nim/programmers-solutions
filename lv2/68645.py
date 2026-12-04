def solution(n):
    # 삼각형을 왼쪽으로 붙여 r번째 행에 r + 1칸이 있는 표로 보면, 달팽이는 아래 → 오른쪽 → 왼쪽 위 대각선 순서로 방향을 바꾸고, 방향을 바꿀 때마다 나아가는 칸 수가 n, n - 1, ..., 1로 하나씩 줄어든다.
    # 시간 복잡도: O(n^2)
    triangle = [[0] * (row + 1) for row in range(n)]
    moves = [(1, 0), (0, 1), (-1, -1)]
    row, col = -1, 0  # 첫 이동(아래로 한 칸)이 맨 위 꼭짓점에 닿도록 표 바로 위에서 출발한다.
    number = 0
    for leg in range(n):
        d_row, d_col = moves[leg % 3]
        for _ in range(n - leg):
            row, col = row + d_row, col + d_col
            number += 1
            triangle[row][col] = number
    return [value for line in triangle for value in line]
