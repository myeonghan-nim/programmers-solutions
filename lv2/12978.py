import heapq


def solution(n, road, k):
    # 1번 마을에서 각 마을까지의 최단 시간을 다익스트라로 구한 뒤 k 이하인 마을을 센다. 지금까지 알려진 시간이 가장 짧은 마을부터 꺼내면 그 마을의 최단 시간은 더 줄어들 수 없으므로 확정된다.
    # 시간 복잡도: O(E log E) (E는 도로 수)
    neighbors = [[] for _ in range(n + 1)]
    for town_a, town_b, time in road:
        neighbors[town_a].append((town_b, time))
        neighbors[town_b].append((town_a, time))

    shortest = [float("inf")] * (n + 1)
    shortest[1] = 0
    heap = [(0, 1)]
    while heap:
        elapsed, town = heapq.heappop(heap)
        # 같은 마을이 더 짧은 시간으로 이미 처리됐다면 힙에 남아 있던 낡은 항목이다.
        if elapsed > shortest[town]:
            continue
        for next_town, time in neighbors[town]:
            if elapsed + time < shortest[next_town]:
                shortest[next_town] = elapsed + time
                heapq.heappush(heap, (elapsed + time, next_town))

    return sum(1 for town_time in shortest if town_time <= k)
