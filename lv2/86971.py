def solution(n, wires):
    # 1번 송전탑을 뿌리로 보면 전선 하나를 끊는 것은 어떤 송전탑의 서브트리를 통째로 떼어 내는 것과 같다. 서브트리 크기가 size면 두 전력망은 size개와 n - size개로 나뉘므로 차이는 |n - 2 * size|다.
    # 시간 복잡도: O(n)
    graph = [[] for _ in range(n + 1)]
    for a, b in wires:
        graph[a].append(b)
        graph[b].append(a)

    answer = n

    def subtree_size(node, parent):  # n이 100 이하라 재귀 깊이 제한에 걸리지 않는다
        nonlocal answer
        size = 1
        for neighbor in graph[node]:
            if neighbor != parent:
                size += subtree_size(neighbor, node)
        # 뿌리는 끊을 전선이 없지만 size가 n이라 차이가 n으로 계산되고, 실제로 끊는 경우의 차이는 항상 n보다 작아서 답에 영향이 없다
        answer = min(answer, abs(n - 2 * size))
        return size

    subtree_size(1, 0)
    return answer
