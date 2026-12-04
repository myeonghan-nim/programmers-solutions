def solution(board):
    # 각 칸을 오른쪽 아래 꼭짓점으로 하는 가장 큰 정사각형의 변 길이를 구한다. 위, 왼쪽, 왼쪽 위 칸에서 끝나는 정사각형 가운데 가장 작은 것에 맞춰야 한 줄을 덧댈 수 있으므로 세 값의 최솟값 + 1이다.
    # 시간 복잡도: O(행 수 * 열 수)
    max_side = 0
    # 맨 앞에 0을 한 칸 덧대어 첫 행과 첫 열에서도 경계 검사 없이 같은 식을 쓴다.
    previous_sides = [0] * (len(board[0]) + 1)
    for row in board:
        sides = [0]
        for c, cell in enumerate(row, 1):
            if cell:
                sides.append(min(previous_sides[c], previous_sides[c - 1], sides[c - 1]) + 1)
            else:
                sides.append(0)
        max_side = max(max_side, max(sides))
        previous_sides = sides
    return max_side**2
