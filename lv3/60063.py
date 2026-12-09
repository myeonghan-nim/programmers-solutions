from collections import deque


def solution(board):
    # 로봇을 (윗칸 또는 왼칸의 행, 열, 세로 여부)로 나타내고 BFS로 최소 시간을 구한다. 회전은 축과 방향을 따로 따지지 않고, 회전하는 쪽 두 칸이 비어 있으면 그쪽으로 갈 수 있는 두 상태를 한꺼번에 만든다.
    # 시간 복잡도: O(N^2)
    n = len(board)

    def free(r, c):
        return 0 <= r < n and 0 <= c < n and board[r][c] == 0

    def neighbors(r, c, vertical):
        dr, dc = (1, 0) if vertical else (0, 1)
        for mr, mc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if free(r + mr, c + mc) and free(r + dr + mr, c + dc + mc):
                yield r + mr, c + mc, vertical
        if vertical:
            for side in (1, -1):
                if free(r, c + side) and free(r + 1, c + side):
                    left = min(c, c + side)
                    yield r, left, False
                    yield r + 1, left, False
        else:
            for side in (1, -1):
                if free(r + side, c) and free(r + side, c + 1):
                    top = min(r, r + side)
                    yield top, c, True
                    yield top, c + 1, True

    dist = {(0, 0, False): 0}
    queue = deque(dist)
    while queue:
        r, c, vertical = state = queue.popleft()
        # 로봇의 두 번째 칸은 오른쪽이나 아래쪽에 있으므로 그 칸만 도착 칸과 비교하면 된다.
        if (r + vertical, c + (not vertical)) == (n - 1, n - 1):
            return dist[state]
        for nxt in neighbors(r, c, vertical):
            if nxt not in dist:
                dist[nxt] = dist[state] + 1
                queue.append(nxt)
