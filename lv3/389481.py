def solution(n, bans):
    # 주문은 a를 1, z를 26으로 읽는 26진법 수이고, 그 값이 삭제 전 주문서에서의 순번이다. 삭제된 주문을 순번이 작은 것부터 보면서 찾는 순번 이하에 있으면 찾는 순번을 한 칸씩 뒤로 민다.
    # 시간 복잡도: O(b log b) (b는 bans의 길이)
    def to_order(spell):
        order = 0
        for char in spell:
            order = order * 26 + ord(char) - ord("a") + 1
        return order

    # 순번이 큰 것을 먼저 보면 앞선 삭제로 밀리기 전의 n과 비교하게 되어 건너뛰는 주문이 생긴다.
    for order in sorted(map(to_order, bans)):
        if order > n:
            break
        n += 1

    spell = ""
    while n:
        # 0이 없는 진법이라 1을 빼고 나눠야 26이 "z"가 된다.
        n, index = divmod(n - 1, 26)
        spell = chr(ord("a") + index) + spell
    return spell
