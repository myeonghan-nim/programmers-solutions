from collections import deque


def solution(h, grid, panels, seqs):
    # 패널 사이를 오가는 최단 시간을 BFS로 미리 구한 뒤, (활성화한 패널 집합, 마지막으로 활성화한 패널)마다의 최소 시간을 비트마스크 DP로 채운다.
    # 모든 층의 구조가 같아서 같은 층의 두 패널은 그 층 안에서 가는 것이 가장 빠르고, 다른 층의 두 패널은 각자 엘리베이터까지의 거리에 층 차이를 더하면 된다.
    # 시간 복잡도: O(k * n * m + 2^k * k^2)
    n, m, k = len(grid), len(grid[0]), len(panels)
    infinity = float("inf")
    elevator_row, elevator_col = next((row, col) for row in range(n) for col in range(m) if grid[row][col] == "@")

    def distances_from(start_row, start_col):
        distances = [[infinity] * m for _ in range(n)]
        distances[start_row][start_col] = 0
        queue = deque([(start_row, start_col)])
        while queue:
            row, col = queue.popleft()
            for next_row, next_col in ((row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)):
                if 0 <= next_row < n and 0 <= next_col < m and grid[next_row][next_col] != "#" and distances[next_row][next_col] == infinity:
                    distances[next_row][next_col] = distances[row][col] + 1
                    queue.append((next_row, next_col))
        return distances

    maps = [distances_from(row - 1, col - 1) for _, row, col in panels]
    travel = [
        [
            maps[i][row - 1][col - 1] if floor == panels[i][0] else maps[i][elevator_row][elevator_col] + abs(floor - panels[i][0]) + maps[j][elevator_row][elevator_col]
            for j, (floor, row, col) in enumerate(panels)
        ]
        for i in range(k)
    ]

    required = [0] * k
    for before, after in seqs:
        required[after - 1] |= 1 << (before - 1)

    # best[mask][last]는 mask에 든 패널을 모두 활성화했고 마지막으로 활성화한 last번 패널 자리에 서 있을 때의 최소 시간이다.
    best = [[infinity] * k for _ in range(1 << k)]
    for first in range(k):
        if not required[first]:
            best[1 << first][first] = travel[0][first]
    for mask in range(1, 1 << k):
        candidates = [panel for panel in range(k) if not mask >> panel & 1 and required[panel] & mask == required[panel]]
        for last in range(k):
            elapsed = best[mask][last]
            if elapsed < infinity:
                for panel in candidates:
                    next_mask = mask | 1 << panel
                    if elapsed + travel[last][panel] < best[next_mask][panel]:
                        best[next_mask][panel] = elapsed + travel[last][panel]
    return min(best[-1])
