def solution(rows, columns, queries):
    # 회전마다 테두리 칸의 좌표를 왼쪽 위 꼭짓점부터 시계방향으로 한 바퀴 모으고, 각 칸의 숫자를 다음 칸으로 한 칸씩 옮긴다. 옮긴 숫자들 중 가장 작은 것이 그 회전의 답이다.
    # 시간 복잡도: O(rows * columns + len(queries) * (rows + columns))
    board = [[row * columns + col + 1 for col in range(columns)] for row in range(rows)]
    answer = []
    for x1, y1, x2, y2 in queries:
        top, left, bottom, right = x1 - 1, y1 - 1, x2 - 1, y2 - 1
        # 변마다 시작 꼭짓점은 넣고 끝 꼭짓점은 빼서, 네 꼭짓점이 한 번씩만 들어가게 한다.
        border = (
            [(top, col) for col in range(left, right)]
            + [(row, right) for row in range(top, bottom)]
            + [(bottom, col) for col in range(right, left, -1)]
            + [(row, left) for row in range(bottom, top, -1)]
        )
        numbers = [board[row][col] for row, col in border]
        for (row, col), number in zip(border, numbers[-1:] + numbers[:-1]):
            board[row][col] = number
        answer.append(min(numbers))
    return answer
