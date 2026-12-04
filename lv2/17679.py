def solution(m, n, board):
    # 지울 2×2가 없을 때까지 '지울 칸을 모두 찾기 → 한꺼번에 지우기 → 떨어뜨리기'를 반복한다. 찾는 도중에 지우면 여러 2×2에 걸친 블록을 놓치므로 좌표를 집합에 모아 두었다가 지운다.
    # 블록은 세로로만 떨어지므로 판을 열 단위(columns[col][row])로 저장해, 남은 블록 위에 빈칸을 채우는 것만으로 낙하를 처리한다.
    # 시간 복잡도: O((m * n)^2) (한 번 훑는 데 O(m * n), 훑는 횟수는 최대 m * n / 4번)
    columns = [list(column) for column in zip(*board)]
    answer = 0
    while True:
        matched = set()
        for col in range(n - 1):
            for row in range(m - 1):
                block = columns[col][row]
                if block and block == columns[col][row + 1] == columns[col + 1][row] == columns[col + 1][row + 1]:
                    matched.update(((col, row), (col, row + 1), (col + 1, row), (col + 1, row + 1)))
        if not matched:
            return answer
        answer += len(matched)
        for col in range(n):
            remaining = [columns[col][row] for row in range(m) if (col, row) not in matched]
            columns[col] = [""] * (m - len(remaining)) + remaining
