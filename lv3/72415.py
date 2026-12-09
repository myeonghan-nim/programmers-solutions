from collections import deque
from functools import cache


def solution(board, r, c):
    # 제거한 카드 종류 집합과 커서 위치를 상태로 둔 메모이제이션 탐색이다. 다음에 지울 종류를 고르고 두 장 중 어느 쪽을 먼저 뒤집을지 정하면, 이동 비용은 현재 보드에서 BFS로 구한다.
    # 시간 복잡도: O(2^K * 16 * K * 16), K는 카드 종류 수(최대 6)
    kinds = sorted({v for row in board for v in row if v})
    cells = {k: [(i, j) for i in range(4) for j in range(4) if board[i][j] == k] for k in kinds}

    def distance(removed, start, goal):
        def has_card(i, j):
            return board[i][j] and board[i][j] not in removed

        dist = {start: 0}
        queue = deque([start])
        while queue:
            i, j = queue.popleft()
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ni, nj = i + di, j + dj
                if not (0 <= ni < 4 and 0 <= nj < 4):
                    continue
                # Ctrl 이동은 카드에 닿거나 다음 칸이 벽이면 멈춘다.
                ci, cj = ni, nj
                while not has_card(ci, cj) and 0 <= ci + di < 4 and 0 <= cj + dj < 4:
                    ci, cj = ci + di, cj + dj
                for nxt in ((ni, nj), (ci, cj)):
                    if nxt not in dist:
                        dist[nxt] = dist[(i, j)] + 1
                        queue.append(nxt)
        return dist[goal]

    @cache
    def best(removed, pos):
        if len(removed) == len(kinds):
            return 0
        result = float("inf")
        for k in kinds:
            if k in removed:
                continue
            a, b = cells[k]
            after = removed | {k}
            # Ctrl 이동은 거꾸로 되돌릴 수 있다는 보장이 없어 a→b와 b→a를 따로 구한다. Enter 두 번은 어느 순서든 2회다.
            first_a = distance(removed, pos, a) + distance(removed, a, b) + 2 + best(after, b)
            first_b = distance(removed, pos, b) + distance(removed, b, a) + 2 + best(after, a)
            result = min(result, first_a, first_b)
        return result

    return best(frozenset(), (r, c))
