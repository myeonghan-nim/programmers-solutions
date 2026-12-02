def solution(grid):
    # (칸, 그 칸에서 나가는 방향)을 하나의 상태로 보면 상태마다 다음 상태와 이전 상태가 하나씩뿐이라, 모든 상태는 정확히 한 사이클에 속한다.
    # 그래서 아직 지나가지 않은 상태에서 출발해 이미 지나간 상태(= 출발 상태)를 다시 만날 때까지 센 걸음 수가 사이클 하나의 길이다.
    # 시간 복잡도: O(RC log RC) (R, C는 행과 열의 수. 상태 4RC개를 한 번씩만 지나가고 마지막에 정렬한다)
    rows, cols = len(grid), len(grid[0])
    dr, dc = (-1, 0, 1, 0), (0, 1, 0, -1)  # 위, 오른쪽, 아래, 왼쪽 순서(시계 방향)로 두어서 우회전은 +1, 좌회전은 -1이 된다
    turn = {"S": 0, "L": -1, "R": 1}
    visited = [[[False] * 4 for _ in range(cols)] for _ in range(rows)]

    lengths = []
    for start_r in range(rows):
        for start_c in range(cols):
            for start_d in range(4):
                r, c, d = start_r, start_c, start_d
                length = 0
                while not visited[r][c][d]:
                    visited[r][c][d] = True
                    length += 1
                    r, c = (r + dr[d]) % rows, (c + dc[d]) % cols  # 격자 끝을 넘어가면 반대쪽 끝으로 돌아온다
                    d = (d + turn[grid[r][c]]) % 4
                if length:
                    lengths.append(length)
    return sorted(lengths)
