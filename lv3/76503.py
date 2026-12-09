def solution(a, edges):
    # 연산은 전체 합을 바꾸지 않으므로 합이 0이 아니면 불가능하다. 가능하면 각 간선으로 오가야 하는 양은 그 간선 아래 서브트리 합의 절댓값이고, 이를 모두 더한 값이 최소 횟수다.
    # 시간 복잡도: O(N)
    if sum(a) != 0:
        return -1

    graph = [[] for _ in a]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    # 노드가 30만 개라 재귀 대신 스택으로 방문 순서를 만들고, 역순으로 돌며 자식 합을 부모에 올린다.
    parent = [-1] * len(a)
    visited = [False] * len(a)
    visited[0] = True
    order, stack = [], [0]
    while stack:
        node = stack.pop()
        order.append(node)
        for child in graph[node]:
            if not visited[child]:
                visited[child] = True
                parent[child] = node
                stack.append(child)

    subtree_sum = a[:]
    answer = 0
    for node in reversed(order[1:]):
        answer += abs(subtree_sum[node])
        subtree_sum[parent[node]] += subtree_sum[node]

    return answer
