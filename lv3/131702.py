from itertools import product


def solution(clock_hands):
    # 첫 행의 회전 횟수(각 0~3)만 정하면 나머지는 결정된다. (i-1, j)를 12시로 맞출 수 있는 것은 이제 (i, j)뿐이기 때문이다. 첫 행 4^n가지를 모두 해 보고 마지막 행까지 0이 되는 경우의 최소 횟수를 고른다.
    # 시간 복잡도: O(4^n * n^2)
    n = len(clock_hands)

    def rotate(grid, r, c, times):
        for nr, nc in ((r, c), (r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < n:
                grid[nr][nc] = (grid[nr][nc] + times) % 4

    best = float("inf")
    for first_row in product(range(4), repeat=n):
        grid = [row[:] for row in clock_hands]
        count = 0
        for c, times in enumerate(first_row):
            rotate(grid, 0, c, times)
            count += times

        for r in range(1, n):
            for c in range(n):
                times = (4 - grid[r - 1][c]) % 4
                rotate(grid, r, c, times)
                count += times

        if not any(grid[n - 1]):
            best = min(best, count)

    return best
