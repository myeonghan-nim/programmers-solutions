from collections import Counter


def solution(game_board, table):
    # 보드의 빈칸 덩어리와 테이블의 조각을 각각 "회전해도 같은 대표 모양"으로 바꿔 센다. 조각은 모양이 정확히 같아야만 들어가므로, 대표 모양마다 min(빈칸 수, 조각 수)개씩 채우는 것이 최대다.
    # 시간 복잡도: O(n^2)
    n = len(game_board)

    def normalize(cells):
        min_r = min(r for r, _ in cells)
        min_c = min(c for _, c in cells)
        return tuple(sorted((r - min_r, c - min_c) for r, c in cells))

    def canonical(cells):
        shapes = []
        for _ in range(4):
            cells = [(c, -r) for r, c in cells]  # 90도 회전
            shapes.append(normalize(cells))
        return min(shapes)

    def shapes_of(grid, target):
        seen = [[False] * n for _ in range(n)]
        counter = Counter()
        for i in range(n):
            for j in range(n):
                if grid[i][j] != target or seen[i][j]:
                    continue
                seen[i][j] = True
                stack = [(i, j)]
                cells = []
                while stack:
                    r, c = stack.pop()
                    cells.append((r, c))
                    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                        if 0 <= nr < n and 0 <= nc < n and not seen[nr][nc] and grid[nr][nc] == target:
                            seen[nr][nc] = True
                            stack.append((nr, nc))
                counter[canonical(cells)] += 1
        return counter

    holes = shapes_of(game_board, 0)
    pieces = shapes_of(table, 1)
    return sum(min(count, pieces[shape]) * len(shape) for shape, count in holes.items())
