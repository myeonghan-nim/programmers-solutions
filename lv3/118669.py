import heapq


def solution(n, paths, gates, summits):
    # 갔던 길로 그대로 내려오면 intensity가 늘지 않으므로, 출입구에서 산봉우리까지 가는 편도만 보면 된다. 모든 출입구를 시작점으로 넣고 "지나온 등산로 중 가장 긴 시간"을 최소화하는 다익스트라를 돌린다. 산봉우리에 닿으면 더 나아가지 않는다.
    # 시간 복잡도: O((n + E) log E) (E: 등산로 수)
    graph = [[] for _ in range(n + 1)]
    for i, j, w in paths:
        graph[i].append((j, w))
        graph[j].append((i, w))

    is_summit = [False] * (n + 1)
    for summit in summits:
        is_summit[summit] = True

    INF = float("inf")
    intensity = [INF] * (n + 1)
    heap = []
    for gate in gates:
        intensity[gate] = 0
        heap.append((0, gate))
    heapq.heapify(heap)

    while heap:
        cost, node = heapq.heappop(heap)
        if cost > intensity[node] or is_summit[node]:
            continue
        for nxt, w in graph[node]:
            new_cost = max(cost, w)
            # 다른 출입구는 intensity가 0이라 이 조건에서 자연스럽게 걸러진다
            if new_cost < intensity[nxt]:
                intensity[nxt] = new_cost
                heapq.heappush(heap, (new_cost, nxt))

    best = min(summits, key=lambda summit: (intensity[summit], summit))
    return [best, intensity[best]]
