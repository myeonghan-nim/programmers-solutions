def solution(order):
    # 보조 벨트는 마지막에 넣은 상자부터 꺼내는 스택이다. 벨트에서 오는 상자를 일단 스택에 올린 뒤, 맨 위 상자가 지금 실을 차례인 동안 꺼내 싣는다. (바로 싣는 것은 올렸다가 곧바로 꺼내는 것과 같다)
    # 실을 차례인 상자가 스택 중간에 묻히면 그 뒤로는 맨 위가 일치할 수 없으므로, 따로 멈추지 않아도 실은 개수가 더 늘지 않는다.
    # 시간 복잡도: O(n)
    stack = []
    loaded = 0
    for box in range(1, len(order) + 1):
        stack.append(box)
        while stack and stack[-1] == order[loaded]:
            stack.pop()
            loaded += 1
    return loaded
