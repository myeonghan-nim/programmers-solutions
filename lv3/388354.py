from collections import defaultdict


def solution(nodes, edges):
    # 자식 수는 루트이면 차수와 같고 루트가 아니면 차수 - 1이다. 그래서 번호와 차수의 홀짝이 같은 노드는 루트일 때만 홀수·짝수 노드가 되고, 홀짝이 다른 노드는 루트가 아닐 때만 홀수·짝수 노드가 된다.
    # 따라서 홀짝이 같은 노드가 정확히 하나인 트리는 그 노드를 루트로 삼아 홀짝 트리가 되고, 홀짝이 다른 노드가 정확히 하나인 트리는 그 노드를 루트로 삼아 역홀짝 트리가 된다.
    # 시간 복잡도: O((n + m) log n) (n은 노드 수, m은 간선 수)
    parent = {node: node for node in nodes}
    degree = dict.fromkeys(nodes, 0)

    def find(node):
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    for a, b in edges:
        degree[a] += 1
        degree[b] += 1
        parent[find(a)] = find(b)

    # parity_counts[트리 대표][0]은 번호와 차수의 홀짝이 같은 노드 수, [1]은 다른 노드 수다.
    parity_counts = defaultdict(lambda: [0, 0])
    for node in nodes:
        parity_counts[find(node)][(node + degree[node]) % 2] += 1
    return [sum(same == 1 for same, _ in parity_counts.values()), sum(different == 1 for _, different in parity_counts.values())]
