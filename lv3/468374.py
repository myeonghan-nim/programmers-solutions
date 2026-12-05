def solution(board, commands):
    # 한 번에 한 칸씩만 움직인다. 미는 앱에서 시작해 한 칸 앞에 걸리는 앱을 연쇄로 모두 모은 뒤 한꺼번에 한 칸 옮긴다.
    # 격자를 벗어난 앱은 반대편 격자 바로 바깥에 세워 두고, 다 들어올 때까지 다음 차례에 다시 한 칸씩 미는 앱으로 삼는다. 이렇게 하면 반대편에 있던 앱이 밀려나는 것도 같은 한 칸 밀기로 처리된다.
    # 시간 복잡도: O(c * t * a^2) (c는 명령 수, a는 앱 수, t는 한 명령에서 밀려 나간 앱이 다 들어올 때까지 반복하는 횟수)
    n, m = len(board), len(board[0])
    positions = {}  # 앱의 맨 왼쪽 위 칸 (행, 열)
    sizes = {}
    for row in range(n):
        for col in range(m):
            app = board[row][col]
            if app and app not in positions:
                positions[app] = (row, col)
                sizes[app] = board[row].count(app)

    def is_inside(app):
        row, col = positions[app]
        return 0 <= row <= n - sizes[app] and 0 <= col <= m - sizes[app]

    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for app, arrow in commands:
        row_step, col_step = directions[arrow - 1]
        movers = {app}
        while movers:
            stack = list(movers)
            while stack:
                mover = stack.pop()
                row, col = positions[mover]
                row, col, size = row + row_step, col + col_step, sizes[mover]
                for other, (other_row, other_col) in positions.items():
                    other_size = sizes[other]
                    if other not in movers and row < other_row + other_size and other_row < row + size and col < other_col + other_size and other_col < col + size:
                        movers.add(other)
                        stack.append(other)

            entering = set()
            for mover in movers:
                was_inside = is_inside(mover)
                row, col = positions[mover]
                positions[mover] = (row + row_step, col + col_step)
                if not is_inside(mover):
                    if was_inside:
                        # 가장자리에 붙어 있던 자리에서 격자 길이만큼 되돌리면 반대편 격자 바로 바깥에 붙는다.
                        positions[mover] = (row - row_step * n, col - col_step * m)
                    entering.add(mover)
            movers = entering

    answer = [[0] * m for _ in range(n)]
    for app, (row, col) in positions.items():
        for r in range(row, row + sizes[app]):
            for c in range(col, col + sizes[app]):
                answer[r][c] = app
    return answer
