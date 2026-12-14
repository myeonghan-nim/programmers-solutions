from heapq import heappop, heappush


def solution(n, s, a, b, fares):
    # s, a, b 각각에서 다익스트라로 모든 지점까지의 최저 요금을 구한다. 길은 양방향이라 i에서 a까지의 요금은 a에서 i까지의 요금과 같으므로, 헤어지는 지점 i마다 (s→i) + (a→i) + (b→i)의 최솟값이 답이다.
    # 시간 복잡도: O(E log n) (E는 fares의 길이)
    graph = [[] for _ in range(n + 1)]
    for c, d, f in fares:
        graph[c].append((d, f))
        graph[d].append((c, f))

    def cheapest_from(start):
        cost = [float("inf")] * (n + 1)
        cost[start] = 0
        heap = [(0, start)]
        while heap:
            spent, node = heappop(heap)
            if spent > cost[node]:
                continue  # 이미 더 싼 요금으로 확정된 지점
            for nxt, fare in graph[node]:
                if spent + fare < cost[nxt]:
                    cost[nxt] = spent + fare
                    heappush(heap, (cost[nxt], nxt))
        return cost

    from_s, from_a, from_b = cheapest_from(s), cheapest_from(a), cheapest_from(b)
    return min(from_s[i] + from_a[i] + from_b[i] for i in range(1, n + 1))
