from collections import deque


def solution(rectangle, character_x, character_y, item_x, item_y):
    # 좌표를 2배로 늘려 테두리 칸만 표시한 뒤 BFS로 최단 거리를 구하고 2로 나눈다. 늘리지 않으면 ㄷ자로 꺾인 테두리에서 한 칸 떨어진 두 변이 이웃 칸으로 이어져, 테두리가 아닌 지름길이 생긴다.
    # 시간 복잡도: O(R * S^2) (R: 직사각형 수, S: 좌표 범위 102)
    size = 102
    border = [[False] * size for _ in range(size)]

    for x1, y1, x2, y2 in rectangle:
        for x in range(2 * x1, 2 * x2 + 1):
            for y in range(2 * y1, 2 * y2 + 1):
                if x in (2 * x1, 2 * x2) or y in (2 * y1, 2 * y2):
                    border[x][y] = True

    # 어느 직사각형의 내부에 들어간 점은 바깥 테두리가 아니다
    for x1, y1, x2, y2 in rectangle:
        for x in range(2 * x1 + 1, 2 * x2):
            for y in range(2 * y1 + 1, 2 * y2):
                border[x][y] = False

    start = (2 * character_x, 2 * character_y)
    goal = (2 * item_x, 2 * item_y)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        if (x, y) == goal:
            return dist[goal] // 2
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if border[nx][ny] and (nx, ny) not in dist:
                dist[(nx, ny)] = dist[(x, y)] + 1
                queue.append((nx, ny))
