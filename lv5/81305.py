def solution(k, num, links):
    # 가장 큰 그룹의 인원 limit을 이분 탐색한다. limit이 정해지면 잎부터 올라오며 자식 쪽 묶음을 되도록 붙이고, 넘치면 큰 쪽부터 링크를 끊는 그리디로 끊는 횟수의 최솟값을 구한다.
    # 시간 복잡도: O(n log S) (S는 전체 인원 합)
    n = len(num)

    is_child = [False] * n
    for left, right in links:
        if left != -1:
            is_child[left] = True
        if right != -1:
            is_child[right] = True

    root = is_child.index(False)

    order = []
    stack = [root]
    while stack:
        node = stack.pop()
        order.append(node)

        left, right = links[node]
        if left != -1:
            stack.append(left)
        if right != -1:
            stack.append(right)

    order.reverse()  # 자식이 부모보다 먼저 계산되도록

    def feasible(limit):
        remain = [0] * n
        cuts = 0

        for node in order:
            left, right = links[node]
            a = remain[left] if left != -1 else 0
            b = remain[right] if right != -1 else 0
            w = num[node]

            if w + a + b <= limit:
                remain[node] = w + a + b
            elif w + min(a, b) <= limit:
                cuts += 1
                remain[node] = w + min(a, b)
            else:
                cuts += 2
                remain[node] = w

            if cuts >= k:  # 그룹 수는 끊은 횟수 + 1
                return False

        return True

    total = sum(num)
    low = max(max(num), (total + k - 1) // k)  # 한 노드는 쪼갤 수 없고, k개 그룹의 최댓값은 평균 이상
    high = total
    while low < high:
        mid = (low + high) // 2

        if feasible(mid):
            high = mid
        else:
            low = mid + 1

    return low
