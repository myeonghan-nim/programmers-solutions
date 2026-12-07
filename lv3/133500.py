def solution(n, lighthouse):
    # 트리 DP. off[v], on[v] = v를 끄거나 켰을 때 v의 서브트리에서 켜야 하는 최소 등대 수. v를 끄면 자식은 모두 켜야 하고, v를 켜면 자식은 둘 중 작은 쪽을 고른다.
    # 시간 복잡도: O(n)
    graph = [[] for _ in range(n + 1)]
    for a, b in lighthouse:
        graph[a].append(b)
        graph[b].append(a)

    # n이 10만이라 재귀 대신 방문 순서를 기록해 두고 거꾸로(자식부터) 계산한다
    parent = [0] * (n + 1)
    parent[1] = -1
    order = []
    stack = [1]
    while stack:
        v = stack.pop()
        order.append(v)
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                stack.append(u)

    off = [0] * (n + 1)
    on = [1] * (n + 1)
    for v in reversed(order):
        p = parent[v]
        if p > 0:
            off[p] += on[v]
            on[p] += min(off[v], on[v])

    return min(off[1], on[1])
