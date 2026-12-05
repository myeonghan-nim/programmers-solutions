from bisect import bisect_left


def solution(city, road):
    # 도로를 카메라가 있는 지점마다 끊어 조각으로 나눈다. 카메라가 없는 지점에서 만나는 조각끼리는 제한 없이 오갈 수 있으므로 먼저 한 묶음으로 합친다.
    # 그다음 제한 속도가 높은 카메라부터 그 지점에 닿은 조각들을 합쳐 나가면, 어떤 도시가 1번 도시와 처음 같은 묶음이 되는 순간의 제한 속도가 그 도시까지의 최고 속도다.
    # 시간 복잡도: O(m^2 log m + n * m) (n은 도시 수, m은 도로 수)
    m = len(road)

    cameras = {}  # 카메라 지점 -> 그 지점에서 가장 낮은 제한 속도
    for x1, y1, x2, y2, limit in road:
        point = ((x1 + x2) // 2, (y1 + y2) // 2)
        cameras[point] = min(limit, cameras.get(point, limit))

    def is_on_road(index, x, y):
        x1, y1, x2, y2, _ = road[index]
        return x1 <= x <= x2 and y1 <= y <= y2

    def position_on_road(index, x, y):
        return x if road[index][1] == road[index][3] else y

    # 다른 도로의 카메라가 이 도로 위에 놓일 수도 있으므로, 자기 카메라만이 아니라 모든 카메라 지점을 본다.
    roads_at = {point: [index for index in range(m) if is_on_road(index, *point)] for point in cameras}
    cuts = [[] for _ in range(m)]
    for point, indices in roads_at.items():
        for index in indices:
            cuts[index].append(position_on_road(index, *point))
    for positions in cuts:
        positions.sort()

    def piece_at(index, x, y):
        return index, bisect_left(cuts[index], position_on_road(index, x, y))

    parent = {}

    def find(piece):
        parent.setdefault(piece, piece)
        while parent[piece] != piece:
            parent[piece] = parent[parent[piece]]
            piece = parent[piece]
        return piece

    for i in range(m):
        ax1, ay1, ax2, ay2, _ = road[i]
        for j in range(i):
            bx1, by1, bx2, by2, _ = road[j]
            # 두 도로는 많아야 한 점에서 만나므로, 만난다면 그 점은 겹치는 범위의 시작점이다.
            x, y = max(ax1, bx1), max(ay1, by1)
            if x <= min(ax2, bx2) and y <= min(ay2, by2) and (x, y) not in cameras:
                parent[find(piece_at(i, x, y))] = find(piece_at(j, x, y))

    city_pieces = [piece_at(next(index for index in range(m) if is_on_road(index, x, y)), x, y) for x, y in city]
    speeds = [None] * len(city)

    def record(speed):
        start = find(city_pieces[0])
        for number, piece in enumerate(city_pieces):
            if speeds[number] is None and find(piece) == start:
                speeds[number] = speed

    record(0)
    for point, limit in sorted(cameras.items(), key=lambda camera: -camera[1]):
        anchor = piece_at(roads_at[point][0], *point)
        for index in roads_at[point]:
            _, before = piece_at(index, *point)
            # 카메라 지점은 그 도로의 before번째 조각과 before + 1번째 조각 사이에 있다.
            for piece in ((index, before), (index, before + 1)):
                parent[find(piece)] = find(anchor)
        record(limit)
    return speeds[1:]
