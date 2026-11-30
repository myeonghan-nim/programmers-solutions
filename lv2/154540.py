def solution(maps):
    # 아직 가 보지 않은 땅을 만날 때마다 거기서 상하좌우로 이어진 땅을 전부 따라가며 숫자를 더하면 섬 하나의 합이 나온다. 섬 하나가 최대 10,000칸이라 재귀로 따라가면 재귀 깊이 제한에 걸릴 수 있으므로 스택으로 탐색한다
    # 시간 복잡도: O(행 * 열)
    rows, columns = len(maps), len(maps[0])
    visited = [[False] * columns for _ in range(rows)]
    answer = []
    for start_row in range(rows):
        for start_column in range(columns):
            if maps[start_row][start_column] == "X" or visited[start_row][start_column]:
                continue
            # 스택에 넣는 순간 방문 표시를 해야 같은 칸이 두 번 들어가 두 번 더해지는 일이 없다
            visited[start_row][start_column] = True
            stack = [(start_row, start_column)]
            days = 0
            while stack:
                row, column = stack.pop()
                days += int(maps[row][column])
                for next_row, next_column in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
                    if 0 <= next_row < rows and 0 <= next_column < columns and maps[next_row][next_column] != "X" and not visited[next_row][next_column]:
                        visited[next_row][next_column] = True
                        stack.append((next_row, next_column))
            answer.append(days)
    return sorted(answer) or [-1]
