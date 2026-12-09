def solution(arrows):
    # 새 선분이 이미 방문한 점에 닿을 때마다 방이 하나 생긴다. 대각선 두 개가 칸 가운데서 교차하는 경우도 점으로 잡으려고, 화살표 하나를 반 칸짜리 두 걸음으로 나눠 걷는다.
    # 시간 복잡도: O(n) (n은 arrows 길이)
    directions = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]

    current = (0, 0)
    visited_vertices = {current}
    visited_edges = set()
    rooms = 0

    for arrow in arrows:
        dx, dy = directions[arrow]

        for _ in range(2):
            nxt = (current[0] + dx, current[1] + dy)

            edge = (current, nxt) if current < nxt else (nxt, current)  # 방향과 상관없이 같은 선분으로 보려고 두 끝점을 정렬

            if edge not in visited_edges:
                if nxt in visited_vertices:
                    rooms += 1

                visited_edges.add(edge)
                visited_vertices.add(nxt)

            current = nxt

    return rooms
