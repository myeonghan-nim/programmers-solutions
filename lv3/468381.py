def solution(grid):
    # 선로가 정해지면 기차가 가는 길은 하나뿐이고, 모든 선로를 지나야 하므로 길이 닿지 않는 빈칸은 비워 둘 수밖에 없다. 그래서 선로를 놓는 방법의 수는 (1, 1)에서 (n, m)까지 가는 길의 수와 같고, 이 길을 DFS로 모두 센다.
    # 같은 선로를 두 번 지나면 같은 길을 되풀이하거나 왔던 길을 되짚어 출발점 밖으로 나가게 된다. 따라서 한 칸은 한 번만 지나고, 가로와 세로로 한 번씩 직진하는 3번 선로만 두 번 지난다.
    # 시간 복잡도: O(3^L) (L은 기차가 지나는 칸 수로 2 * n * m 이하, 칸마다 세 방향으로 갈라진다는 느슨한 상한이며 n * m이 20 이하라 모두 따라가 볼 수 있다)
    n, m = len(grid), len(grid[0])
    steps = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # 방향 번호 0부터 차례로 오른쪽, 아래, 왼쪽, 위
    curves = {frozenset((2, 3)): 4, frozenset((3, 0)): 5, frozenset((0, 1)): 6, frozenset((1, 2)): 7}  # 선로가 닿는 두 변의 방향 번호 -> 곡선 선로 번호
    curved = 4
    # used[row][col]은 그 칸을 지난 방식을 비트로 모은 값이다. 1은 가로 직진, 2는 세로 직진, 4는 곡선이며 1번과 2번 선로 번호와 일부러 맞췄다.
    used = [[0] * m for _ in range(n)]

    def count_routes(row, col, heading, tracks_left):
        if not (0 <= row < n and 0 <= col < m) or grid[row][col] == -1:
            return 0
        cell = grid[row][col]
        tracks_left -= cell > 0
        routes = 0
        for turn in (0, 1, 3):
            next_heading = (heading + turn) % 4
            if turn == 0:
                track = 1 + heading % 2
                if cell not in (0, track, 3) or used[row][col] & (track | curved):
                    continue
                if (row, col) == (n - 1, m - 1):
                    return int(tracks_left == 0)
                mark = track
            else:
                # 들어온 변은 진행 방향의 반대쪽이다.
                track = curves[frozenset(((heading + 2) % 4, next_heading))]
                if cell not in (0, track) or used[row][col]:
                    continue
                mark = curved
            used[row][col] |= mark
            routes += count_routes(row + steps[next_heading][0], col + steps[next_heading][1], next_heading, tracks_left)
            used[row][col] ^= mark
        return routes

    # 3번 선로는 가로와 세로를 모두 지나야 하므로 두 번으로 센다.
    tracks = sum(2 if cell == 3 else 1 for row in grid for cell in row if cell > 0)
    used[0][0] = 1
    return count_routes(0, 1, 0, tracks - 1)
