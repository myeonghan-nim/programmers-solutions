from collections import deque


def solution(maps):
    # 답은 (출발 → 레버 최단 거리) + (레버 → 출구 최단 거리)다. 이동은 양방향이라 출발 → 레버 거리는 레버 → 출발 거리와 같으므로, 레버에서 너비 우선 탐색을 한 번만 하면 두 거리를 모두 얻는다
    # 시간 복잡도: O(행 * 열)
    rows, columns = len(maps), len(maps[0])
    positions = {}
    for row, line in enumerate(maps):
        for column, cell in enumerate(line):
            if cell in "SLE":
                positions[cell] = (row, column)

    distances = {positions["L"]: 0}
    queue = deque([positions["L"]])
    while queue:
        row, column = queue.popleft()
        for neighbor in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            next_row, next_column = neighbor
            if 0 <= next_row < rows and 0 <= next_column < columns and maps[next_row][next_column] != "X" and neighbor not in distances:
                distances[neighbor] = distances[(row, column)] + 1
                queue.append(neighbor)

    if positions["S"] not in distances or positions["E"] not in distances:
        return -1
    return distances[positions["S"]] + distances[positions["E"]]
